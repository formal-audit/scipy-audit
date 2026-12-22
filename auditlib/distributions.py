"""Bind the distribution families and inspect their returned objects."""

from __future__ import annotations

import inspect

from .surface import qualified, quiet

MULTIVARIATE = {
    "dirichlet": ([1.0, 2.0],),
    "dirichlet_multinomial": ([1.0, 2.0], 3),
    "invwishart": (3,),
    "matrix_normal": (),
    "matrix_t": (),
    "multinomial": (3, [0.25, 0.75]),
    "multivariate_hypergeom": ([3, 4], 2),
    "multivariate_normal": (),
    "multivariate_t": (),
    "normal_inverse_gamma": (),
    "ortho_group": (2,),
    "random_correlation": ([1.0, 1.0],),
    "random_table": ([1, 2], [2, 1]),
    "special_ortho_group": (2,),
    "uniform_direction": (2,),
    "unitary_group": (2,),
    "vonmises_fisher": ([1.0, 0.0], 1.0),
    "wishart": (3,),
}


def shape_info(obj):
    if not hasattr(obj, "_shape_info"):
        return []
    return [
        (
            info.name,
            "integer" if info.integrality else "real",
            str(info.domain[0]),
            str(info.domain[1]),
        )
        for info in obj._shape_info()
    ]


def distributions(c):
    from scipy.stats import rv_continuous, rv_discrete
    from scipy.stats._distr_params import distcont, distdiscrete

    examples = dict(distcont + distdiscrete)
    rows = []
    domains = []
    checks = []
    with quiet():
        for e in list(c.entries.values()):
            if e.kind != "distribution" or not e.public:
                continue
            obj = e.obj
            if isinstance(obj, (rv_continuous, rv_discrete)):
                family = "continuous" if isinstance(obj, rv_continuous) else "discrete"
                args = examples[e.leaf]
                shape = obj.shapes or ""
                signature = str(inspect.signature(obj._parse_args))
                for field in shape_info(obj):
                    domains.append((e.symbol, *field))
            else:
                family = "multivariate"
                args = MULTIVARIATE[e.leaf]
                shape = ""
                signature = str(inspect.signature(obj.__call__))
            value = obj(*args)
            frozen = e.symbol + "()"
            instance = c.add(
                frozen,
                "frozen",
                scope=e.scope,
                module=e.module,
                obj=value,
                owner=e.symbol,
                reference=e.reference,
                kind="instance",
                base_class=qualified(type(value)),
            )
            if e.alias:
                instance.alias = e.alias + "()"
            rows.append(
                (
                    e.symbol,
                    family,
                    shape,
                    signature,
                    qualified(type(obj)),
                    frozen,
                    qualified(type(value)),
                    e.alias,
                )
            )
            if not e.alias:
                for name, _, _ in c.methods.get(e.symbol, []):
                    if not hasattr(obj, name):
                        c.alert("distribution table", (e.symbol, name))
                for key in sorted(k for k in dir(value) if not k.startswith("_")):
                    checks.append(
                        (
                            e.symbol,
                            key,
                            qualified(type(value)),
                            "yes" if hasattr(obj, key) else "no",
                        )
                    )
    c.csv(
        "interfaces/distributions.csv",
        "symbol family shapes binding generator frozen returned_class alias",
        rows,
    )
    c.csv(
        "interfaces/shape-domains.csv", "symbol parameter domain lower upper", domains
    )
    c.csv("interfaces/frozen.csv", "symbol member returned_class on_generator", checks)
