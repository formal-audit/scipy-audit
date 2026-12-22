# Quasi-Monte Carlo submodule (scipy.stats.qmc)

[All topics](../README.md) · [`scipy.stats`](stats.md#stats) · [SciPy reference](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.qmc.html) · [Audit guide](../guide.md)

Record the construction, scrambling and continuation rules. Separate point set quality from accuracy of a particular integrand.

<a id="section-import-paths"></a>

## Import paths

- [ ] <a id="stats-qmc"></a>[`scipy.stats.qmc`](https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.qmc.html#module-scipy.stats.qmc)

<a id="section-quasi-monte-carlo"></a>

## Quasi-Monte Carlo

### Engines

- [ ] <a id="stats-qmc-qmcengine"></a>[`scipy.stats.qmc.QMCEngine`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.QMCEngine.html#scipy.stats.qmc.QMCEngine) Check dimension, domain and construction-specific constraints. Compare sequential draws with reset and continuation where supported. [Members](../objects/stats.qmc/QMCEngine.md) · [Options](../interfaces/modes/stats.md#stats-qmc-qmcengine-optimization-none) · [Protocols](../interfaces/protocols.md#stats-qmc-qmcengine-random)
- [ ] <a id="stats-qmc-sobol"></a>[`scipy.stats.qmc.Sobol`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.Sobol.html#scipy.stats.qmc.Sobol) Check dimension, domain and construction-specific constraints. Compare sequential draws with reset and continuation where supported. [Members](../objects/stats.qmc/Sobol.md) · [Options](../interfaces/modes/stats.md#stats-qmc-sobol-optimization-none)
- [ ] <a id="stats-qmc-halton"></a>[`scipy.stats.qmc.Halton`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.Halton.html#scipy.stats.qmc.Halton) Check dimension, domain and construction-specific constraints. Compare sequential draws with reset and continuation where supported. [Members](../objects/stats.qmc/Halton.md) · [Options](../interfaces/modes/stats.md#stats-qmc-halton-optimization-none)
- [ ] <a id="stats-qmc-latinhypercube"></a>[`scipy.stats.qmc.LatinHypercube`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.LatinHypercube.html#scipy.stats.qmc.LatinHypercube) Check dimension, domain and construction-specific constraints. Compare sequential draws with reset and continuation where supported. [Members](../objects/stats.qmc/LatinHypercube.md) · [Options](../interfaces/modes/stats.md#stats-qmc-latinhypercube-optimization-none)
- [ ] <a id="stats-qmc-poissondisk"></a>[`scipy.stats.qmc.PoissonDisk`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.PoissonDisk.html#scipy.stats.qmc.PoissonDisk) Check dimension, domain and construction-specific constraints. Compare sequential draws with reset and continuation where supported. [Members](../objects/stats.qmc/PoissonDisk.md) · [Options](../interfaces/modes/stats.md#stats-qmc-poissondisk-hypersphere-surface)
- [ ] <a id="stats-qmc-multinomialqmc"></a>[`scipy.stats.qmc.MultinomialQMC`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.MultinomialQMC.html#scipy.stats.qmc.MultinomialQMC) Trace the transform of a fixed low-discrepancy sequence and check totals, covariance structure and shape. [Members](../objects/stats.qmc/MultinomialQMC.md) · [Protocols](../interfaces/protocols.md#stats-qmc-multinomialqmc-engine-random)
- [ ] <a id="stats-qmc-multivariatenormalqmc"></a>[`scipy.stats.qmc.MultivariateNormalQMC`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.MultivariateNormalQMC.html#scipy.stats.qmc.MultivariateNormalQMC) Trace the transform of a fixed low-discrepancy sequence and check totals, covariance structure and shape. [Members](../objects/stats.qmc/MultivariateNormalQMC.md) · [Protocols](../interfaces/protocols.md#stats-qmc-multivariatenormalqmc-engine-random)

### Helpers

- [ ] <a id="stats-qmc-discrepancy"></a>[`scipy.stats.qmc.discrepancy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.discrepancy.html#scipy.stats.qmc.discrepancy) Recompute the requested criterion on a small design. Compare incremental and batch evaluation where supported. [Options](../interfaces/modes/stats.md#stats-qmc-discrepancy-method-cd)
- [ ] <a id="stats-qmc-geometric-discrepancy"></a>[`scipy.stats.qmc.geometric_discrepancy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.geometric_discrepancy.html#scipy.stats.qmc.geometric_discrepancy) Recompute the requested criterion on a small design. Compare incremental and batch evaluation where supported. [Options](../interfaces/modes/stats.md#stats-qmc-geometric-discrepancy-method-mindist) · [Forms](../interfaces/variants.md#stats-qmc-geometric-discrepancy-metric-callback)
- [ ] <a id="stats-qmc-update-discrepancy"></a>[`scipy.stats.qmc.update_discrepancy`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.update_discrepancy.html#scipy.stats.qmc.update_discrepancy) Recompute the requested criterion on a small design. Compare incremental and batch evaluation where supported.
- [ ] <a id="stats-qmc-scale"></a>[`scipy.stats.qmc.scale`](https://docs.scipy.org/doc/scipy-1.18.0/reference/generated/scipy.stats.qmc.scale.html#scipy.stats.qmc.scale) Verify affine mapping and inverse bounds, including the upper endpoint and incompatible dimensions.
