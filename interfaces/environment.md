# Environment variables

[All topics](../README.md) · [Audit guide](../guide.md)

<a id="section-test-configuration"></a>

## Test configuration

- [ ] <a id="omp-num-threads"></a>[`OMP_NUM_THREADS`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/conftest.py#L146) · Thread limits in test workers · Implementation spelling
- [ ] <a id="pytest-xdist-worker-count"></a>[`PYTEST_XDIST_WORKER_COUNT`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/conftest.py#L141) · Test worker concurrency · Implementation spelling
- [ ] <a id="scipy-available-mem"></a>[`SCIPY_AVAILABLE_MEM`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_testutils.py#L227) · Memory threshold for large tests · Implementation spelling
- [ ] <a id="scipy-default-dtype"></a>[`SCIPY_DEFAULT_DTYPE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/conftest.py#L212) · Default tensor dtype in backend tests
- [ ] <a id="scipy-hypothesis-profile"></a>[`SCIPY_HYPOTHESIS_PROFILE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/conftest.py#L571) · Property-based test profile
- [ ] <a id="scipy-xfail"></a>[`SCIPY_XFAIL`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/tests/test_fit.py#L112) · Expected-failure selection for distribution fit tests · Implementation spelling
- [ ] <a id="scipy-xslow"></a>[`SCIPY_XSLOW`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/conftest.py#L112) · Selection of very slow tests

<a id="section-array-backends"></a>

## Array backends

- [ ] <a id="scipy-array-api"></a>[`SCIPY_ARRAY_API`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_override.py#L27) · Array API dispatch and backend selection
- [ ] <a id="scipy-device"></a>[`SCIPY_DEVICE`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/_lib/_array_api_override.py#L29) · Device for backend-dependent operations and tests
