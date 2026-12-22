# `integrate.rules`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`integrate/_rules/__init__.py`](#file-scipy-integrate-_rules-__init__-py) · [`integrate/_rules/_base.py`](#file-scipy-integrate-_rules-_base-py) · [`integrate/_rules/_gauss_kronrod.py`](#file-scipy-integrate-_rules-_gauss_kronrod-py) · [`integrate/_rules/_gauss_legendre.py`](#file-scipy-integrate-_rules-_gauss_legendre-py) · [`integrate/_rules/_genz_malik.py`](#file-scipy-integrate-_rules-_genz_malik-py)

<a id="file-scipy-integrate-_rules-__init__-py"></a>

## [`scipy/integrate/_rules/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-integrate-_rules-_base-py"></a>

## [`scipy/integrate/_rules/_base.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py)

- [ ] <a id="scipy-integrate-_rules-_base-py-l6-rule"></a>[`Rule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L6) · `class` · L6
- [ ] <a id="scipy-integrate-_rules-_base-py-l67-rule-estimate"></a>[`Rule.estimate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L67) · `method` · L67
- [ ] <a id="scipy-integrate-_rules-_base-py-l102-rule-estimate-error"></a>[`Rule.estimate_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L102) · `method` · L102
- [ ] <a id="scipy-integrate-_rules-_base-py-l154-fixedrule"></a>[`FixedRule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L154) · `class` · L154
- [ ] <a id="scipy-integrate-_rules-_base-py-l194-fixedrule-init"></a>[`FixedRule.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L194) · `method` · L194
- [ ] <a id="scipy-integrate-_rules-_base-py-l198-fixedrule-nodes-and-weights"></a>[`FixedRule.nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L198) · `method` · L198
- [ ] <a id="scipy-integrate-_rules-_base-py-l201-fixedrule-estimate"></a>[`FixedRule.estimate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L201) · `method` · L201
- [ ] <a id="scipy-integrate-_rules-_base-py-l245-nestedfixedrule"></a>[`NestedFixedRule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L245) · `class` · L245
- [ ] <a id="scipy-integrate-_rules-_base-py-l285-nestedfixedrule-init"></a>[`NestedFixedRule.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L285) · `method` · L285
- [ ] <a id="scipy-integrate-_rules-_base-py-l291-nestedfixedrule-nodes-and-weights"></a>[`NestedFixedRule.nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L291) · `method` · L291
- [ ] <a id="scipy-integrate-_rules-_base-py-l298-nestedfixedrule-lower-nodes-and-weights"></a>[`NestedFixedRule.lower_nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L298) · `method` · L298
- [ ] <a id="scipy-integrate-_rules-_base-py-l304-nestedfixedrule-estimate-error"></a>[`NestedFixedRule.estimate_error`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L304) · `method` · L304
- [ ] <a id="scipy-integrate-_rules-_base-py-l352-productnestedfixed"></a>[`ProductNestedFixed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L352) · `class` · L352
- [ ] <a id="scipy-integrate-_rules-_base-py-l396-productnestedfixed-init"></a>[`ProductNestedFixed.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L396) · `method` · L396
- [ ] <a id="scipy-integrate-_rules-_base-py-l406-productnestedfixed-nodes-and-weights"></a>[`ProductNestedFixed.nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L406) · `method` · L406
- [ ] <a id="scipy-integrate-_rules-_base-py-l424-productnestedfixed-lower-nodes-and-weights"></a>[`ProductNestedFixed.lower_nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L424) · `method` · L424
- [ ] <a id="scipy-integrate-_rules-_base-py-l442-cartesian-product"></a>[`_cartesian_product`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L442) · `function` · L442
- [ ] <a id="scipy-integrate-_rules-_base-py-l451-split-subregion"></a>[`_split_subregion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L451) · `function` · L451
- [ ] <a id="scipy-integrate-_rules-_base-py-l476-apply-fixed-rule"></a>[`_apply_fixed_rule`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_base.py#L476) · `function` · L476

<a id="file-scipy-integrate-_rules-_gauss_kronrod-py"></a>

## [`scipy/integrate/_rules/_gauss_kronrod.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_kronrod.py)

- [ ] <a id="scipy-integrate-_rules-_gauss_kronrod-py-l9-gausskronrodquadrature"></a>[`GaussKronrodQuadrature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_kronrod.py#L9) · `class` · L9
- [ ] <a id="scipy-integrate-_rules-_gauss_kronrod-py-l82-gausskronrodquadrature-init"></a>[`GaussKronrodQuadrature.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_kronrod.py#L82) · `method` · L82
- [ ] <a id="scipy-integrate-_rules-_gauss_kronrod-py-l99-gausskronrodquadrature-nodes-and-weights"></a>[`GaussKronrodQuadrature.nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_kronrod.py#L99) · `method` · L99
- [ ] <a id="scipy-integrate-_rules-_gauss_kronrod-py-l201-gausskronrodquadrature-lower-nodes-and-weights"></a>[`GaussKronrodQuadrature.lower_nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_kronrod.py#L201) · `method` · L201

<a id="file-scipy-integrate-_rules-_gauss_legendre-py"></a>

## [`scipy/integrate/_rules/_gauss_legendre.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_legendre.py)

- [ ] <a id="scipy-integrate-_rules-_gauss_legendre-py-l10-gausslegendrequadrature"></a>[`GaussLegendreQuadrature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_legendre.py#L10) · `class` · L10
- [ ] <a id="scipy-integrate-_rules-_gauss_legendre-py-l41-gausslegendrequadrature-init"></a>[`GaussLegendreQuadrature.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_legendre.py#L41) · `method` · L41
- [ ] <a id="scipy-integrate-_rules-_gauss_legendre-py-l55-gausslegendrequadrature-nodes-and-weights"></a>[`GaussLegendreQuadrature.nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_gauss_legendre.py#L55) · `method` · L55

<a id="file-scipy-integrate-_rules-_genz_malik-py"></a>

## [`scipy/integrate/_rules/_genz_malik.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_genz_malik.py)

- [ ] <a id="scipy-integrate-_rules-_genz_malik-py-l11-genzmalikcubature"></a>[`GenzMalikCubature`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_genz_malik.py#L11) · `class` · L11
- [ ] <a id="scipy-integrate-_rules-_genz_malik-py-l59-genzmalikcubature-init"></a>[`GenzMalikCubature.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_genz_malik.py#L59) · `method` · L59
- [ ] <a id="scipy-integrate-_rules-_genz_malik-py-l77-genzmalikcubature-nodes-and-weights"></a>[`GenzMalikCubature.nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_genz_malik.py#L77) · `method` · L77
- [ ] <a id="scipy-integrate-_rules-_genz_malik-py-l133-genzmalikcubature-lower-nodes-and-weights"></a>[`GenzMalikCubature.lower_nodes_and_weights`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_genz_malik.py#L133) · `method` · L133
- [ ] <a id="scipy-integrate-_rules-_genz_malik-py-l179-distinct-permutations"></a>[`_distinct_permutations`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/integrate/_rules/_genz_malik.py#L179) · `function` · L179
