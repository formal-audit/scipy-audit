# Elementwise Scalar Optimization (scipy.optimize.elementwise)

[All topics](../README.md) · [`scipy.optimize`](optimize.md#optimize) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.elementwise.html) · [Audit guide](../guide.md)

Check broadcasting and per-element active masks. Mix convergent and invalid brackets in a batch and compare with scalar calls.

[Import paths](#section-import-paths) · [Root finding](#section-root-finding) · [Minimization](#section-minimization)

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="optimize-elementwise"></a>[`scipy.optimize.elementwise`](https://docs.scipy.org/doc/scipy-1.18.0/reference/optimize.elementwise.html#module-scipy.optimize.elementwise) [Command](../interfaces/commands.md#from-scipy-optimize-import-elementwise)

<a id="section-root-finding"></a>

## Root finding

- [ ] <a id="optimize-elementwise-find-root"></a>[`scipy.optimize.elementwise.find_root`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.elementwise.find_root.html#scipy.optimize.elementwise.find_root) Check the bracket, endpoint roots, per-element status and evaluation counts for mixed success and failure. [Array API](../interfaces/dispatch.md#optimize-elementwise-find-root-array-api) · [Results](../interfaces/results/optimize.md#optimize-elementwise-find-root-result-bracket) · [Forms](../interfaces/variants.md#optimize-elementwise-find-root-callback-callback)
- [ ] <a id="optimize-elementwise-bracket-root"></a>[`scipy.optimize.elementwise.bracket_root`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.elementwise.bracket_root.html#scipy.optimize.elementwise.bracket_root) Check the bracket, endpoint roots, per-element status and evaluation counts for mixed success and failure. [Array API](../interfaces/dispatch.md#optimize-elementwise-bracket-root-array-api) · [Results](../interfaces/results/optimize.md#optimize-elementwise-bracket-root-result-bracket) · [Forms](../interfaces/variants.md#optimize-elementwise-bracket-root-f-callback)

<a id="section-minimization"></a>

## Minimization

- [ ] <a id="optimize-elementwise-find-minimum"></a>[`scipy.optimize.elementwise.find_minimum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.elementwise.find_minimum.html#scipy.optimize.elementwise.find_minimum) Verify the ordered bracket, objective comparisons and per-element termination at finite bounds. [Array API](../interfaces/dispatch.md#optimize-elementwise-find-minimum-array-api) · [Results](../interfaces/results/optimize.md#optimize-elementwise-find-minimum-result-bracket) · [Forms](../interfaces/variants.md#optimize-elementwise-find-minimum-callback-callback)
- [ ] <a id="optimize-elementwise-bracket-minimum"></a>[`scipy.optimize.elementwise.bracket_minimum`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.optimize.elementwise.bracket_minimum.html#scipy.optimize.elementwise.bracket_minimum) Verify the ordered bracket, objective comparisons and per-element termination at finite bounds. [Array API](../interfaces/dispatch.md#optimize-elementwise-bracket-minimum-array-api) · [Results](../interfaces/results/optimize.md#optimize-elementwise-bracket-minimum-result-bracket) · [Forms](../interfaces/variants.md#optimize-elementwise-bracket-minimum-f-callback)
