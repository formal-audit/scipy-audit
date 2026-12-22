# Probability distributions

[Statistics](../reference/stats.md) · [Other objects](../objects/README.md) · [Bindings](../interfaces/distributions.csv) · [Shape domains](../interfaces/shape-domains.csv) · [Frozen members](../interfaces/frozen.csv)

Choose a family to compare calls on the generator with calls after parameters have been bound. In a path such as `gamma().cdf` the parentheses stand for construction with valid shape parameters. The shape column lists distribution parameters separately from `loc` and `scale`.

## Continuous distributions

| Family | Shape parameters | Import |
| --- | --- | --- |
| [`alpha`](alpha.md) | `a` | [`scipy.stats.alpha`](../reference/stats.md#stats-alpha) |
| [`anglit`](anglit.md) |  | [`scipy.stats.anglit`](../reference/stats.md#stats-anglit) |
| [`arcsine`](arcsine.md) |  | [`scipy.stats.arcsine`](../reference/stats.md#stats-arcsine) |
| [`argus`](argus.md) | `chi` | [`scipy.stats.argus`](../reference/stats.md#stats-argus) |
| [`beta`](beta.md) | `a, b` | [`scipy.stats.beta`](../reference/stats.md#stats-beta) |
| [`betaprime`](betaprime.md) | `a, b` | [`scipy.stats.betaprime`](../reference/stats.md#stats-betaprime) |
| [`bradford`](bradford.md) | `c` | [`scipy.stats.bradford`](../reference/stats.md#stats-bradford) |
| [`burr`](burr.md) | `c, d` | [`scipy.stats.burr`](../reference/stats.md#stats-burr) |
| [`burr12`](burr12.md) | `c, d` | [`scipy.stats.burr12`](../reference/stats.md#stats-burr12) |
| [`cauchy`](cauchy.md) |  | [`scipy.stats.cauchy`](../reference/stats.md#stats-cauchy) |
| [`chi`](chi.md) | `df` | [`scipy.stats.chi`](../reference/stats.md#stats-chi) |
| [`chi2`](chi2.md) | `df` | [`scipy.stats.chi2`](../reference/stats.md#stats-chi2) |
| [`cosine`](cosine.md) |  | [`scipy.stats.cosine`](../reference/stats.md#stats-cosine) |
| [`crystalball`](crystalball.md) | `beta, m` | [`scipy.stats.crystalball`](../reference/stats.md#stats-crystalball) |
| [`dgamma`](dgamma.md) | `a` | [`scipy.stats.dgamma`](../reference/stats.md#stats-dgamma) |
| [`dpareto_lognorm`](dpareto_lognorm.md) | `u, s, a, b` | [`scipy.stats.dpareto_lognorm`](../reference/stats.md#stats-dpareto-lognorm) |
| [`dweibull`](dweibull.md) | `c` | [`scipy.stats.dweibull`](../reference/stats.md#stats-dweibull) |
| [`erlang`](erlang.md) | `a` | [`scipy.stats.erlang`](../reference/stats.md#stats-erlang) |
| [`expon`](expon.md) |  | [`scipy.stats.expon`](../reference/stats.md#stats-expon) |
| [`exponnorm`](exponnorm.md) | `K` | [`scipy.stats.exponnorm`](../reference/stats.md#stats-exponnorm) |
| [`exponpow`](exponpow.md) | `b` | [`scipy.stats.exponpow`](../reference/stats.md#stats-exponpow) |
| [`exponweib`](exponweib.md) | `a, c` | [`scipy.stats.exponweib`](../reference/stats.md#stats-exponweib) |
| [`f`](f.md) | `dfn, dfd` | [`scipy.stats.f`](../reference/stats.md#stats-f) |
| [`fatiguelife`](fatiguelife.md) | `c` | [`scipy.stats.fatiguelife`](../reference/stats.md#stats-fatiguelife) |
| [`fisk`](fisk.md) | `c` | [`scipy.stats.fisk`](../reference/stats.md#stats-fisk) |
| [`foldcauchy`](foldcauchy.md) | `c` | [`scipy.stats.foldcauchy`](../reference/stats.md#stats-foldcauchy) |
| [`foldnorm`](foldnorm.md) | `c` | [`scipy.stats.foldnorm`](../reference/stats.md#stats-foldnorm) |
| [`gamma`](gamma.md) | `a` | [`scipy.stats.gamma`](../reference/stats.md#stats-gamma) |
| [`gausshyper`](gausshyper.md) | `a, b, c, z` | [`scipy.stats.gausshyper`](../reference/stats.md#stats-gausshyper) |
| [`genexpon`](genexpon.md) | `a, b, c` | [`scipy.stats.genexpon`](../reference/stats.md#stats-genexpon) |
| [`genextreme`](genextreme.md) | `c` | [`scipy.stats.genextreme`](../reference/stats.md#stats-genextreme) |
| [`gengamma`](gengamma.md) | `a, c` | [`scipy.stats.gengamma`](../reference/stats.md#stats-gengamma) |
| [`genhalflogistic`](genhalflogistic.md) | `c` | [`scipy.stats.genhalflogistic`](../reference/stats.md#stats-genhalflogistic) |
| [`genhyperbolic`](genhyperbolic.md) | `p, a, b` | [`scipy.stats.genhyperbolic`](../reference/stats.md#stats-genhyperbolic) |
| [`geninvgauss`](geninvgauss.md) | `p, b` | [`scipy.stats.geninvgauss`](../reference/stats.md#stats-geninvgauss) |
| [`genlogistic`](genlogistic.md) | `c` | [`scipy.stats.genlogistic`](../reference/stats.md#stats-genlogistic) |
| [`gennorm`](gennorm.md) | `beta` | [`scipy.stats.gennorm`](../reference/stats.md#stats-gennorm) |
| [`genpareto`](genpareto.md) | `c` | [`scipy.stats.genpareto`](../reference/stats.md#stats-genpareto) |
| [`gibrat`](gibrat.md) |  | [`scipy.stats.gibrat`](../reference/stats.md#stats-gibrat) |
| [`gompertz`](gompertz.md) | `c` | [`scipy.stats.gompertz`](../reference/stats.md#stats-gompertz) |
| [`gumbel_l`](gumbel_l.md) |  | [`scipy.stats.gumbel_l`](../reference/stats.md#stats-gumbel-l) |
| [`gumbel_r`](gumbel_r.md) |  | [`scipy.stats.gumbel_r`](../reference/stats.md#stats-gumbel-r) |
| [`halfcauchy`](halfcauchy.md) |  | [`scipy.stats.halfcauchy`](../reference/stats.md#stats-halfcauchy) |
| [`halfgennorm`](halfgennorm.md) | `beta` | [`scipy.stats.halfgennorm`](../reference/stats.md#stats-halfgennorm) |
| [`halflogistic`](halflogistic.md) |  | [`scipy.stats.halflogistic`](../reference/stats.md#stats-halflogistic) |
| [`halfnorm`](halfnorm.md) |  | [`scipy.stats.halfnorm`](../reference/stats.md#stats-halfnorm) |
| [`hypsecant`](hypsecant.md) |  | [`scipy.stats.hypsecant`](../reference/stats.md#stats-hypsecant) |
| [`invgamma`](invgamma.md) | `a` | [`scipy.stats.invgamma`](../reference/stats.md#stats-invgamma) |
| [`invgauss`](invgauss.md) | `mu` | [`scipy.stats.invgauss`](../reference/stats.md#stats-invgauss) |
| [`invweibull`](invweibull.md) | `c` | [`scipy.stats.invweibull`](../reference/stats.md#stats-invweibull) |
| [`irwinhall`](irwinhall.md) | `n` | [`scipy.stats.irwinhall`](../reference/stats.md#stats-irwinhall) |
| [`jf_skew_t`](jf_skew_t.md) | `a, b` | [`scipy.stats.jf_skew_t`](../reference/stats.md#stats-jf-skew-t) |
| [`johnsonsb`](johnsonsb.md) | `a, b` | [`scipy.stats.johnsonsb`](../reference/stats.md#stats-johnsonsb) |
| [`johnsonsu`](johnsonsu.md) | `a, b` | [`scipy.stats.johnsonsu`](../reference/stats.md#stats-johnsonsu) |
| [`kappa3`](kappa3.md) | `a` | [`scipy.stats.kappa3`](../reference/stats.md#stats-kappa3) |
| [`kappa4`](kappa4.md) | `h, k` | [`scipy.stats.kappa4`](../reference/stats.md#stats-kappa4) |
| [`ksone`](ksone.md) | `n` | [`scipy.stats.ksone`](../reference/stats.md#stats-ksone) |
| [`kstwo`](kstwo.md) | `n` | [`scipy.stats.kstwo`](../reference/stats.md#stats-kstwo) |
| [`kstwobign`](kstwobign.md) |  | [`scipy.stats.kstwobign`](../reference/stats.md#stats-kstwobign) |
| [`landau`](landau.md) |  | [`scipy.stats.landau`](../reference/stats.md#stats-landau) |
| [`laplace`](laplace.md) |  | [`scipy.stats.laplace`](../reference/stats.md#stats-laplace) |
| [`laplace_asymmetric`](laplace_asymmetric.md) | `kappa` | [`scipy.stats.laplace_asymmetric`](../reference/stats.md#stats-laplace-asymmetric) |
| [`levy`](levy.md) |  | [`scipy.stats.levy`](../reference/stats.md#stats-levy) |
| [`levy_l`](levy_l.md) |  | [`scipy.stats.levy_l`](../reference/stats.md#stats-levy-l) |
| [`levy_stable`](levy_stable.md) | `alpha, beta` | [`scipy.stats.levy_stable`](../reference/stats.md#stats-levy-stable) |
| [`loggamma`](loggamma.md) | `c` | [`scipy.stats.loggamma`](../reference/stats.md#stats-loggamma) |
| [`logistic`](logistic.md) |  | [`scipy.stats.logistic`](../reference/stats.md#stats-logistic) |
| [`loglaplace`](loglaplace.md) | `c` | [`scipy.stats.loglaplace`](../reference/stats.md#stats-loglaplace) |
| [`lognorm`](lognorm.md) | `s` | [`scipy.stats.lognorm`](../reference/stats.md#stats-lognorm) |
| [`loguniform`](loguniform.md) | `a, b` | [`scipy.stats.loguniform`](../reference/stats.md#stats-loguniform) |
| [`lomax`](lomax.md) | `c` | [`scipy.stats.lomax`](../reference/stats.md#stats-lomax) |
| [`maxwell`](maxwell.md) |  | [`scipy.stats.maxwell`](../reference/stats.md#stats-maxwell) |
| [`mielke`](mielke.md) | `k, s` | [`scipy.stats.mielke`](../reference/stats.md#stats-mielke) |
| [`moyal`](moyal.md) |  | [`scipy.stats.moyal`](../reference/stats.md#stats-moyal) |
| [`nakagami`](nakagami.md) | `nu` | [`scipy.stats.nakagami`](../reference/stats.md#stats-nakagami) |
| [`ncf`](ncf.md) | `dfn, dfd, nc` | [`scipy.stats.ncf`](../reference/stats.md#stats-ncf) |
| [`nct`](nct.md) | `df, nc` | [`scipy.stats.nct`](../reference/stats.md#stats-nct) |
| [`ncx2`](ncx2.md) | `df, nc` | [`scipy.stats.ncx2`](../reference/stats.md#stats-ncx2) |
| [`norm`](norm.md) |  | [`scipy.stats.norm`](../reference/stats.md#stats-norm) |
| [`norminvgauss`](norminvgauss.md) | `a, b` | [`scipy.stats.norminvgauss`](../reference/stats.md#stats-norminvgauss) |
| [`pareto`](pareto.md) | `b` | [`scipy.stats.pareto`](../reference/stats.md#stats-pareto) |
| [`pearson3`](pearson3.md) | `skew` | [`scipy.stats.pearson3`](../reference/stats.md#stats-pearson3) |
| [`powerlaw`](powerlaw.md) | `a` | [`scipy.stats.powerlaw`](../reference/stats.md#stats-powerlaw) |
| [`powerlognorm`](powerlognorm.md) | `c, s` | [`scipy.stats.powerlognorm`](../reference/stats.md#stats-powerlognorm) |
| [`powernorm`](powernorm.md) | `c` | [`scipy.stats.powernorm`](../reference/stats.md#stats-powernorm) |
| [`rayleigh`](rayleigh.md) |  | [`scipy.stats.rayleigh`](../reference/stats.md#stats-rayleigh) |
| [`rdist`](rdist.md) | `c` | [`scipy.stats.rdist`](../reference/stats.md#stats-rdist) |
| [`recipinvgauss`](recipinvgauss.md) | `mu` | [`scipy.stats.recipinvgauss`](../reference/stats.md#stats-recipinvgauss) |
| [`rel_breitwigner`](rel_breitwigner.md) | `rho` | [`scipy.stats.rel_breitwigner`](../reference/stats.md#stats-rel-breitwigner) |
| [`rice`](rice.md) | `b` | [`scipy.stats.rice`](../reference/stats.md#stats-rice) |
| [`semicircular`](semicircular.md) |  | [`scipy.stats.semicircular`](../reference/stats.md#stats-semicircular) |
| [`skewcauchy`](skewcauchy.md) | `a` | [`scipy.stats.skewcauchy`](../reference/stats.md#stats-skewcauchy) |
| [`skewnorm`](skewnorm.md) | `a` | [`scipy.stats.skewnorm`](../reference/stats.md#stats-skewnorm) |
| [`studentized_range`](studentized_range.md) | `k, df` | [`scipy.stats.studentized_range`](../reference/stats.md#stats-studentized-range) |
| [`t`](t.md) | `df` | [`scipy.stats.t`](../reference/stats.md#stats-t) |
| [`trapezoid`](trapezoid.md) | `c, d` | [`scipy.stats.trapezoid`](../reference/stats.md#stats-trapezoid) |
| [`triang`](triang.md) | `c` | [`scipy.stats.triang`](../reference/stats.md#stats-triang) |
| [`truncexpon`](truncexpon.md) | `b` | [`scipy.stats.truncexpon`](../reference/stats.md#stats-truncexpon) |
| [`truncnorm`](truncnorm.md) | `a, b` | [`scipy.stats.truncnorm`](../reference/stats.md#stats-truncnorm) |
| [`truncpareto`](truncpareto.md) | `b, c` | [`scipy.stats.truncpareto`](../reference/stats.md#stats-truncpareto) |
| [`truncweibull_min`](truncweibull_min.md) | `c, a, b` | [`scipy.stats.truncweibull_min`](../reference/stats.md#stats-truncweibull-min) |
| [`tukeylambda`](tukeylambda.md) | `lam` | [`scipy.stats.tukeylambda`](../reference/stats.md#stats-tukeylambda) |
| [`uniform`](uniform.md) |  | [`scipy.stats.uniform`](../reference/stats.md#stats-uniform) |
| [`vonmises`](vonmises.md) | `kappa` | [`scipy.stats.vonmises`](../reference/stats.md#stats-vonmises) |
| [`vonmises_line`](vonmises_line.md) | `kappa` | [`scipy.stats.vonmises_line`](../reference/stats.md#stats-vonmises-line) |
| [`wald`](wald.md) |  | [`scipy.stats.wald`](../reference/stats.md#stats-wald) |
| [`weibull_max`](weibull_max.md) | `c` | [`scipy.stats.weibull_max`](../reference/stats.md#stats-weibull-max) |
| [`weibull_min`](weibull_min.md) | `c` | [`scipy.stats.weibull_min`](../reference/stats.md#stats-weibull-min) |
| [`wrapcauchy`](wrapcauchy.md) | `c` | [`scipy.stats.wrapcauchy`](../reference/stats.md#stats-wrapcauchy) |

## Discrete distributions

| Family | Shape parameters | Import |
| --- | --- | --- |
| [`bernoulli`](bernoulli.md) | `p` | [`scipy.stats.bernoulli`](../reference/stats.md#stats-bernoulli) |
| [`betabinom`](betabinom.md) | `n, a, b` | [`scipy.stats.betabinom`](../reference/stats.md#stats-betabinom) |
| [`betanbinom`](betanbinom.md) | `n, a, b` | [`scipy.stats.betanbinom`](../reference/stats.md#stats-betanbinom) |
| [`binom`](binom.md) | `n, p` | [`scipy.stats.binom`](../reference/stats.md#stats-binom) |
| [`boltzmann`](boltzmann.md) | `lambda_, N` | [`scipy.stats.boltzmann`](../reference/stats.md#stats-boltzmann) |
| [`dlaplace`](dlaplace.md) | `a` | [`scipy.stats.dlaplace`](../reference/stats.md#stats-dlaplace) |
| [`geom`](geom.md) | `p` | [`scipy.stats.geom`](../reference/stats.md#stats-geom) |
| [`hypergeom`](hypergeom.md) | `M, n, N` | [`scipy.stats.hypergeom`](../reference/stats.md#stats-hypergeom) |
| [`logser`](logser.md) | `p` | [`scipy.stats.logser`](../reference/stats.md#stats-logser) |
| [`nbinom`](nbinom.md) | `n, p` | [`scipy.stats.nbinom`](../reference/stats.md#stats-nbinom) |
| [`nchypergeom_fisher`](nchypergeom_fisher.md) | `M, n, N, odds` | [`scipy.stats.nchypergeom_fisher`](../reference/stats.md#stats-nchypergeom-fisher) |
| [`nchypergeom_wallenius`](nchypergeom_wallenius.md) | `M, n, N, odds` | [`scipy.stats.nchypergeom_wallenius`](../reference/stats.md#stats-nchypergeom-wallenius) |
| [`nhypergeom`](nhypergeom.md) | `M, n, r` | [`scipy.stats.nhypergeom`](../reference/stats.md#stats-nhypergeom) |
| [`planck`](planck.md) | `lambda_` | [`scipy.stats.planck`](../reference/stats.md#stats-planck) |
| [`poisson`](poisson.md) | `mu` | [`scipy.stats.poisson`](../reference/stats.md#stats-poisson) |
| [`poisson_binom`](poisson_binom.md) | `p` | [`scipy.stats.poisson_binom`](../reference/stats.md#stats-poisson-binom) |
| [`randint`](randint.md) | `low, high` | [`scipy.stats.randint`](../reference/stats.md#stats-randint) |
| [`skellam`](skellam.md) | `mu1, mu2` | [`scipy.stats.skellam`](../reference/stats.md#stats-skellam) |
| [`yulesimon`](yulesimon.md) | `alpha` | [`scipy.stats.yulesimon`](../reference/stats.md#stats-yulesimon) |
| [`zipf`](zipf.md) | `a` | [`scipy.stats.zipf`](../reference/stats.md#stats-zipf) |
| [`zipfian`](zipfian.md) | `a, n` | [`scipy.stats.zipfian`](../reference/stats.md#stats-zipfian) |

## Multivariate distributions

| Family | Shape parameters | Import |
| --- | --- | --- |
| [`dirichlet`](dirichlet.md) | See signature | [`scipy.stats.dirichlet`](../reference/stats.md#stats-dirichlet) |
| [`dirichlet_multinomial`](dirichlet_multinomial.md) | See signature | [`scipy.stats.dirichlet_multinomial`](../reference/stats.md#stats-dirichlet-multinomial) |
| [`invwishart`](invwishart.md) | See signature | [`scipy.stats.invwishart`](../reference/stats.md#stats-invwishart) |
| [`matrix_normal`](matrix_normal.md) | See signature | [`scipy.stats.matrix_normal`](../reference/stats.md#stats-matrix-normal) |
| [`matrix_t`](matrix_t.md) | See signature | [`scipy.stats.matrix_t`](../reference/stats.md#stats-matrix-t) |
| [`multinomial`](multinomial.md) | See signature | [`scipy.stats.multinomial`](../reference/stats.md#stats-multinomial) |
| [`multivariate_hypergeom`](multivariate_hypergeom.md) | See signature | [`scipy.stats.multivariate_hypergeom`](../reference/stats.md#stats-multivariate-hypergeom) |
| [`multivariate_normal`](multivariate_normal.md) | See signature | [`scipy.stats.multivariate_normal`](../reference/stats.md#stats-multivariate-normal) |
| [`multivariate_t`](multivariate_t.md) | See signature | [`scipy.stats.multivariate_t`](../reference/stats.md#stats-multivariate-t) |
| [`normal_inverse_gamma`](normal_inverse_gamma.md) | See signature | [`scipy.stats.normal_inverse_gamma`](../reference/stats.md#stats-normal-inverse-gamma) |
| [`ortho_group`](ortho_group.md) | See signature | [`scipy.stats.ortho_group`](../reference/stats.md#stats-ortho-group) |
| [`random_correlation`](random_correlation.md) | See signature | [`scipy.stats.random_correlation`](../reference/stats.md#stats-random-correlation) |
| [`random_table`](random_table.md) | See signature | [`scipy.stats.random_table`](../reference/stats.md#stats-random-table) |
| [`special_ortho_group`](special_ortho_group.md) | See signature | [`scipy.stats.special_ortho_group`](../reference/stats.md#stats-special-ortho-group) |
| [`uniform_direction`](uniform_direction.md) | See signature | [`scipy.stats.uniform_direction`](../reference/stats.md#stats-uniform-direction) |
| [`unitary_group`](unitary_group.md) | See signature | [`scipy.stats.unitary_group`](../reference/stats.md#stats-unitary-group) |
| [`vonmises_fisher`](vonmises_fisher.md) | See signature | [`scipy.stats.vonmises_fisher`](../reference/stats.md#stats-vonmises-fisher) |
| [`wishart`](wishart.md) | See signature | [`scipy.stats.wishart`](../reference/stats.md#stats-wishart) |

## Other exports

| Family | Shape parameters | Import |
| --- | --- | --- |
| [`reciprocal`](reciprocal.md) | `a, b` | [`scipy.stats.reciprocal`](../reference/stats.md#stats-reciprocal) |
