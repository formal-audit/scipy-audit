"""Lookup, progress and navigation checks that do not import SciPy."""

from __future__ import annotations

import contextlib
import io
import json
import unittest
from unittest.mock import patch

import audit
from auditlib.lookup import TABLES, Index, key, path, states
from auditlib.manifest import digest


class LookupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = Index()
        cls.parser = audit.parser()

    def execute(self, *argv):
        with patch.object(audit, "Index", return_value=self.index):
            return audit.execute(self.parser.parse_args(argv))

    def test_registered_paths(self):
        for expr, expected in [
            ("quad", "integrate.quad"),
            ("scipy.fft.fft(x)", "fft.fft"),
            ("sp.stats.gamma(a=2).pdf(x)", "stats.gamma().pdf"),
            (
                "stats.distributions.norm(0, 1).expect()",
                "stats.distributions.norm().expect",
            ),
            ("sparse.csr_array([[1]]).toarray()", "sparse.csr_array.toarray"),
            ("integrate.quad(f,0,1)[2]['neval']", "integrate.quad()[2]['neval']"),
            (
                "stats.ttest_ind(x,y).confidence_interval().low",
                "stats.ttest_ind().confidence_interval().low",
            ),
            ("io.loadmat('file.mat', squeeze_me=True)", "io.loadmat(squeeze_me=...)"),
            (
                "constants.physical_constants['speed of light in vacuum']",
                "constants.physical_constants['speed of light in vacuum']",
            ),
            (
                'integrate.solve_ivp(method="Radau")',
                "integrate.solve_ivp(method='Radau')",
            ),
            (
                'optimize.minimize(method="BFGS").options["gtol"]',
                "optimize.minimize(method='BFGS').options['gtol']",
            ),
        ]:
            with self.subTest(expr=expr):
                self.assertEqual(key(self.index.resolve(expr)), "scipy." + expected)

    def test_text_only_and_ambiguity(self):
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            self.index.resolve("gamma")
        with self.assertRaisesRegex(ValueError, "No checklist path"):
            self.index.resolve("scipy.no_such_package.nothing")
        with patch("builtins.print") as printer:
            result = self.index.resolve("stats.norm(loc=print('argument')).pdf(0)")
            printer.assert_not_called()
        self.assertEqual(key(result), "scipy.stats.norm().pdf")

    def test_alias_progress(self):
        alias = self.index.resolve("stats.distributions.norm().pdf")
        canonical = self.index.resolve("stats.norm().pdf")
        self.assertEqual(path(alias), path(canonical))
        self.assertEqual(self.index.aliases[key(alias)], key(canonical))
        self.assertNotEqual(
            path(self.index.resolve("stats.distributions.norm")),
            path(self.index.resolve("stats.norm")),
        )
        with patch.object(self.index, "page", return_value={alias["anchor"]: True}):
            self.assertTrue(self.index.done(alias))
            self.assertTrue(self.index.done(canonical))

    def test_advance_within_topic(self):
        entries = self.execute(
            "--topic",
            "scipy.integrate",
            "--kind",
            "function",
            "--names",
            "--limit",
            "4",
        )
        first, second, third = entries[:3]
        with patch.object(
            self.index, "done", side_effect=lambda r: path(r) == path(second)
        ):
            found = self.execute(
                "--next",
                first["name"],
                "--topic",
                "scipy.integrate",
                "--kind",
                "function",
            )
        self.assertEqual(found["name"], third["name"])

    def test_scope_and_origin(self):
        legacy = self.execute(
            "--scope", "compatibility", "--names", "--search", "constants.codata.find"
        )
        self.assertEqual({r["name"] for r in legacy}, {"scipy.constants.codata.find"})
        self.assertFalse(
            self.execute("--public", "--names", "--search", "constants.codata.find")
        )
        native = self.execute(
            "--origin", "cimport", "--names", "--search", "cython_blas.dgemm"
        )
        self.assertIn("scipy.linalg.cython_blas.dgemm", {r["name"] for r in native})

    def test_branches(self):
        solver = "optimize.minimize(method='BFGS')"
        options = self.execute("--choices", solver)
        self.assertTrue(any(r.get("name") == "gtol" for r in options))
        for r in options:
            self.assertIn(solver, str(r))
        self.assertEqual(
            {
                r["name"]
                for r in self.execute("--choices", solver, "--parameter", "gtol")
            },
            {"gtol"},
        )
        root = "optimize.root(method='krylov').options['jac_options']['inner_rtol']"
        self.assertEqual(self.index.resolve(root)["kind"], "Jacobian option")
        self.assertEqual(
            self.index.resolve("optimize.root_scalar(method='newton').x0")["kind"],
            "argument",
        )
        self.assertIn("scipy." + root, self.index.parameters("inner_rtol"))

    def test_detailed_views(self):
        cases = {
            "signature": "integrate.quad",
            "choices": "integrate.quad",
            "overloads": "spatial.Delaunay",
            "docs": "io.loadmat",
            "references": "stats.ttest_ind",
            "source": "sparse.csr_array",
            "tests": "integrate.quad",
            "protocols": "fft.register_backend",
            "abi": "linalg.cython_blas.dgemm",
            "loops": "special.gamma",
            "backends": "special.yn",
            "returns": "stats.ttest_ind",
            "examples": "integrate.quad",
            "members": "sparse.csr_array",
            "contracts": "optimize.minimize",
        }
        self.assertEqual(set(cases), TABLES.keys() | {"members", "contracts"})
        for mode, symbol in cases.items():
            with self.subTest(mode=mode):
                content = self.execute("--" + mode, symbol, "--limit", "4")
                self.assertTrue(content)
                for record in content:
                    self.assertTrue(audit.brief(record))
        self.assertTrue(self.execute("--definitions", "_quadpack", "--limit", "1"))

    def test_json_output(self):
        out = io.StringIO()
        with (
            patch.object(audit, "Index", return_value=self.index),
            contextlib.redirect_stdout(out),
        ):
            audit.main(["--json", "integrate.quad"])
        payload = json.loads(out.getvalue())
        self.assertEqual(payload["name"], "scipy.integrate.quad")
        self.assertEqual(payload["checklist"], "reference/integrate.md#integrate-quad")
        self.assertIn("epsabs", payload["signature"])

    def test_declaration_mismatch(self):
        for name in (
            "stats.sampling.FastGeneratorInversion.cdf",
            "spatial.Delaunay.vertices",
        ):
            info = self.execute(name)
            self.assertIn("unresolved", info["origin"].split())
            self.assertIn("absent", info["availability"])

    def test_nested_result_objects(self):
        for query, expected in (
            ("integrate.solve_ivp().sol.ts", "scipy.integrate.OdeSolution.ts"),
            (
                "optimize.minimize(method='L-BFGS-B').hess_inv.todense()",
                "scipy.optimize.LbfgsInvHessProduct.todense",
            ),
            (
                "integrate.quad_vec()[2].intervals",
                "scipy.integrate.quad_vec()[2].intervals",
            ),
            ("optimize.fsolve()[1]['njev']", "scipy.optimize.fsolve()[1]['njev']"),
        ):
            with self.subTest(query=query):
                self.assertEqual(key(self.index.resolve(query)), expected)

    def test_conditional_fields(self):
        for fn, accepted, other, field in (
            ("stats.mannwhitneyu", "asymptotic", "approx", "zstatistic"),
            ("stats.anderson", "interpolate", "interpolated", "pvalue"),
        ):
            with self.subTest(name=fn):
                choices = self.execute("--choices", fn, "--parameter", "method")
                observed = {
                    r["value"]: r["outcome"]
                    for r in choices
                    if r["record"] == "method-trials"
                }
                self.assertEqual(observed[accepted], "present")
                self.assertEqual(observed[other], "ValueError")
                item = self.index.resolve(fn + "()." + field)
                self.assertEqual(item["group"], "results")

    def test_platform_specific_kernel(self):
        symbol = "special.eval_legendre"
        loops = self.execute("--loops", symbol)
        platform = {
            r["signature"]: r["availability"]
            for r in loops
            if r["record"] == "kernels/platform-loops"
        }
        self.assertEqual(platform["qd->d"], "present")
        self.assertEqual(platform["ld->d"], "absent")
        self.assertEqual(self.index.resolve(symbol + " [qd->d]")["kind"], "loop")


class CheckboxTests(unittest.TestCase):
    def test_editable_state(self):
        text = '- [ ] <a id="branch"></a>operation\n'
        self.assertFalse(states(text)["branch"])
        for token in ("[x]", "[X]"):
            checked = text.replace("[ ]", token)
            self.assertTrue(states(checked)["branch"])
            self.assertEqual(digest("map.md", text), digest("map.md", checked))
            self.assertNotEqual(digest("map.csv", text), digest("map.csv", checked))
        self.assertNotEqual(digest("map.md", text), digest("map.md", text + "other"))

    def test_duplicate_checkbox(self):
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            states('- [ ] <a id="duplicate"></a>\n- [x] <a id="duplicate"></a>\n')


if __name__ == "__main__":
    unittest.main()
