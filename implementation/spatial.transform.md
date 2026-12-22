# `spatial.transform`

[Source index](README.md) · [Public paths](public.csv) · [Topics](../README.md)

[`spatial/transform/__init__.py`](#file-scipy-spatial-transform-__init__-py) · [`spatial/transform/_rigid_transform.py`](#file-scipy-spatial-transform-_rigid_transform-py) · [`spatial/transform/_rigid_transform_cy.pyx`](#file-scipy-spatial-transform-_rigid_transform_cy-pyx) · [`spatial/transform/_rigid_transform_xp.py`](#file-scipy-spatial-transform-_rigid_transform_xp-py) · [`spatial/transform/_rotation.py`](#file-scipy-spatial-transform-_rotation-py) · [`spatial/transform/_rotation_cy.pyx`](#file-scipy-spatial-transform-_rotation_cy-pyx)

[`spatial/transform/_rotation_groups.py`](#file-scipy-spatial-transform-_rotation_groups-py) · [`spatial/transform/_rotation_spline.py`](#file-scipy-spatial-transform-_rotation_spline-py) · [`spatial/transform/_rotation_xp.py`](#file-scipy-spatial-transform-_rotation_xp-py) · [`spatial/transform/rotation.py`](#file-scipy-spatial-transform-rotation-py)

<a id="file-scipy-spatial-transform-__init__-py"></a>

## [`scipy/spatial/transform/__init__.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/__init__.py)

File-level declarations or support code. No separate definition is indexed.


<a id="file-scipy-spatial-transform-_rigid_transform-py"></a>

## [`scipy/spatial/transform/_rigid_transform.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py)

- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l31-select-backend"></a>[`select_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L31) · `function` · L31
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l45-normalize-dual-quaternion"></a>[`normalize_dual_quaternion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L45) · `function` · L45
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l97-rigidtransform"></a>[`RigidTransform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L97) · `class` · L97
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l431-rigidtransform-init"></a>[`RigidTransform.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L431) · `method` · L431
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l472-rigidtransform-repr"></a>[`RigidTransform.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L472) · `method` · L472
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l479-rigidtransform-from-matrix"></a>[`RigidTransform.from_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L479) · `method` · L479
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l551-rigidtransform-from-rotation"></a>[`RigidTransform.from_rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L551) · `method` · L551
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l618-rigidtransform-from-translation"></a>[`RigidTransform.from_translation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L618) · `method` · L618
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l690-rigidtransform-from-components"></a>[`RigidTransform.from_components`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L690) · `method` · L690
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l758-rigidtransform-from-exp-coords"></a>[`RigidTransform.from_exp_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L758) · `method` · L758
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l850-rigidtransform-from-dual-quat"></a>[`RigidTransform.from_dual_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L850) · `method` · L850
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l905-rigidtransform-identity"></a>[`RigidTransform.identity`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L905) · `method` · L905
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l993-rigidtransform-concatenate"></a>[`RigidTransform.concatenate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L993) · `method` · L993
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1034-rigidtransform-mean"></a>[`RigidTransform.mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1034) · `method` · L1034
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1106-rigidtransform-as-matrix"></a>[`RigidTransform.as_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1106) · `method` · L1106
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1159-rigidtransform-as-components"></a>[`RigidTransform.as_components`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1159) · `method` · L1159
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1218-rigidtransform-as-exp-coords"></a>[`RigidTransform.as_exp_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1218) · `method` · L1218
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1249-rigidtransform-as-dual-quat"></a>[`RigidTransform.as_dual_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1249) · `method` · L1249
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1290-rigidtransform-len"></a>[`RigidTransform.__len__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1290) · `method` · L1290
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1336-rigidtransform-getitem"></a>[`RigidTransform.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1336) · `method` · L1336
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1410-rigidtransform-setitem"></a>[`RigidTransform.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1410) · `method` · L1410
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1453-rigidtransform-mul"></a>[`RigidTransform.__mul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1453) · `method` · L1453
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1556-rigidtransform-rmul"></a>[`RigidTransform.__rmul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1556) · `method` · L1556
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1577-rigidtransform-pow"></a>[`RigidTransform.__pow__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1577) · `method` · L1577
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1680-rigidtransform-inv"></a>[`RigidTransform.inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1680) · `method` · L1680
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1743-rigidtransform-apply"></a>[`RigidTransform.apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1743) · `method` · L1743
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1851-rigidtransform-rotation"></a>[`RigidTransform.rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1851) · `method` · L1851
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1882-rigidtransform-translation"></a>[`RigidTransform.translation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1882) · `method` · L1882
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1913-rigidtransform-single"></a>[`RigidTransform.single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1913) · `method` · L1913
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1927-rigidtransform-shape"></a>[`RigidTransform.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1927) · `method` · L1927
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1933-rigidtransform-reduce"></a>[`RigidTransform.__reduce__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1933) · `method` · L1933
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1945-rigidtransform-iter"></a>[`RigidTransform.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1945) · `method` · L1945
- [ ] <a id="scipy-spatial-transform-_rigid_transform-py-l1958-rigidtransform-from-raw-matrix"></a>[`RigidTransform._from_raw_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform.py#L1958) · `method` · L1958

<a id="file-scipy-spatial-transform-_rigid_transform_cy-pyx"></a>

## [`scipy/spatial/transform/_rigid_transform_cy.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx)

- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l17-from-matrix"></a>[`from_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L17) · `cython` · L17
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l54-from-rotation"></a>[`from_rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L54) · `cython` · L54
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l74-from-translation"></a>[`from_translation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L74) · `cython` · L74
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l100-from-exp-coords"></a>[`from_exp_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L100) · `cython` · L100
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l120-from-dual-quat"></a>[`from_dual_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L120) · `cython` · L120
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l150-as-exp-coords"></a>[`as_exp_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L150) · `cython` · L150
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l163-as-dual-quat"></a>[`as_dual_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L163) · `cython` · L163
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l184-compose-transforms"></a>[`compose_transforms`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L184) · `cython` · L184
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l198-inv"></a>[`inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L198) · `cython` · L198
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l209-apply"></a>[`apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L209) · `cython` · L209
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l234-pow"></a>[`pow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L234) · `cython` · L234
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l248-mean"></a>[`mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L248) · `cython` · L248
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l298-setitem"></a>[`setitem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L298) · `cython` · L298
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l307-create-skew-matrix"></a>[`_create_skew_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L307) · `cython` · L307
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l319-compute-se3-exp-translation-transform"></a>[`_compute_se3_exp_translation_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L319) · `cython` · L319
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l340-compute-se3-log-translation-transform"></a>[`_compute_se3_log_translation_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L340) · `cython` · L340
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l358-normalize-dual-quaternion"></a>[`normalize_dual_quaternion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L358) · `cython` · L358
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l368-normalize-dual-quaternion"></a>[`_normalize_dual_quaternion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L368) · `cython` · L368
- [ ] <a id="scipy-spatial-transform-_rigid_transform_cy-pyx-l395-create-transformation-matrix"></a>[`_create_transformation_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_cy.pyx#L395) · `cython` · L395

<a id="file-scipy-spatial-transform-_rigid_transform_xp-py"></a>

## [`scipy/spatial/transform/_rigid_transform_xp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py)

- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l29-from-matrix"></a>[`from_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L29) · `function` · L29
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l67-from-rotation"></a>[`from_rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L67) · `function` · L67
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l78-from-translation"></a>[`from_translation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L78) · `function` · L78
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l102-from-components"></a>[`from_components`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L102) · `function` · L102
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l106-from-exp-coords"></a>[`from_exp_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L106) · `function` · L106
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l114-from-dual-quat"></a>[`from_dual_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L114) · `function` · L114
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l138-as-exp-coords"></a>[`as_exp_coords`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L138) · `function` · L138
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l147-as-dual-quat"></a>[`as_dual_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L147) · `function` · L147
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l169-compose-transforms"></a>[`compose_transforms`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L169) · `function` · L169
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l182-inv"></a>[`inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L182) · `function` · L182
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l196-apply"></a>[`apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L196) · `function` · L196
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l219-pow"></a>[`pow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L219) · `function` · L219
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l251-mean"></a>[`mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L251) · `function` · L251
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l313-setitem"></a>[`setitem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L313) · `function` · L313
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l326-normalize-dual-quaternion"></a>[`normalize_dual_quaternion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L326) · `function` · L326
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l333-create-transformation-matrix"></a>[`_create_transformation_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L333) · `function` · L333
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l353-compute-se3-exp-translation-transform"></a>[`_compute_se3_exp_translation_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L353) · `function` · L353
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l384-compute-se3-log-translation-transform"></a>[`_compute_se3_log_translation_transform`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L384) · `function` · L384
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l407-create-skew-matrix"></a>[`_create_skew_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L407) · `function` · L407
- [ ] <a id="scipy-spatial-transform-_rigid_transform_xp-py-l420-normalize-dual-quaternion"></a>[`_normalize_dual_quaternion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rigid_transform_xp.py#L420) · `function` · L420

<a id="file-scipy-spatial-transform-_rotation-py"></a>

## [`scipy/spatial/transform/_rotation.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py)

- [ ] <a id="scipy-spatial-transform-_rotation-py-l27-select-backend"></a>[`select_backend`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L27) · `function` · L27
- [ ] <a id="scipy-spatial-transform-_rotation-py-l40-promote"></a>[`_promote`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L40) · `function` · L40
- [ ] <a id="scipy-spatial-transform-_rotation-py-l104-rotation"></a>[`Rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L104) · `class` · L104
- [ ] <a id="scipy-spatial-transform-_rotation-py-l408-rotation-init"></a>[`Rotation.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L408) · `method` · L408
- [ ] <a id="scipy-spatial-transform-_rotation-py-l435-rotation-from-quat"></a>[`Rotation.from_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L435) · `method` · L435
- [ ] <a id="scipy-spatial-transform-_rotation-py-l534-rotation-from-matrix"></a>[`Rotation.from_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L534) · `method` · L534
- [ ] <a id="scipy-spatial-transform-_rotation-py-l659-rotation-from-rotvec"></a>[`Rotation.from_rotvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L659) · `method` · L659
- [ ] <a id="scipy-spatial-transform-_rotation-py-l730-rotation-from-euler"></a>[`Rotation.from_euler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L730) · `method` · L730
- [ ] <a id="scipy-spatial-transform-_rotation-py-l818-rotation-from-davenport"></a>[`Rotation.from_davenport`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L818) · `method` · L818
- [ ] <a id="scipy-spatial-transform-_rotation-py-l934-rotation-from-mrp"></a>[`Rotation.from_mrp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L934) · `method` · L934
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1004-rotation-as-quat"></a>[`Rotation.as_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1004) · `method` · L1004
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1093-rotation-as-matrix"></a>[`Rotation.as_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1093) · `method` · L1093
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1158-rotation-as-rotvec"></a>[`Rotation.as_rotvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1158) · `method` · L1158
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1226-rotation-as-euler"></a>[`Rotation.as_euler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1226) · `method` · L1226
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1324-rotation-as-davenport"></a>[`Rotation.as_davenport`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1324) · `method` · L1324
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1450-rotation-as-mrp"></a>[`Rotation.as_mrp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1450) · `method` · L1450
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1515-rotation-concatenate"></a>[`Rotation.concatenate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1515) · `method` · L1515
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1575-rotation-apply"></a>[`Rotation.apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1575) · `method` · L1575
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1715-rotation-mul"></a>[`Rotation.__mul__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1715) · `method` · L1715
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1807-rotation-pow"></a>[`Rotation.__pow__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1807) · `method` · L1807
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1879-rotation-inv"></a>[`Rotation.inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1879) · `method` · L1879
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1916-rotation-magnitude"></a>[`Rotation.magnitude`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1916) · `method` · L1916
- [ ] <a id="scipy-spatial-transform-_rotation-py-l1955-rotation-approx-equal"></a>[`Rotation.approx_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L1955) · `method` · L1955
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2005-rotation-mean"></a>[`Rotation.mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2005) · `method` · L2005
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2060-rotation-reduce"></a>[`Rotation.reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2060) · `method` · L2060
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2111-rotation-create-group"></a>[`Rotation.create_group`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2111) · `method` · L2111
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2150-rotation-getitem"></a>[`Rotation.__getitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2150) · `method` · L2150
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2233-rotation-setitem"></a>[`Rotation.__setitem__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2233) · `method` · L2233
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2263-rotation-identity"></a>[`Rotation.identity`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2263) · `method` · L2263
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2293-rotation-random"></a>[`Rotation.random`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2293) · `method` · L2293
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2360-rotation-align-vectors"></a>[`Rotation.align_vectors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2360) · `method` · L2360
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2581-rotation-getstate"></a>[`Rotation.__getstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2581) · `method` · L2581
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2584-rotation-setstate"></a>[`Rotation.__setstate__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2584) · `method` · L2584
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2593-rotation-single"></a>[`Rotation.single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2593) · `method` · L2593
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2598-rotation-shape"></a>[`Rotation.shape`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2598) · `method` · L2598
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2604-rotation-bool"></a>[`Rotation.__bool__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2604) · `method` · L2604
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2611-rotation-len"></a>[`Rotation.__len__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2611) · `method` · L2611
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2629-rotation-repr"></a>[`Rotation.__repr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2629) · `method` · L2629
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2635-rotation-iter"></a>[`Rotation.__iter__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2635) · `method` · L2635
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2647-rotation-from-raw-quat"></a>[`Rotation._from_raw_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2647) · `method` · L2647
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2676-slerp"></a>[`Slerp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2676) · `class` · L2676
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2757-slerp-init"></a>[`Slerp.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2757) · `method` · L2757
- [ ] <a id="scipy-spatial-transform-_rotation-py-l2799-slerp-call"></a>[`Slerp.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation.py#L2799) · `method` · L2799

<a id="file-scipy-spatial-transform-_rotation_cy-pyx"></a>

## [`scipy/spatial/transform/_rotation_cy.pyx`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx)

- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l16-empty1"></a>[`_empty1`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L16) · `cython` · L16
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l20-empty2"></a>[`_empty2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L20) · `cython` · L20
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l24-empty3"></a>[`_empty3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L24) · `cython` · L24
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l28-zeros2"></a>[`_zeros2`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L28) · `cython` · L28
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l37-cross3"></a>[`_cross3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L37) · `cython` · L37
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l46-dot3"></a>[`_dot3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L46) · `cython` · L46
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l51-norm3"></a>[`_norm3`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L51) · `cython` · L51
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l56-normalize4"></a>[`_normalize4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L56) · `cython` · L56
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l71-argmax4"></a>[`_argmax4`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L71) · `cython` · L71
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l90-elementary-basis-vector"></a>[`_elementary_basis_vector`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L90) · `cython` · L90
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l97-elementary-basis-index"></a>[`_elementary_basis_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L97) · `cython` · L97
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l106-quat-canonical-single"></a>[`_quat_canonical_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L106) · `cython` · L106
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l118-quat-canonical"></a>[`_quat_canonical`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L118) · `cython` · L118
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l125-get-angles"></a>[`_get_angles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L125) · `cython` · L125
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l189-compute-euler-from-quat"></a>[`_compute_euler_from_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L189) · `cython` · L189
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l251-compute-davenport-from-quat"></a>[`_compute_davenport_from_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L251) · `cython` · L251
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l318-compose-quat-single"></a>[`_compose_quat_single`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L318) · `cython` · L318
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l330-compose-quat"></a>[`_compose_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L330) · `cython` · L330
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l352-compose-quat"></a>[`compose_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L352) · `cython` · L352
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l356-make-elementary-quat"></a>[`_make_elementary_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L356) · `cython` · L356
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l374-elementary-quat-compose"></a>[`_elementary_quat_compose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L374) · `cython` · L374
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l394-from-quat"></a>[`from_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L394) · `cython` · L394
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l422-from-euler"></a>[`from_euler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L422) · `cython` · L422
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l464-from-matrix"></a>[`from_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L464) · `cython` · L464
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l518-from-matrix-orthogonal"></a>[`_from_matrix_orthogonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L518) · `cython` · L518
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l567-from-rotvec"></a>[`from_rotvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L567) · `cython` · L567
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l613-from-mrp"></a>[`from_mrp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L613) · `cython` · L613
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l651-as-quat"></a>[`as_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L651) · `cython` · L651
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l665-as-matrix"></a>[`as_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L665) · `cython` · L665
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l709-as-rotvec"></a>[`as_rotvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L709) · `cython` · L709
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l740-as-mrp"></a>[`as_mrp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L740) · `cython` · L740
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l763-as-euler"></a>[`as_euler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L763) · `cython` · L763
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l846-as-davenport"></a>[`as_davenport`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L846) · `cython` · L846
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l897-inv"></a>[`inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L897) · `cython` · L897
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l908-random"></a>[`random`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L908) · `cython` · L908
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l925-identity"></a>[`identity`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L925) · `cython` · L925
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l942-magnitude"></a>[`magnitude`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L942) · `cython` · L942
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l955-approx-equal"></a>[`approx_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L955) · `cython` · L955
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l979-mean"></a>[`mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L979) · `cython` · L979
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l1025-reduce"></a>[`reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L1025) · `cython` · L1025
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l1047-reduce-split-rotation"></a>[`reduce.split_rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L1047) · `cython` · L1047
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l1076-apply"></a>[`apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L1076) · `cython` · L1076
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l1105-setitem"></a>[`setitem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L1105) · `cython` · L1105
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l1113-align-vectors"></a>[`align_vectors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L1113) · `cython` · L1113
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l1286-pow"></a>[`pow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L1286) · `cython` · L1286
- [ ] <a id="scipy-spatial-transform-_rotation_cy-pyx-l1303-from-davenport"></a>[`from_davenport`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_cy.pyx#L1303) · `cython` · L1303

<a id="file-scipy-spatial-transform-_rotation_groups-py"></a>

## [`scipy/spatial/transform/_rotation_groups.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_groups.py)

- [ ] <a id="scipy-spatial-transform-_rotation_groups-py-l5-icosahedral"></a>[`icosahedral`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_groups.py#L5) · `function` · L5
- [ ] <a id="scipy-spatial-transform-_rotation_groups-py-l61-octahedral"></a>[`octahedral`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_groups.py#L61) · `function` · L61
- [ ] <a id="scipy-spatial-transform-_rotation_groups-py-l79-tetrahedral"></a>[`tetrahedral`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_groups.py#L79) · `function` · L79
- [ ] <a id="scipy-spatial-transform-_rotation_groups-py-l93-dicyclic"></a>[`dicyclic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_groups.py#L93) · `function` · L93
- [ ] <a id="scipy-spatial-transform-_rotation_groups-py-l102-cyclic"></a>[`cyclic`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_groups.py#L102) · `function` · L102
- [ ] <a id="scipy-spatial-transform-_rotation_groups-py-l108-create-group"></a>[`create_group`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_groups.py#L108) · `function` · L108

<a id="file-scipy-spatial-transform-_rotation_spline-py"></a>

## [`scipy/spatial/transform/_rotation_spline.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py)

- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l6-create-skew-matrix"></a>[`_create_skew_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L6) · `function` · L6
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l28-matrix-vector-product-of-stacks"></a>[`_matrix_vector_product_of_stacks`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L28) · `function` · L28
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l33-angular-rate-to-rotvec-dot-matrix"></a>[`_angular_rate_to_rotvec_dot_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L33) · `function` · L33
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l68-rotvec-dot-to-angular-rate-matrix"></a>[`_rotvec_dot_to_angular_rate_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L68) · `function` · L68
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l107-angular-acceleration-nonlinear-term"></a>[`_angular_acceleration_nonlinear_term`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L107) · `function` · L107
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l154-compute-angular-rate"></a>[`_compute_angular_rate`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L154) · `function` · L154
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l172-compute-angular-acceleration"></a>[`_compute_angular_acceleration`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L172) · `function` · L172
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l192-create-block-3-diagonal-matrix"></a>[`_create_block_3_diagonal_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L192) · `function` · L192
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l251-rotationspline"></a>[`RotationSpline`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L251) · `class` · L251
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l331-rotationspline-solve-for-angular-rates"></a>[`RotationSpline._solve_for_angular_rates`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L331) · `method` · L331
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l364-rotationspline-init"></a>[`RotationSpline.__init__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L364) · `method` · L364
- [ ] <a id="scipy-spatial-transform-_rotation_spline-py-l415-rotationspline-call"></a>[`RotationSpline.__call__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_spline.py#L415) · `method` · L415

<a id="file-scipy-spatial-transform-_rotation_xp-py"></a>

## [`scipy/spatial/transform/_rotation_xp.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py)

- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l33-from-quat"></a>[`from_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L33) · `function` · L33
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l51-from-matrix"></a>[`from_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L51) · `function` · L51
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l89-from-matrix-orthogonal"></a>[`_from_matrix_orthogonal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L89) · `function` · L89
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l159-from-rotvec"></a>[`from_rotvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L159) · `function` · L159
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l182-from-mrp"></a>[`from_mrp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L182) · `function` · L182
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l192-from-euler"></a>[`from_euler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L192) · `function` · L192
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l227-from-davenport"></a>[`from_davenport`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L227) · `function` · L227
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l291-as-quat"></a>[`as_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L291) · `function` · L291
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l302-as-matrix"></a>[`as_matrix`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L302) · `function` · L302
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l336-as-rotvec"></a>[`as_rotvec`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L336) · `function` · L336
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l357-as-mrp"></a>[`as_mrp`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L357) · `function` · L357
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l365-as-euler"></a>[`as_euler`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L365) · `function` · L365
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l404-as-davenport"></a>[`as_davenport`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L404) · `function` · L404
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l457-inv"></a>[`inv`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L457) · `function` · L457
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l461-magnitude"></a>[`magnitude`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L461) · `function` · L461
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l469-approx-equal"></a>[`approx_equal`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L469) · `function` · L469
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l493-mean"></a>[`mean`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L493) · `function` · L493
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l556-reduce"></a>[`reduce`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L556) · `function` · L556
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l631-apply"></a>[`apply`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L631) · `function` · L631
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l648-setitem"></a>[`setitem`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L648) · `function` · L648
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l654-align-vectors"></a>[`align_vectors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L654) · `function` · L654
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l751-align-vectors"></a>[`_align_vectors`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L751) · `function` · L751
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l785-align-vectors-fixed"></a>[`_align_vectors_fixed`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L785) · `function` · L785
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l926-pow"></a>[`pow`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L926) · `function` · L926
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l958-normalize-quaternion"></a>[`_normalize_quaternion`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L958) · `function` · L958
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l969-quat-canonical"></a>[`_quat_canonical`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L969) · `function` · L969
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l981-elementary-basis-index"></a>[`_elementary_basis_index`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L981) · `function` · L981
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l991-compute-davenport-from-quat"></a>[`_compute_davenport_from_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L991) · `function` · L991
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l1035-elementary-quat-compose"></a>[`_elementary_quat_compose`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L1035) · `function` · L1035
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l1045-make-elementary-quat"></a>[`_make_elementary_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L1045) · `function` · L1045
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l1052-get-angles"></a>[`_get_angles`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L1052) · `function` · L1052
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l1114-compose-quat"></a>[`compose_quat`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L1114) · `function` · L1114
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l1130-split-rotation"></a>[`_split_rotation`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L1130) · `function` · L1130
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l1135-deg2rad"></a>[`_deg2rad`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L1135) · `function` · L1135
- [ ] <a id="scipy-spatial-transform-_rotation_xp-py-l1139-rad2deg"></a>[`_rad2deg`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/_rotation_xp.py#L1139) · `function` · L1139

<a id="file-scipy-spatial-transform-rotation-py"></a>

## [`scipy/spatial/transform/rotation.py`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/rotation.py)

- [ ] <a id="scipy-spatial-transform-rotation-py-l14-dir"></a>[`__dir__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/rotation.py#L14) · `function` · L14
- [ ] <a id="scipy-spatial-transform-rotation-py-l18-getattr"></a>[`__getattr__`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/spatial/transform/rotation.py#L18) · `function` · L18
