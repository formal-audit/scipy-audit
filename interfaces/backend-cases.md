# CPU and GPU examples

[All topics](../README.md) · [Audit guide](../guide.md)

[Runtime metadata](array-api.csv) · [Reference tables](backends.csv) · [Wrapper changes](../release/configuration-differences.csv) · [Examples](backend-cases.csv) · [Run](../examples/backends.py)

The reference tables describe advertised support. The examples record CPU or GPU inputs, result devices and agreement with NumPy on the chosen values. An output device does not identify every intermediate operation. Exceptions and unadvertised combinations are review leads.

<a id="section-cluster-hierarchy-linkage"></a>

## [`scipy.cluster.hierarchy.linkage`](../reference/cluster.hierarchy.md#cluster-hierarchy-linkage)

- [ ] <a id="cluster-hierarchy-linkage-array-api-strict-cpu-standard"></a>[`scipy.cluster.hierarchy.linkage [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · agrees · CPU · float64
- [ ] <a id="cluster-hierarchy-linkage-dask-cpu-standard"></a>[`scipy.cluster.hierarchy.linkage [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Table ⚠️ merges chunks · agrees · CPU · float64
- [ ] <a id="cluster-hierarchy-linkage-jax-cpu-standard"></a>[`scipy.cluster.hierarchy.linkage [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Table ✅ · agrees · CPU · float64
- [ ] <a id="cluster-hierarchy-linkage-numpy-cpu-standard"></a>[`scipy.cluster.hierarchy.linkage [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Table ✅ · reference · CPU · float64
- [ ] <a id="cluster-hierarchy-linkage-pytorch-cpu-standard"></a>[`scipy.cluster.hierarchy.linkage [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Table ✅ · agrees · CPU · float64
- [ ] <a id="cluster-hierarchy-linkage-cupy-gpu-standard"></a>[`scipy.cluster.hierarchy.linkage [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Table ⛔ · raised TypeError
- [ ] <a id="cluster-hierarchy-linkage-jax-gpu-standard"></a>[`scipy.cluster.hierarchy.linkage [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="cluster-hierarchy-linkage-pytorch-gpu-standard"></a>[`scipy.cluster.hierarchy.linkage [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/cluster/hierarchy/_hierarchy_impl.py#L723) · Table ⛔ · raised TypeError

<a id="section-fft-fft"></a>

## [`scipy.fft.fft`](../reference/fft.md#fft-fft)

- [ ] <a id="fft-fft-array-api-strict-cpu-standard"></a>[`scipy.fft.fft [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · agrees · CPU · complex128
- [ ] <a id="fft-fft-dask-cpu-standard"></a>[`scipy.fft.fft [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Table ⚠️ computes graph · agrees · CPU · complex128
- [ ] <a id="fft-fft-jax-cpu-standard"></a>[`scipy.fft.fft [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Table ✅ · agrees · CPU · complex128
- [ ] <a id="fft-fft-numpy-cpu-standard"></a>[`scipy.fft.fft [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Table ✅ · reference · CPU · complex128
- [ ] <a id="fft-fft-pytorch-cpu-standard"></a>[`scipy.fft.fft [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Table ✅ · agrees · CPU · complex128
- [ ] <a id="fft-fft-cupy-gpu-standard"></a>[`scipy.fft.fft [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Table ✅ · agrees · GPU · complex128
- [ ] <a id="fft-fft-jax-gpu-standard"></a>[`scipy.fft.fft [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Table ✅ · agrees · GPU · complex128
- [ ] <a id="fft-fft-pytorch-gpu-standard"></a>[`scipy.fft.fft [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/fft/_basic.py#L27) · Table ✅ · agrees · GPU · complex128

<a id="section-ndimage-gaussian-filter"></a>

## [`scipy.ndimage.gaussian_filter`](../reference/ndimage.md#ndimage-gaussian-filter)

- [ ] <a id="ndimage-gaussian-filter-array-api-strict-cpu-standard"></a>[`scipy.ndimage.gaussian_filter [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · agrees · CPU · float64
- [ ] <a id="ndimage-gaussian-filter-dask-cpu-standard"></a>[`scipy.ndimage.gaussian_filter [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Table ⚠️ computes graph · agrees · CPU · float64
- [ ] <a id="ndimage-gaussian-filter-jax-cpu-standard"></a>[`scipy.ndimage.gaussian_filter [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Table ⚠️ no JIT · agrees · CPU · float64
- [ ] <a id="ndimage-gaussian-filter-numpy-cpu-standard"></a>[`scipy.ndimage.gaussian_filter [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Table ✅ · reference · CPU · float64
- [ ] <a id="ndimage-gaussian-filter-pytorch-cpu-standard"></a>[`scipy.ndimage.gaussian_filter [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Table ✅ · agrees · CPU · float64
- [ ] <a id="ndimage-gaussian-filter-cupy-gpu-standard"></a>[`scipy.ndimage.gaussian_filter [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Table ✅ · agrees · GPU · float64
- [ ] <a id="ndimage-gaussian-filter-jax-gpu-standard"></a>[`scipy.ndimage.gaussian_filter [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="ndimage-gaussian-filter-pytorch-gpu-standard"></a>[`scipy.ndimage.gaussian_filter [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/ndimage/_filters.py#L758) · Table ⛔ · raised TypeError

<a id="section-signal-convolve"></a>

## [`scipy.signal.convolve`](../reference/signal.md#signal-convolve)

- [ ] <a id="signal-convolve-array-api-strict-cpu-standard"></a>[`scipy.signal.convolve [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · agrees · CPU · float64
- [ ] <a id="signal-convolve-dask-cpu-standard"></a>[`scipy.signal.convolve [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Table ⚠️ computes graph · agrees · CPU · float64
- [ ] <a id="signal-convolve-jax-cpu-standard"></a>[`scipy.signal.convolve [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Table ✅ · agrees · CPU · float64
- [ ] <a id="signal-convolve-numpy-cpu-standard"></a>[`scipy.signal.convolve [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Table ✅ · reference · CPU · float64
- [ ] <a id="signal-convolve-pytorch-cpu-standard"></a>[`scipy.signal.convolve [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Table ✅ · agrees · CPU · float64
- [ ] <a id="signal-convolve-cupy-gpu-standard"></a>[`scipy.signal.convolve [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Table ✅ · agrees · GPU · float64
- [ ] <a id="signal-convolve-jax-gpu-standard"></a>[`scipy.signal.convolve [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Table ✅ · agrees · GPU · float64
- [ ] <a id="signal-convolve-pytorch-gpu-standard"></a>[`scipy.signal.convolve [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/_signaltools.py#L1393) · Table ⛔ · raised TypeError

<a id="section-signal-windows-hann"></a>

## [`scipy.signal.windows.hann`](../reference/signal.windows.md#signal-windows-hann)

- [ ] <a id="signal-windows-hann-array-api-strict-cpu-standard"></a>[`scipy.signal.windows.hann [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · agrees · CPU · float64
- [ ] <a id="signal-windows-hann-dask-cpu-standard"></a>[`scipy.signal.windows.hann [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Table ✅ · agrees · CPU · float64
- [ ] <a id="signal-windows-hann-jax-cpu-standard"></a>[`scipy.signal.windows.hann [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Table ✅ · agrees · CPU · float64
- [ ] <a id="signal-windows-hann-numpy-cpu-standard"></a>[`scipy.signal.windows.hann [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Table ✅ · reference · CPU · float64
- [ ] <a id="signal-windows-hann-pytorch-cpu-standard"></a>[`scipy.signal.windows.hann [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Table ✅ · agrees · CPU · float64
- [ ] <a id="signal-windows-hann-cupy-gpu-standard"></a>[`scipy.signal.windows.hann [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Table ✅ · agrees · GPU · float64
- [ ] <a id="signal-windows-hann-jax-gpu-standard"></a>[`scipy.signal.windows.hann [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Table ✅ · agrees · GPU · float64
- [ ] <a id="signal-windows-hann-pytorch-gpu-standard"></a>[`scipy.signal.windows.hann [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/signal/windows/_windows.py#L795) · Table ✅ · agrees · GPU · float64

<a id="section-special-bdtr"></a>

## [`scipy.special.bdtr`](../reference/special.md#special-bdtr)

- [ ] <a id="special-bdtr-array-api-strict-cpu-standard"></a>[`scipy.special.bdtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · agrees · CPU · float64
- [ ] <a id="special-bdtr-dask-cpu-standard"></a>[`scipy.special.bdtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtr-jax-cpu-standard"></a>[`scipy.special.bdtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtr-numpy-cpu-standard"></a>[`scipy.special.bdtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-bdtr-pytorch-cpu-standard"></a>[`scipy.special.bdtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtr-cupy-gpu-standard"></a>[`scipy.special.bdtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-bdtr-jax-gpu-standard"></a>[`scipy.special.bdtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-bdtr-pytorch-gpu-standard"></a>[`scipy.special.bdtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L60) · Table ⛔ · raised TypeError

<a id="section-special-bdtrc"></a>

## [`scipy.special.bdtrc`](../reference/special.md#special-bdtrc)

- [ ] <a id="special-bdtrc-array-api-strict-cpu-standard"></a>[`scipy.special.bdtrc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · agrees · CPU · float64
- [ ] <a id="special-bdtrc-dask-cpu-standard"></a>[`scipy.special.bdtrc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtrc-jax-cpu-standard"></a>[`scipy.special.bdtrc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtrc-numpy-cpu-standard"></a>[`scipy.special.bdtrc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-bdtrc-pytorch-cpu-standard"></a>[`scipy.special.bdtrc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtrc-cupy-gpu-standard"></a>[`scipy.special.bdtrc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-bdtrc-jax-gpu-standard"></a>[`scipy.special.bdtrc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-bdtrc-pytorch-gpu-standard"></a>[`scipy.special.bdtrc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L68) · Table ⛔ · raised TypeError

<a id="section-special-bdtri"></a>

## [`scipy.special.bdtri`](../reference/special.md#special-bdtri)

- [ ] <a id="special-bdtri-array-api-strict-cpu-standard"></a>[`scipy.special.bdtri [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · agrees · CPU · float64
- [ ] <a id="special-bdtri-dask-cpu-standard"></a>[`scipy.special.bdtri [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtri-jax-cpu-standard"></a>[`scipy.special.bdtri [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtri-numpy-cpu-standard"></a>[`scipy.special.bdtri [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-bdtri-pytorch-cpu-standard"></a>[`scipy.special.bdtri [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-bdtri-cupy-gpu-standard"></a>[`scipy.special.bdtri [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-bdtri-jax-gpu-standard"></a>[`scipy.special.bdtri [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-bdtri-pytorch-gpu-standard"></a>[`scipy.special.bdtri [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L76) · Table ⛔ · raised TypeError

<a id="section-special-betainc"></a>

## [`scipy.special.betainc`](../reference/special.md#special-betainc)

- [ ] <a id="special-betainc-array-api-strict-cpu-standard"></a>[`scipy.special.betainc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · agrees · CPU · float64
- [ ] <a id="special-betainc-dask-cpu-standard"></a>[`scipy.special.betainc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betainc-jax-cpu-standard"></a>[`scipy.special.betainc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betainc-numpy-cpu-standard"></a>[`scipy.special.betainc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-betainc-pytorch-cpu-standard"></a>[`scipy.special.betainc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betainc-cupy-gpu-standard"></a>[`scipy.special.betainc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-betainc-jax-gpu-standard"></a>[`scipy.special.betainc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-betainc-pytorch-gpu-standard"></a>[`scipy.special.betainc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L102) · Table ⛔ · raised TypeError

<a id="section-special-betaincc"></a>

## [`scipy.special.betaincc`](../reference/special.md#special-betaincc)

- [ ] <a id="special-betaincc-array-api-strict-cpu-standard"></a>[`scipy.special.betaincc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · agrees · CPU · float64
- [ ] <a id="special-betaincc-dask-cpu-standard"></a>[`scipy.special.betaincc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaincc-jax-cpu-standard"></a>[`scipy.special.betaincc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaincc-numpy-cpu-standard"></a>[`scipy.special.betaincc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-betaincc-pytorch-cpu-standard"></a>[`scipy.special.betaincc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaincc-cupy-gpu-standard"></a>[`scipy.special.betaincc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-betaincc-jax-gpu-standard"></a>[`scipy.special.betaincc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-betaincc-pytorch-gpu-standard"></a>[`scipy.special.betaincc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L108) · Table ⛔ · raised TypeError

<a id="section-special-betaincinv"></a>

## [`scipy.special.betaincinv`](../reference/special.md#special-betaincinv)

- [ ] <a id="special-betaincinv-array-api-strict-cpu-standard"></a>[`scipy.special.betaincinv [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · agrees · CPU · float64
- [ ] <a id="special-betaincinv-dask-cpu-standard"></a>[`scipy.special.betaincinv [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaincinv-jax-cpu-standard"></a>[`scipy.special.betaincinv [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaincinv-numpy-cpu-standard"></a>[`scipy.special.betaincinv [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-betaincinv-pytorch-cpu-standard"></a>[`scipy.special.betaincinv [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaincinv-cupy-gpu-standard"></a>[`scipy.special.betaincinv [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-betaincinv-jax-gpu-standard"></a>[`scipy.special.betaincinv [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-betaincinv-pytorch-gpu-standard"></a>[`scipy.special.betaincinv [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L114) · Table ⛔ · raised TypeError

<a id="section-special-betaln"></a>

## [`scipy.special.betaln`](../reference/special.md#special-betaln)

- [ ] <a id="special-betaln-array-api-strict-cpu-standard"></a>[`scipy.special.betaln [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · agrees · CPU · float64
- [ ] <a id="special-betaln-dask-cpu-standard"></a>[`scipy.special.betaln [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaln-jax-cpu-standard"></a>[`scipy.special.betaln [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaln-numpy-cpu-standard"></a>[`scipy.special.betaln [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-betaln-pytorch-cpu-standard"></a>[`scipy.special.betaln [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-betaln-cupy-gpu-standard"></a>[`scipy.special.betaln [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-betaln-jax-gpu-standard"></a>[`scipy.special.betaln [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-betaln-pytorch-gpu-standard"></a>[`scipy.special.betaln [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L315) · Table ⛔ · raised TypeError

<a id="section-special-binom"></a>

## [`scipy.special.binom`](../reference/special.md#special-binom)

- [ ] <a id="special-binom-array-api-strict-cpu-standard"></a>[`scipy.special.binom [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · agrees · CPU · float64
- [ ] <a id="special-binom-dask-cpu-standard"></a>[`scipy.special.binom [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-binom-jax-cpu-standard"></a>[`scipy.special.binom [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-binom-numpy-cpu-standard"></a>[`scipy.special.binom [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-binom-pytorch-cpu-standard"></a>[`scipy.special.binom [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-binom-cupy-gpu-standard"></a>[`scipy.special.binom [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-binom-jax-gpu-standard"></a>[`scipy.special.binom [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-binom-pytorch-gpu-standard"></a>[`scipy.special.binom [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L319) · Table ⛔ · raised TypeError

<a id="section-special-boxcox"></a>

## [`scipy.special.boxcox`](../reference/special.md#special-boxcox)

- [ ] <a id="special-boxcox-array-api-strict-cpu-standard"></a>[`scipy.special.boxcox [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · agrees · CPU · float64
- [ ] <a id="special-boxcox-dask-cpu-standard"></a>[`scipy.special.boxcox [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-boxcox-jax-cpu-standard"></a>[`scipy.special.boxcox [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-boxcox-numpy-cpu-standard"></a>[`scipy.special.boxcox [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-boxcox-pytorch-cpu-standard"></a>[`scipy.special.boxcox [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-boxcox-cupy-gpu-standard"></a>[`scipy.special.boxcox [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-boxcox-jax-gpu-standard"></a>[`scipy.special.boxcox [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-boxcox-pytorch-gpu-standard"></a>[`scipy.special.boxcox [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L126) · Table ⛔ · raised TypeError

<a id="section-special-boxcox1p"></a>

## [`scipy.special.boxcox1p`](../reference/special.md#special-boxcox1p)

- [ ] <a id="special-boxcox1p-array-api-strict-cpu-standard"></a>[`scipy.special.boxcox1p [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · agrees · CPU · float64
- [ ] <a id="special-boxcox1p-dask-cpu-standard"></a>[`scipy.special.boxcox1p [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-boxcox1p-jax-cpu-standard"></a>[`scipy.special.boxcox1p [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-boxcox1p-numpy-cpu-standard"></a>[`scipy.special.boxcox1p [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-boxcox1p-pytorch-cpu-standard"></a>[`scipy.special.boxcox1p [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-boxcox1p-cupy-gpu-standard"></a>[`scipy.special.boxcox1p [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-boxcox1p-jax-gpu-standard"></a>[`scipy.special.boxcox1p [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-boxcox1p-pytorch-gpu-standard"></a>[`scipy.special.boxcox1p [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L131) · Table ⛔ · raised TypeError

<a id="section-special-cbrt"></a>

## [`scipy.special.cbrt`](../reference/special.md#special-cbrt)

- [ ] <a id="special-cbrt-array-api-strict-cpu-standard"></a>[`scipy.special.cbrt [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · agrees · CPU · float64
- [ ] <a id="special-cbrt-dask-cpu-standard"></a>[`scipy.special.cbrt [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cbrt-jax-cpu-standard"></a>[`scipy.special.cbrt [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cbrt-numpy-cpu-standard"></a>[`scipy.special.cbrt [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-cbrt-pytorch-cpu-standard"></a>[`scipy.special.cbrt [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cbrt-cupy-gpu-standard"></a>[`scipy.special.cbrt [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-cbrt-jax-gpu-standard"></a>[`scipy.special.cbrt [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-cbrt-pytorch-gpu-standard"></a>[`scipy.special.cbrt [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L323) · Table ⛔ · raised TypeError

<a id="section-special-chdtr"></a>

## [`scipy.special.chdtr`](../reference/special.md#special-chdtr)

- [ ] <a id="special-chdtr-array-api-strict-cpu-standard"></a>[`scipy.special.chdtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · agrees · CPU · float64
- [ ] <a id="special-chdtr-dask-cpu-standard"></a>[`scipy.special.chdtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtr-jax-cpu-standard"></a>[`scipy.special.chdtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtr-numpy-cpu-standard"></a>[`scipy.special.chdtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-chdtr-pytorch-cpu-standard"></a>[`scipy.special.chdtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtr-cupy-gpu-standard"></a>[`scipy.special.chdtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-chdtr-jax-gpu-standard"></a>[`scipy.special.chdtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-chdtr-pytorch-gpu-standard"></a>[`scipy.special.chdtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L148) · Table ✅ · agrees · GPU · float64

<a id="section-special-chdtrc"></a>

## [`scipy.special.chdtrc`](../reference/special.md#special-chdtrc)

- [ ] <a id="special-chdtrc-array-api-strict-cpu-standard"></a>[`scipy.special.chdtrc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · agrees · CPU · float64
- [ ] <a id="special-chdtrc-dask-cpu-standard"></a>[`scipy.special.chdtrc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtrc-jax-cpu-standard"></a>[`scipy.special.chdtrc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtrc-numpy-cpu-standard"></a>[`scipy.special.chdtrc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-chdtrc-pytorch-cpu-standard"></a>[`scipy.special.chdtrc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtrc-cupy-gpu-standard"></a>[`scipy.special.chdtrc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-chdtrc-jax-gpu-standard"></a>[`scipy.special.chdtrc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-chdtrc-pytorch-gpu-standard"></a>[`scipy.special.chdtrc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L153) · Table ✅ · agrees · GPU · float64

<a id="section-special-chdtri"></a>

## [`scipy.special.chdtri`](../reference/special.md#special-chdtri)

- [ ] <a id="special-chdtri-array-api-strict-cpu-standard"></a>[`scipy.special.chdtri [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · agrees · CPU · float64
- [ ] <a id="special-chdtri-dask-cpu-standard"></a>[`scipy.special.chdtri [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtri-jax-cpu-standard"></a>[`scipy.special.chdtri [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtri-numpy-cpu-standard"></a>[`scipy.special.chdtri [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-chdtri-pytorch-cpu-standard"></a>[`scipy.special.chdtri [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-chdtri-cupy-gpu-standard"></a>[`scipy.special.chdtri [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-chdtri-jax-gpu-standard"></a>[`scipy.special.chdtri [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-chdtri-pytorch-gpu-standard"></a>[`scipy.special.chdtri [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L158) · Table ⛔ · raised TypeError

<a id="section-special-cosdg"></a>

## [`scipy.special.cosdg`](../reference/special.md#special-cosdg)

- [ ] <a id="special-cosdg-array-api-strict-cpu-standard"></a>[`scipy.special.cosdg [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · agrees · CPU · float64
- [ ] <a id="special-cosdg-dask-cpu-standard"></a>[`scipy.special.cosdg [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cosdg-jax-cpu-standard"></a>[`scipy.special.cosdg [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cosdg-numpy-cpu-standard"></a>[`scipy.special.cosdg [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-cosdg-pytorch-cpu-standard"></a>[`scipy.special.cosdg [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cosdg-cupy-gpu-standard"></a>[`scipy.special.cosdg [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-cosdg-jax-gpu-standard"></a>[`scipy.special.cosdg [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-cosdg-pytorch-gpu-standard"></a>[`scipy.special.cosdg [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L327) · Table ⛔ · raised TypeError

<a id="section-special-cosm1"></a>

## [`scipy.special.cosm1`](../reference/special.md#special-cosm1)

- [ ] <a id="special-cosm1-array-api-strict-cpu-standard"></a>[`scipy.special.cosm1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · agrees · CPU · float64
- [ ] <a id="special-cosm1-dask-cpu-standard"></a>[`scipy.special.cosm1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cosm1-jax-cpu-standard"></a>[`scipy.special.cosm1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cosm1-numpy-cpu-standard"></a>[`scipy.special.cosm1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-cosm1-pytorch-cpu-standard"></a>[`scipy.special.cosm1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cosm1-cupy-gpu-standard"></a>[`scipy.special.cosm1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-cosm1-jax-gpu-standard"></a>[`scipy.special.cosm1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-cosm1-pytorch-gpu-standard"></a>[`scipy.special.cosm1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L331) · Table ⛔ · raised TypeError

<a id="section-special-cotdg"></a>

## [`scipy.special.cotdg`](../reference/special.md#special-cotdg)

- [ ] <a id="special-cotdg-array-api-strict-cpu-standard"></a>[`scipy.special.cotdg [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · agrees · CPU · float64
- [ ] <a id="special-cotdg-dask-cpu-standard"></a>[`scipy.special.cotdg [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cotdg-jax-cpu-standard"></a>[`scipy.special.cotdg [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cotdg-numpy-cpu-standard"></a>[`scipy.special.cotdg [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-cotdg-pytorch-cpu-standard"></a>[`scipy.special.cotdg [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-cotdg-cupy-gpu-standard"></a>[`scipy.special.cotdg [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-cotdg-jax-gpu-standard"></a>[`scipy.special.cotdg [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-cotdg-pytorch-gpu-standard"></a>[`scipy.special.cotdg [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L335) · Table ⛔ · raised TypeError

<a id="section-special-ellipk"></a>

## [`scipy.special.ellipk`](../reference/special.md#special-ellipk)

- [ ] <a id="special-ellipk-array-api-strict-cpu-standard"></a>[`scipy.special.ellipk [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · agrees · CPU · float64
- [ ] <a id="special-ellipk-dask-cpu-standard"></a>[`scipy.special.ellipk [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ellipk-jax-cpu-standard"></a>[`scipy.special.ellipk [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ellipk-numpy-cpu-standard"></a>[`scipy.special.ellipk [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-ellipk-pytorch-cpu-standard"></a>[`scipy.special.ellipk [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ellipk-cupy-gpu-standard"></a>[`scipy.special.ellipk [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-ellipk-jax-gpu-standard"></a>[`scipy.special.ellipk [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-ellipk-pytorch-gpu-standard"></a>[`scipy.special.ellipk [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L353) · Table ⛔ · raised TypeError

<a id="section-special-ellipkm1"></a>

## [`scipy.special.ellipkm1`](../reference/special.md#special-ellipkm1)

- [ ] <a id="special-ellipkm1-array-api-strict-cpu-standard"></a>[`scipy.special.ellipkm1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · agrees · CPU · float64
- [ ] <a id="special-ellipkm1-dask-cpu-standard"></a>[`scipy.special.ellipkm1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ellipkm1-jax-cpu-standard"></a>[`scipy.special.ellipkm1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ellipkm1-numpy-cpu-standard"></a>[`scipy.special.ellipkm1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-ellipkm1-pytorch-cpu-standard"></a>[`scipy.special.ellipkm1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ellipkm1-cupy-gpu-standard"></a>[`scipy.special.ellipkm1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-ellipkm1-jax-gpu-standard"></a>[`scipy.special.ellipkm1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-ellipkm1-pytorch-gpu-standard"></a>[`scipy.special.ellipkm1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L363) · Table ⛔ · raised TypeError

<a id="section-special-entr"></a>

## [`scipy.special.entr`](../reference/special.md#special-entr)

- [ ] <a id="special-entr-array-api-strict-cpu-standard"></a>[`scipy.special.entr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · agrees · CPU · float64
- [ ] <a id="special-entr-dask-cpu-standard"></a>[`scipy.special.entr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-entr-jax-cpu-standard"></a>[`scipy.special.entr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-entr-numpy-cpu-standard"></a>[`scipy.special.entr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-entr-pytorch-cpu-standard"></a>[`scipy.special.entr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-entr-cupy-gpu-standard"></a>[`scipy.special.entr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-entr-jax-gpu-standard"></a>[`scipy.special.entr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-entr-pytorch-gpu-standard"></a>[`scipy.special.entr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L224) · Table ✅ · agrees · GPU · float64

<a id="section-special-erf"></a>

## [`scipy.special.erf`](../reference/special.md#special-erf)

- [ ] <a id="special-erf-array-api-strict-cpu-standard"></a>[`scipy.special.erf [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · agrees · CPU · float64
- [ ] <a id="special-erf-dask-cpu-standard"></a>[`scipy.special.erf [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erf-jax-cpu-standard"></a>[`scipy.special.erf [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erf-numpy-cpu-standard"></a>[`scipy.special.erf [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-erf-pytorch-cpu-standard"></a>[`scipy.special.erf [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erf-cupy-gpu-standard"></a>[`scipy.special.erf [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-erf-jax-gpu-standard"></a>[`scipy.special.erf [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-erf-pytorch-gpu-standard"></a>[`scipy.special.erf [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L404) · Table ✅ · agrees · GPU · float64

<a id="section-special-erfc"></a>

## [`scipy.special.erfc`](../reference/special.md#special-erfc)

- [ ] <a id="special-erfc-array-api-strict-cpu-standard"></a>[`scipy.special.erfc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · agrees · CPU · float64
- [ ] <a id="special-erfc-dask-cpu-standard"></a>[`scipy.special.erfc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfc-jax-cpu-standard"></a>[`scipy.special.erfc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfc-numpy-cpu-standard"></a>[`scipy.special.erfc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-erfc-pytorch-cpu-standard"></a>[`scipy.special.erfc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfc-cupy-gpu-standard"></a>[`scipy.special.erfc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-erfc-jax-gpu-standard"></a>[`scipy.special.erfc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-erfc-pytorch-gpu-standard"></a>[`scipy.special.erfc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L410) · Table ✅ · agrees · GPU · float64

<a id="section-special-erfcx"></a>

## [`scipy.special.erfcx`](../reference/special.md#special-erfcx)

- [ ] <a id="special-erfcx-array-api-strict-cpu-standard"></a>[`scipy.special.erfcx [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · agrees · CPU · float64
- [ ] <a id="special-erfcx-dask-cpu-standard"></a>[`scipy.special.erfcx [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfcx-jax-cpu-standard"></a>[`scipy.special.erfcx [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfcx-numpy-cpu-standard"></a>[`scipy.special.erfcx [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-erfcx-pytorch-cpu-standard"></a>[`scipy.special.erfcx [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfcx-cupy-gpu-standard"></a>[`scipy.special.erfcx [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-erfcx-jax-gpu-standard"></a>[`scipy.special.erfcx [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-erfcx-pytorch-gpu-standard"></a>[`scipy.special.erfcx [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L416) · Table ✅ · agrees · GPU · float64

<a id="section-special-erfinv"></a>

## [`scipy.special.erfinv`](../reference/special.md#special-erfinv)

- [ ] <a id="special-erfinv-array-api-strict-cpu-standard"></a>[`scipy.special.erfinv [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · agrees · CPU · float64
- [ ] <a id="special-erfinv-dask-cpu-standard"></a>[`scipy.special.erfinv [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfinv-jax-cpu-standard"></a>[`scipy.special.erfinv [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfinv-numpy-cpu-standard"></a>[`scipy.special.erfinv [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-erfinv-pytorch-cpu-standard"></a>[`scipy.special.erfinv [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-erfinv-cupy-gpu-standard"></a>[`scipy.special.erfinv [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-erfinv-jax-gpu-standard"></a>[`scipy.special.erfinv [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-erfinv-pytorch-gpu-standard"></a>[`scipy.special.erfinv [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L229) · Table ✅ · agrees · GPU · float64

<a id="section-special-exp1"></a>

## [`scipy.special.exp1`](../reference/special.md#special-exp1)

- [ ] <a id="special-exp1-array-api-strict-cpu-standard"></a>[`scipy.special.exp1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · agrees · CPU · float64
- [ ] <a id="special-exp1-dask-cpu-standard"></a>[`scipy.special.exp1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp1-jax-cpu-standard"></a>[`scipy.special.exp1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp1-numpy-cpu-standard"></a>[`scipy.special.exp1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-exp1-pytorch-cpu-standard"></a>[`scipy.special.exp1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp1-cupy-gpu-standard"></a>[`scipy.special.exp1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-exp1-jax-gpu-standard"></a>[`scipy.special.exp1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-exp1-pytorch-gpu-standard"></a>[`scipy.special.exp1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L369) · Table ⛔ · raised TypeError

<a id="section-special-exp10"></a>

## [`scipy.special.exp10`](../reference/special.md#special-exp10)

- [ ] <a id="special-exp10-array-api-strict-cpu-standard"></a>[`scipy.special.exp10 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · agrees · CPU · float64
- [ ] <a id="special-exp10-dask-cpu-standard"></a>[`scipy.special.exp10 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp10-jax-cpu-standard"></a>[`scipy.special.exp10 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp10-numpy-cpu-standard"></a>[`scipy.special.exp10 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-exp10-pytorch-cpu-standard"></a>[`scipy.special.exp10 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp10-cupy-gpu-standard"></a>[`scipy.special.exp10 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-exp10-jax-gpu-standard"></a>[`scipy.special.exp10 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-exp10-pytorch-gpu-standard"></a>[`scipy.special.exp10 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L399) · Table ⛔ · raised TypeError

<a id="section-special-exp2"></a>

## [`scipy.special.exp2`](../reference/special.md#special-exp2)

- [ ] <a id="special-exp2-array-api-strict-cpu-standard"></a>[`scipy.special.exp2 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · agrees · CPU · float64
- [ ] <a id="special-exp2-dask-cpu-standard"></a>[`scipy.special.exp2 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp2-jax-cpu-standard"></a>[`scipy.special.exp2 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp2-numpy-cpu-standard"></a>[`scipy.special.exp2 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-exp2-pytorch-cpu-standard"></a>[`scipy.special.exp2 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exp2-cupy-gpu-standard"></a>[`scipy.special.exp2 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-exp2-jax-gpu-standard"></a>[`scipy.special.exp2 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-exp2-pytorch-gpu-standard"></a>[`scipy.special.exp2 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L395) · Table ⛔ · agrees · GPU · float64

<a id="section-special-expi"></a>

## [`scipy.special.expi`](../reference/special.md#special-expi)

- [ ] <a id="special-expi-array-api-strict-cpu-standard"></a>[`scipy.special.expi [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · agrees · CPU · float64
- [ ] <a id="special-expi-dask-cpu-standard"></a>[`scipy.special.expi [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expi-jax-cpu-standard"></a>[`scipy.special.expi [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expi-numpy-cpu-standard"></a>[`scipy.special.expi [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-expi-pytorch-cpu-standard"></a>[`scipy.special.expi [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expi-cupy-gpu-standard"></a>[`scipy.special.expi [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-expi-jax-gpu-standard"></a>[`scipy.special.expi [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-expi-pytorch-gpu-standard"></a>[`scipy.special.expi [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L375) · Table ⛔ · raised TypeError

<a id="section-special-expit"></a>

## [`scipy.special.expit`](../reference/special.md#special-expit)

- [ ] <a id="special-expit-array-api-strict-cpu-standard"></a>[`scipy.special.expit [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · agrees · CPU · float64
- [ ] <a id="special-expit-dask-cpu-standard"></a>[`scipy.special.expit [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expit-jax-cpu-standard"></a>[`scipy.special.expit [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expit-numpy-cpu-standard"></a>[`scipy.special.expit [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-expit-pytorch-cpu-standard"></a>[`scipy.special.expit [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expit-cupy-gpu-standard"></a>[`scipy.special.expit [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-expit-jax-gpu-standard"></a>[`scipy.special.expit [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-expit-pytorch-gpu-standard"></a>[`scipy.special.expit [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L381) · Table ✅ · agrees · GPU · float64

<a id="section-special-expn"></a>

## [`scipy.special.expn`](../reference/special.md#special-expn)

- [ ] <a id="special-expn-array-api-strict-cpu-standard"></a>[`scipy.special.expn [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · agrees · CPU · float64
- [ ] <a id="special-expn-dask-cpu-standard"></a>[`scipy.special.expn [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expn-jax-cpu-standard"></a>[`scipy.special.expn [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expn-numpy-cpu-standard"></a>[`scipy.special.expn [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-expn-pytorch-cpu-standard"></a>[`scipy.special.expn [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-expn-cupy-gpu-standard"></a>[`scipy.special.expn [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-expn-jax-gpu-standard"></a>[`scipy.special.expn [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-expn-pytorch-gpu-standard"></a>[`scipy.special.expn [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L341) · Table ⛔ · raised TypeError

<a id="section-special-exprel"></a>

## [`scipy.special.exprel`](../reference/special.md#special-exprel)

- [ ] <a id="special-exprel-array-api-strict-cpu-standard"></a>[`scipy.special.exprel [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · agrees · CPU · float64
- [ ] <a id="special-exprel-dask-cpu-standard"></a>[`scipy.special.exprel [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exprel-jax-cpu-standard"></a>[`scipy.special.exprel [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exprel-numpy-cpu-standard"></a>[`scipy.special.exprel [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-exprel-pytorch-cpu-standard"></a>[`scipy.special.exprel [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-exprel-cupy-gpu-standard"></a>[`scipy.special.exprel [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-exprel-jax-gpu-standard"></a>[`scipy.special.exprel [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-exprel-pytorch-gpu-standard"></a>[`scipy.special.exprel [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L385) · Table ⛔ · raised TypeError

<a id="section-special-fdtr"></a>

## [`scipy.special.fdtr`](../reference/special.md#special-fdtr)

- [ ] <a id="special-fdtr-array-api-strict-cpu-standard"></a>[`scipy.special.fdtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · agrees · CPU · float64
- [ ] <a id="special-fdtr-dask-cpu-standard"></a>[`scipy.special.fdtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtr-jax-cpu-standard"></a>[`scipy.special.fdtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtr-numpy-cpu-standard"></a>[`scipy.special.fdtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-fdtr-pytorch-cpu-standard"></a>[`scipy.special.fdtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtr-cupy-gpu-standard"></a>[`scipy.special.fdtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-fdtr-jax-gpu-standard"></a>[`scipy.special.fdtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-fdtr-pytorch-gpu-standard"></a>[`scipy.special.fdtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L349) · Table ⛔ · raised TypeError

<a id="section-special-fdtrc"></a>

## [`scipy.special.fdtrc`](../reference/special.md#special-fdtrc)

- [ ] <a id="special-fdtrc-array-api-strict-cpu-standard"></a>[`scipy.special.fdtrc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · agrees · CPU · float64
- [ ] <a id="special-fdtrc-dask-cpu-standard"></a>[`scipy.special.fdtrc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtrc-jax-cpu-standard"></a>[`scipy.special.fdtrc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtrc-numpy-cpu-standard"></a>[`scipy.special.fdtrc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-fdtrc-pytorch-cpu-standard"></a>[`scipy.special.fdtrc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtrc-cupy-gpu-standard"></a>[`scipy.special.fdtrc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-fdtrc-jax-gpu-standard"></a>[`scipy.special.fdtrc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-fdtrc-pytorch-gpu-standard"></a>[`scipy.special.fdtrc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L355) · Table ⛔ · raised TypeError

<a id="section-special-fdtri"></a>

## [`scipy.special.fdtri`](../reference/special.md#special-fdtri)

- [ ] <a id="special-fdtri-array-api-strict-cpu-standard"></a>[`scipy.special.fdtri [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · agrees · CPU · float64
- [ ] <a id="special-fdtri-dask-cpu-standard"></a>[`scipy.special.fdtri [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtri-jax-cpu-standard"></a>[`scipy.special.fdtri [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtri-numpy-cpu-standard"></a>[`scipy.special.fdtri [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-fdtri-pytorch-cpu-standard"></a>[`scipy.special.fdtri [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-fdtri-cupy-gpu-standard"></a>[`scipy.special.fdtri [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-fdtri-jax-gpu-standard"></a>[`scipy.special.fdtri [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-fdtri-pytorch-gpu-standard"></a>[`scipy.special.fdtri [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L361) · Table ⛔ · raised TypeError

<a id="section-special-gamma"></a>

## [`scipy.special.gamma`](../reference/special.md#special-gamma)

- [ ] <a id="special-gamma-array-api-strict-cpu-standard"></a>[`scipy.special.gamma [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · agrees · CPU · float64
- [ ] <a id="special-gamma-dask-cpu-standard"></a>[`scipy.special.gamma [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gamma-jax-cpu-standard"></a>[`scipy.special.gamma [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gamma-numpy-cpu-standard"></a>[`scipy.special.gamma [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gamma-pytorch-cpu-standard"></a>[`scipy.special.gamma [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gamma-cupy-gpu-standard"></a>[`scipy.special.gamma [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gamma-jax-gpu-standard"></a>[`scipy.special.gamma [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gamma-pytorch-gpu-standard"></a>[`scipy.special.gamma [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L461) · Table ⛔ · raised TypeError

<a id="section-special-gammainc"></a>

## [`scipy.special.gammainc`](../reference/special.md#special-gammainc)

- [ ] <a id="special-gammainc-array-api-strict-cpu-standard"></a>[`scipy.special.gammainc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · agrees · CPU · float64
- [ ] <a id="special-gammainc-dask-cpu-standard"></a>[`scipy.special.gammainc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammainc-jax-cpu-standard"></a>[`scipy.special.gammainc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammainc-numpy-cpu-standard"></a>[`scipy.special.gammainc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gammainc-pytorch-cpu-standard"></a>[`scipy.special.gammainc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammainc-cupy-gpu-standard"></a>[`scipy.special.gammainc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammainc-jax-gpu-standard"></a>[`scipy.special.gammainc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammainc-pytorch-gpu-standard"></a>[`scipy.special.gammainc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L466) · Table ✅ · agrees · GPU · float64

<a id="section-special-gammaincc"></a>

## [`scipy.special.gammaincc`](../reference/special.md#special-gammaincc)

- [ ] <a id="special-gammaincc-array-api-strict-cpu-standard"></a>[`scipy.special.gammaincc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · agrees · CPU · float64
- [ ] <a id="special-gammaincc-dask-cpu-standard"></a>[`scipy.special.gammaincc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaincc-jax-cpu-standard"></a>[`scipy.special.gammaincc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaincc-numpy-cpu-standard"></a>[`scipy.special.gammaincc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gammaincc-pytorch-cpu-standard"></a>[`scipy.special.gammaincc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaincc-cupy-gpu-standard"></a>[`scipy.special.gammaincc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammaincc-jax-gpu-standard"></a>[`scipy.special.gammaincc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammaincc-pytorch-gpu-standard"></a>[`scipy.special.gammaincc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L476) · Table ✅ · agrees · GPU · float64

<a id="section-special-gammainccinv"></a>

## [`scipy.special.gammainccinv`](../reference/special.md#special-gammainccinv)

- [ ] <a id="special-gammainccinv-array-api-strict-cpu-standard"></a>[`scipy.special.gammainccinv [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · agrees · CPU · float64
- [ ] <a id="special-gammainccinv-dask-cpu-standard"></a>[`scipy.special.gammainccinv [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammainccinv-jax-cpu-standard"></a>[`scipy.special.gammainccinv [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammainccinv-numpy-cpu-standard"></a>[`scipy.special.gammainccinv [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gammainccinv-pytorch-cpu-standard"></a>[`scipy.special.gammainccinv [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammainccinv-cupy-gpu-standard"></a>[`scipy.special.gammainccinv [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammainccinv-jax-gpu-standard"></a>[`scipy.special.gammainccinv [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-gammainccinv-pytorch-gpu-standard"></a>[`scipy.special.gammainccinv [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L481) · Table ⛔ · raised TypeError

<a id="section-special-gammaincinv"></a>

## [`scipy.special.gammaincinv`](../reference/special.md#special-gammaincinv)

- [ ] <a id="special-gammaincinv-array-api-strict-cpu-standard"></a>[`scipy.special.gammaincinv [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · agrees · CPU · float64
- [ ] <a id="special-gammaincinv-dask-cpu-standard"></a>[`scipy.special.gammaincinv [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaincinv-jax-cpu-standard"></a>[`scipy.special.gammaincinv [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaincinv-numpy-cpu-standard"></a>[`scipy.special.gammaincinv [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gammaincinv-pytorch-cpu-standard"></a>[`scipy.special.gammaincinv [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaincinv-cupy-gpu-standard"></a>[`scipy.special.gammaincinv [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammaincinv-jax-gpu-standard"></a>[`scipy.special.gammaincinv [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-gammaincinv-pytorch-gpu-standard"></a>[`scipy.special.gammaincinv [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L471) · Table ⛔ · raised TypeError

<a id="section-special-gammaln"></a>

## [`scipy.special.gammaln`](../reference/special.md#special-gammaln)

- [ ] <a id="special-gammaln-array-api-strict-cpu-standard"></a>[`scipy.special.gammaln [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · agrees · CPU · float64
- [ ] <a id="special-gammaln-dask-cpu-standard"></a>[`scipy.special.gammaln [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaln-jax-cpu-standard"></a>[`scipy.special.gammaln [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaln-numpy-cpu-standard"></a>[`scipy.special.gammaln [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gammaln-pytorch-cpu-standard"></a>[`scipy.special.gammaln [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammaln-cupy-gpu-standard"></a>[`scipy.special.gammaln [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammaln-jax-gpu-standard"></a>[`scipy.special.gammaln [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammaln-pytorch-gpu-standard"></a>[`scipy.special.gammaln [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L486) · Table ✅ · agrees · GPU · float64

<a id="section-special-gammasgn"></a>

## [`scipy.special.gammasgn`](../reference/special.md#special-gammasgn)

- [ ] <a id="special-gammasgn-array-api-strict-cpu-standard"></a>[`scipy.special.gammasgn [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · agrees · CPU · float64
- [ ] <a id="special-gammasgn-dask-cpu-standard"></a>[`scipy.special.gammasgn [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammasgn-jax-cpu-standard"></a>[`scipy.special.gammasgn [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammasgn-numpy-cpu-standard"></a>[`scipy.special.gammasgn [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gammasgn-pytorch-cpu-standard"></a>[`scipy.special.gammasgn [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gammasgn-cupy-gpu-standard"></a>[`scipy.special.gammasgn [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammasgn-jax-gpu-standard"></a>[`scipy.special.gammasgn [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gammasgn-pytorch-gpu-standard"></a>[`scipy.special.gammasgn [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L491) · Table ⛔ · raised TypeError

<a id="section-special-gdtr"></a>

## [`scipy.special.gdtr`](../reference/special.md#special-gdtr)

- [ ] <a id="special-gdtr-array-api-strict-cpu-standard"></a>[`scipy.special.gdtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · agrees · CPU · float64
- [ ] <a id="special-gdtr-dask-cpu-standard"></a>[`scipy.special.gdtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gdtr-jax-cpu-standard"></a>[`scipy.special.gdtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gdtr-numpy-cpu-standard"></a>[`scipy.special.gdtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gdtr-pytorch-cpu-standard"></a>[`scipy.special.gdtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gdtr-cupy-gpu-standard"></a>[`scipy.special.gdtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gdtr-jax-gpu-standard"></a>[`scipy.special.gdtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-gdtr-pytorch-gpu-standard"></a>[`scipy.special.gdtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L371) · Table ⛔ · raised TypeError

<a id="section-special-gdtrc"></a>

## [`scipy.special.gdtrc`](../reference/special.md#special-gdtrc)

- [ ] <a id="special-gdtrc-array-api-strict-cpu-standard"></a>[`scipy.special.gdtrc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · agrees · CPU · float64
- [ ] <a id="special-gdtrc-dask-cpu-standard"></a>[`scipy.special.gdtrc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gdtrc-jax-cpu-standard"></a>[`scipy.special.gdtrc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gdtrc-numpy-cpu-standard"></a>[`scipy.special.gdtrc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-gdtrc-pytorch-cpu-standard"></a>[`scipy.special.gdtrc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-gdtrc-cupy-gpu-standard"></a>[`scipy.special.gdtrc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-gdtrc-jax-gpu-standard"></a>[`scipy.special.gdtrc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-gdtrc-pytorch-gpu-standard"></a>[`scipy.special.gdtrc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L376) · Table ⛔ · raised TypeError

<a id="section-special-huber"></a>

## [`scipy.special.huber`](../reference/special.md#special-huber)

- [ ] <a id="special-huber-array-api-strict-cpu-standard"></a>[`scipy.special.huber [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · agrees · CPU · float64
- [ ] <a id="special-huber-dask-cpu-standard"></a>[`scipy.special.huber [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-huber-jax-cpu-standard"></a>[`scipy.special.huber [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-huber-numpy-cpu-standard"></a>[`scipy.special.huber [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-huber-pytorch-cpu-standard"></a>[`scipy.special.huber [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-huber-cupy-gpu-standard"></a>[`scipy.special.huber [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-huber-jax-gpu-standard"></a>[`scipy.special.huber [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-huber-pytorch-gpu-standard"></a>[`scipy.special.huber [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L396) · Table ⛔ · raised TypeError

<a id="section-special-hyp1f1"></a>

## [`scipy.special.hyp1f1`](../reference/special.md#special-hyp1f1)

- [ ] <a id="special-hyp1f1-array-api-strict-cpu-standard"></a>[`scipy.special.hyp1f1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · agrees · CPU · float64
- [ ] <a id="special-hyp1f1-dask-cpu-standard"></a>[`scipy.special.hyp1f1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-hyp1f1-jax-cpu-standard"></a>[`scipy.special.hyp1f1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-hyp1f1-numpy-cpu-standard"></a>[`scipy.special.hyp1f1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-hyp1f1-pytorch-cpu-standard"></a>[`scipy.special.hyp1f1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-hyp1f1-cupy-gpu-standard"></a>[`scipy.special.hyp1f1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Table ⛔ · raised TypeError
- [ ] <a id="special-hyp1f1-jax-gpu-standard"></a>[`scipy.special.hyp1f1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-hyp1f1-pytorch-gpu-standard"></a>[`scipy.special.hyp1f1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L407) · Table ⛔ · raised TypeError

<a id="section-special-i0"></a>

## [`scipy.special.i0`](../reference/special.md#special-i0)

- [ ] <a id="special-i0-array-api-strict-cpu-standard"></a>[`scipy.special.i0 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · agrees · CPU · float64
- [ ] <a id="special-i0-dask-cpu-standard"></a>[`scipy.special.i0 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i0-jax-cpu-standard"></a>[`scipy.special.i0 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i0-numpy-cpu-standard"></a>[`scipy.special.i0 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-i0-pytorch-cpu-standard"></a>[`scipy.special.i0 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i0-cupy-gpu-standard"></a>[`scipy.special.i0 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i0-jax-gpu-standard"></a>[`scipy.special.i0 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i0-pytorch-gpu-standard"></a>[`scipy.special.i0 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L562) · Table ✅ · agrees · GPU · float64

<a id="section-special-i0e"></a>

## [`scipy.special.i0e`](../reference/special.md#special-i0e)

- [ ] <a id="special-i0e-array-api-strict-cpu-standard"></a>[`scipy.special.i0e [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · agrees · CPU · float64
- [ ] <a id="special-i0e-dask-cpu-standard"></a>[`scipy.special.i0e [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i0e-jax-cpu-standard"></a>[`scipy.special.i0e [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i0e-numpy-cpu-standard"></a>[`scipy.special.i0e [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-i0e-pytorch-cpu-standard"></a>[`scipy.special.i0e [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i0e-cupy-gpu-standard"></a>[`scipy.special.i0e [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i0e-jax-gpu-standard"></a>[`scipy.special.i0e [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i0e-pytorch-gpu-standard"></a>[`scipy.special.i0e [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L567) · Table ✅ · agrees · GPU · float64

<a id="section-special-i1"></a>

## [`scipy.special.i1`](../reference/special.md#special-i1)

- [ ] <a id="special-i1-array-api-strict-cpu-standard"></a>[`scipy.special.i1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · agrees · CPU · float64
- [ ] <a id="special-i1-dask-cpu-standard"></a>[`scipy.special.i1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i1-jax-cpu-standard"></a>[`scipy.special.i1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i1-numpy-cpu-standard"></a>[`scipy.special.i1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-i1-pytorch-cpu-standard"></a>[`scipy.special.i1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i1-cupy-gpu-standard"></a>[`scipy.special.i1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i1-jax-gpu-standard"></a>[`scipy.special.i1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i1-pytorch-gpu-standard"></a>[`scipy.special.i1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L572) · Table ✅ · agrees · GPU · float64

<a id="section-special-i1e"></a>

## [`scipy.special.i1e`](../reference/special.md#special-i1e)

- [ ] <a id="special-i1e-array-api-strict-cpu-standard"></a>[`scipy.special.i1e [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · agrees · CPU · float64
- [ ] <a id="special-i1e-dask-cpu-standard"></a>[`scipy.special.i1e [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i1e-jax-cpu-standard"></a>[`scipy.special.i1e [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i1e-numpy-cpu-standard"></a>[`scipy.special.i1e [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-i1e-pytorch-cpu-standard"></a>[`scipy.special.i1e [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-i1e-cupy-gpu-standard"></a>[`scipy.special.i1e [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i1e-jax-gpu-standard"></a>[`scipy.special.i1e [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-i1e-pytorch-gpu-standard"></a>[`scipy.special.i1e [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L577) · Table ✅ · agrees · GPU · float64

<a id="section-special-inv-boxcox"></a>

## [`scipy.special.inv_boxcox`](../reference/special.md#special-inv-boxcox)

- [ ] <a id="special-inv-boxcox-array-api-strict-cpu-standard"></a>[`scipy.special.inv_boxcox [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox-dask-cpu-standard"></a>[`scipy.special.inv_boxcox [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox-jax-cpu-standard"></a>[`scipy.special.inv_boxcox [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox-numpy-cpu-standard"></a>[`scipy.special.inv_boxcox [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-inv-boxcox-pytorch-cpu-standard"></a>[`scipy.special.inv_boxcox [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox-cupy-gpu-standard"></a>[`scipy.special.inv_boxcox [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-inv-boxcox-jax-gpu-standard"></a>[`scipy.special.inv_boxcox [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-inv-boxcox-pytorch-gpu-standard"></a>[`scipy.special.inv_boxcox [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L420) · Table ⛔ · raised TypeError

<a id="section-special-inv-boxcox1p"></a>

## [`scipy.special.inv_boxcox1p`](../reference/special.md#special-inv-boxcox1p)

- [ ] <a id="special-inv-boxcox1p-array-api-strict-cpu-standard"></a>[`scipy.special.inv_boxcox1p [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox1p-dask-cpu-standard"></a>[`scipy.special.inv_boxcox1p [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox1p-jax-cpu-standard"></a>[`scipy.special.inv_boxcox1p [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox1p-numpy-cpu-standard"></a>[`scipy.special.inv_boxcox1p [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-inv-boxcox1p-pytorch-cpu-standard"></a>[`scipy.special.inv_boxcox1p [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-inv-boxcox1p-cupy-gpu-standard"></a>[`scipy.special.inv_boxcox1p [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-inv-boxcox1p-jax-gpu-standard"></a>[`scipy.special.inv_boxcox1p [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-inv-boxcox1p-pytorch-gpu-standard"></a>[`scipy.special.inv_boxcox1p [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L425) · Table ⛔ · raised TypeError

<a id="section-special-j0"></a>

## [`scipy.special.j0`](../reference/special.md#special-j0)

- [ ] <a id="special-j0-array-api-strict-cpu-standard"></a>[`scipy.special.j0 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · agrees · CPU · float64
- [ ] <a id="special-j0-dask-cpu-standard"></a>[`scipy.special.j0 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-j0-jax-cpu-standard"></a>[`scipy.special.j0 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-j0-numpy-cpu-standard"></a>[`scipy.special.j0 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-j0-pytorch-cpu-standard"></a>[`scipy.special.j0 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-j0-cupy-gpu-standard"></a>[`scipy.special.j0 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-j0-jax-gpu-standard"></a>[`scipy.special.j0 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-j0-pytorch-gpu-standard"></a>[`scipy.special.j0 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L604) · Table ✅ · agrees · GPU · float64

<a id="section-special-j1"></a>

## [`scipy.special.j1`](../reference/special.md#special-j1)

- [ ] <a id="special-j1-array-api-strict-cpu-standard"></a>[`scipy.special.j1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · agrees · CPU · float64
- [ ] <a id="special-j1-dask-cpu-standard"></a>[`scipy.special.j1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-j1-jax-cpu-standard"></a>[`scipy.special.j1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-j1-numpy-cpu-standard"></a>[`scipy.special.j1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-j1-pytorch-cpu-standard"></a>[`scipy.special.j1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-j1-cupy-gpu-standard"></a>[`scipy.special.j1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-j1-jax-gpu-standard"></a>[`scipy.special.j1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-j1-pytorch-gpu-standard"></a>[`scipy.special.j1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L609) · Table ✅ · agrees · GPU · float64

<a id="section-special-k0"></a>

## [`scipy.special.k0`](../reference/special.md#special-k0)

- [ ] <a id="special-k0-array-api-strict-cpu-standard"></a>[`scipy.special.k0 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · agrees · CPU · float64
- [ ] <a id="special-k0-dask-cpu-standard"></a>[`scipy.special.k0 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k0-jax-cpu-standard"></a>[`scipy.special.k0 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k0-numpy-cpu-standard"></a>[`scipy.special.k0 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-k0-pytorch-cpu-standard"></a>[`scipy.special.k0 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k0-cupy-gpu-standard"></a>[`scipy.special.k0 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-k0-jax-gpu-standard"></a>[`scipy.special.k0 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-k0-pytorch-gpu-standard"></a>[`scipy.special.k0 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L647) · Table ✅ · agrees · GPU · float64

<a id="section-special-k0e"></a>

## [`scipy.special.k0e`](../reference/special.md#special-k0e)

- [ ] <a id="special-k0e-array-api-strict-cpu-standard"></a>[`scipy.special.k0e [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · agrees · CPU · float64
- [ ] <a id="special-k0e-dask-cpu-standard"></a>[`scipy.special.k0e [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k0e-jax-cpu-standard"></a>[`scipy.special.k0e [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k0e-numpy-cpu-standard"></a>[`scipy.special.k0e [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-k0e-pytorch-cpu-standard"></a>[`scipy.special.k0e [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k0e-cupy-gpu-standard"></a>[`scipy.special.k0e [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-k0e-jax-gpu-standard"></a>[`scipy.special.k0e [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-k0e-pytorch-gpu-standard"></a>[`scipy.special.k0e [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L652) · Table ✅ · agrees · GPU · float64

<a id="section-special-k1"></a>

## [`scipy.special.k1`](../reference/special.md#special-k1)

- [ ] <a id="special-k1-array-api-strict-cpu-standard"></a>[`scipy.special.k1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · agrees · CPU · float64
- [ ] <a id="special-k1-dask-cpu-standard"></a>[`scipy.special.k1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k1-jax-cpu-standard"></a>[`scipy.special.k1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k1-numpy-cpu-standard"></a>[`scipy.special.k1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-k1-pytorch-cpu-standard"></a>[`scipy.special.k1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k1-cupy-gpu-standard"></a>[`scipy.special.k1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-k1-jax-gpu-standard"></a>[`scipy.special.k1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-k1-pytorch-gpu-standard"></a>[`scipy.special.k1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L657) · Table ✅ · agrees · GPU · float64

<a id="section-special-k1e"></a>

## [`scipy.special.k1e`](../reference/special.md#special-k1e)

- [ ] <a id="special-k1e-array-api-strict-cpu-standard"></a>[`scipy.special.k1e [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · agrees · CPU · float64
- [ ] <a id="special-k1e-dask-cpu-standard"></a>[`scipy.special.k1e [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k1e-jax-cpu-standard"></a>[`scipy.special.k1e [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k1e-numpy-cpu-standard"></a>[`scipy.special.k1e [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-k1e-pytorch-cpu-standard"></a>[`scipy.special.k1e [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-k1e-cupy-gpu-standard"></a>[`scipy.special.k1e [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-k1e-jax-gpu-standard"></a>[`scipy.special.k1e [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-k1e-pytorch-gpu-standard"></a>[`scipy.special.k1e [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L662) · Table ✅ · agrees · GPU · float64

<a id="section-special-kl-div"></a>

## [`scipy.special.kl_div`](../reference/special.md#special-kl-div)

- [ ] <a id="special-kl-div-array-api-strict-cpu-standard"></a>[`scipy.special.kl_div [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · agrees · CPU · float64
- [ ] <a id="special-kl-div-dask-cpu-standard"></a>[`scipy.special.kl_div [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-kl-div-jax-cpu-standard"></a>[`scipy.special.kl_div [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-kl-div-numpy-cpu-standard"></a>[`scipy.special.kl_div [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-kl-div-pytorch-cpu-standard"></a>[`scipy.special.kl_div [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-kl-div-cupy-gpu-standard"></a>[`scipy.special.kl_div [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-kl-div-jax-gpu-standard"></a>[`scipy.special.kl_div [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-kl-div-pytorch-gpu-standard"></a>[`scipy.special.kl_div [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L430) · Table ⛔ · raised TypeError

<a id="section-special-log-ndtr"></a>

## [`scipy.special.log_ndtr`](../reference/special.md#special-log-ndtr)

- [ ] <a id="special-log-ndtr-array-api-strict-cpu-standard"></a>[`scipy.special.log_ndtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · agrees · CPU · float64
- [ ] <a id="special-log-ndtr-dask-cpu-standard"></a>[`scipy.special.log_ndtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-log-ndtr-jax-cpu-standard"></a>[`scipy.special.log_ndtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-log-ndtr-numpy-cpu-standard"></a>[`scipy.special.log_ndtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-log-ndtr-pytorch-cpu-standard"></a>[`scipy.special.log_ndtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-log-ndtr-cupy-gpu-standard"></a>[`scipy.special.log_ndtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-log-ndtr-jax-gpu-standard"></a>[`scipy.special.log_ndtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-log-ndtr-pytorch-gpu-standard"></a>[`scipy.special.log_ndtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L449) · Table ✅ · agrees · GPU · float64

<a id="section-special-loggamma"></a>

## [`scipy.special.loggamma`](../reference/special.md#special-loggamma)

- [ ] <a id="special-loggamma-array-api-strict-cpu-standard"></a>[`scipy.special.loggamma [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · agrees · CPU · float64
- [ ] <a id="special-loggamma-dask-cpu-standard"></a>[`scipy.special.loggamma [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-loggamma-jax-cpu-standard"></a>[`scipy.special.loggamma [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-loggamma-numpy-cpu-standard"></a>[`scipy.special.loggamma [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-loggamma-pytorch-cpu-standard"></a>[`scipy.special.loggamma [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-loggamma-cupy-gpu-standard"></a>[`scipy.special.loggamma [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-loggamma-jax-gpu-standard"></a>[`scipy.special.loggamma [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-loggamma-pytorch-gpu-standard"></a>[`scipy.special.loggamma [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L725) · Table ⛔ · raised TypeError

<a id="section-special-logit"></a>

## [`scipy.special.logit`](../reference/special.md#special-logit)

- [ ] <a id="special-logit-array-api-strict-cpu-standard"></a>[`scipy.special.logit [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · agrees · CPU · float64
- [ ] <a id="special-logit-dask-cpu-standard"></a>[`scipy.special.logit [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-logit-jax-cpu-standard"></a>[`scipy.special.logit [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-logit-numpy-cpu-standard"></a>[`scipy.special.logit [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-logit-pytorch-cpu-standard"></a>[`scipy.special.logit [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-logit-cupy-gpu-standard"></a>[`scipy.special.logit [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-logit-jax-gpu-standard"></a>[`scipy.special.logit [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-logit-pytorch-gpu-standard"></a>[`scipy.special.logit [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L719) · Table ✅ · agrees · GPU · float64

<a id="section-special-lpmv"></a>

## [`scipy.special.lpmv`](../reference/special.md#special-lpmv)

- [ ] <a id="special-lpmv-array-api-strict-cpu-standard"></a>[`scipy.special.lpmv [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · agrees · CPU · float64
- [ ] <a id="special-lpmv-dask-cpu-standard"></a>[`scipy.special.lpmv [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-lpmv-jax-cpu-standard"></a>[`scipy.special.lpmv [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-lpmv-numpy-cpu-standard"></a>[`scipy.special.lpmv [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-lpmv-pytorch-cpu-standard"></a>[`scipy.special.lpmv [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-lpmv-cupy-gpu-standard"></a>[`scipy.special.lpmv [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-lpmv-jax-gpu-standard"></a>[`scipy.special.lpmv [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-lpmv-pytorch-gpu-standard"></a>[`scipy.special.lpmv [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L498) · Table ⛔ · raised TypeError

<a id="section-special-multigammaln"></a>

## [`scipy.special.multigammaln`](../reference/special.md#special-multigammaln)

- [ ] <a id="special-multigammaln-array-api-strict-cpu-array-dimension"></a>[`scipy.special.multigammaln [Array API Strict CPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · agrees · CPU · float64
- [ ] <a id="special-multigammaln-dask-cpu-array-dimension"></a>[`scipy.special.multigammaln [Dask CPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-multigammaln-jax-cpu-array-dimension"></a>[`scipy.special.multigammaln [JAX CPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-multigammaln-numpy-cpu-array-dimension"></a>[`scipy.special.multigammaln [NumPy CPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-multigammaln-pytorch-cpu-array-dimension"></a>[`scipy.special.multigammaln [PyTorch CPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-multigammaln-array-api-strict-cpu-standard"></a>[`scipy.special.multigammaln [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · agrees · CPU · float64
- [ ] <a id="special-multigammaln-dask-cpu-standard"></a>[`scipy.special.multigammaln [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · raised ValueError
- [ ] <a id="special-multigammaln-jax-cpu-standard"></a>[`scipy.special.multigammaln [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-multigammaln-numpy-cpu-standard"></a>[`scipy.special.multigammaln [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-multigammaln-pytorch-cpu-standard"></a>[`scipy.special.multigammaln [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-multigammaln-cupy-gpu-array-dimension"></a>[`scipy.special.multigammaln [CuPy GPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · raised ValueError
- [ ] <a id="special-multigammaln-jax-gpu-array-dimension"></a>[`scipy.special.multigammaln [JAX GPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-multigammaln-pytorch-gpu-array-dimension"></a>[`scipy.special.multigammaln [PyTorch GPU, array dimension]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-multigammaln-cupy-gpu-standard"></a>[`scipy.special.multigammaln [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-multigammaln-jax-gpu-standard"></a>[`scipy.special.multigammaln [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-multigammaln-pytorch-gpu-standard"></a>[`scipy.special.multigammaln [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_spfun_stats.py#L45) · Table ✅ · agrees · GPU · float64

<a id="section-special-nbdtr"></a>

## [`scipy.special.nbdtr`](../reference/special.md#special-nbdtr)

- [ ] <a id="special-nbdtr-array-api-strict-cpu-standard"></a>[`scipy.special.nbdtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · agrees · CPU · float64
- [ ] <a id="special-nbdtr-dask-cpu-standard"></a>[`scipy.special.nbdtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtr-jax-cpu-standard"></a>[`scipy.special.nbdtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtr-numpy-cpu-standard"></a>[`scipy.special.nbdtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-nbdtr-pytorch-cpu-standard"></a>[`scipy.special.nbdtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtr-cupy-gpu-standard"></a>[`scipy.special.nbdtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-nbdtr-jax-gpu-standard"></a>[`scipy.special.nbdtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-nbdtr-pytorch-gpu-standard"></a>[`scipy.special.nbdtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L503) · Table ⛔ · raised TypeError

<a id="section-special-nbdtrc"></a>

## [`scipy.special.nbdtrc`](../reference/special.md#special-nbdtrc)

- [ ] <a id="special-nbdtrc-array-api-strict-cpu-standard"></a>[`scipy.special.nbdtrc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · agrees · CPU · float64
- [ ] <a id="special-nbdtrc-dask-cpu-standard"></a>[`scipy.special.nbdtrc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtrc-jax-cpu-standard"></a>[`scipy.special.nbdtrc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtrc-numpy-cpu-standard"></a>[`scipy.special.nbdtrc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-nbdtrc-pytorch-cpu-standard"></a>[`scipy.special.nbdtrc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtrc-cupy-gpu-standard"></a>[`scipy.special.nbdtrc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-nbdtrc-jax-gpu-standard"></a>[`scipy.special.nbdtrc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-nbdtrc-pytorch-gpu-standard"></a>[`scipy.special.nbdtrc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L511) · Table ⛔ · raised TypeError

<a id="section-special-nbdtri"></a>

## [`scipy.special.nbdtri`](../reference/special.md#special-nbdtri)

- [ ] <a id="special-nbdtri-array-api-strict-cpu-standard"></a>[`scipy.special.nbdtri [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · agrees · CPU · float64
- [ ] <a id="special-nbdtri-dask-cpu-standard"></a>[`scipy.special.nbdtri [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtri-jax-cpu-standard"></a>[`scipy.special.nbdtri [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtri-numpy-cpu-standard"></a>[`scipy.special.nbdtri [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-nbdtri-pytorch-cpu-standard"></a>[`scipy.special.nbdtri [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-nbdtri-cupy-gpu-standard"></a>[`scipy.special.nbdtri [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-nbdtri-jax-gpu-standard"></a>[`scipy.special.nbdtri [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-nbdtri-pytorch-gpu-standard"></a>[`scipy.special.nbdtri [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L519) · Table ⛔ · raised TypeError

<a id="section-special-ndtr"></a>

## [`scipy.special.ndtr`](../reference/special.md#special-ndtr)

- [ ] <a id="special-ndtr-array-api-strict-cpu-standard"></a>[`scipy.special.ndtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · agrees · CPU · float64
- [ ] <a id="special-ndtr-dask-cpu-standard"></a>[`scipy.special.ndtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ndtr-jax-cpu-standard"></a>[`scipy.special.ndtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ndtr-numpy-cpu-standard"></a>[`scipy.special.ndtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-ndtr-pytorch-cpu-standard"></a>[`scipy.special.ndtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ndtr-cupy-gpu-standard"></a>[`scipy.special.ndtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-ndtr-jax-gpu-standard"></a>[`scipy.special.ndtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-ndtr-pytorch-gpu-standard"></a>[`scipy.special.ndtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L443) · Table ✅ · agrees · GPU · float64

<a id="section-special-ndtri"></a>

## [`scipy.special.ndtri`](../reference/special.md#special-ndtri)

- [ ] <a id="special-ndtri-array-api-strict-cpu-standard"></a>[`scipy.special.ndtri [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · agrees · CPU · float64
- [ ] <a id="special-ndtri-dask-cpu-standard"></a>[`scipy.special.ndtri [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ndtri-jax-cpu-standard"></a>[`scipy.special.ndtri [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ndtri-numpy-cpu-standard"></a>[`scipy.special.ndtri [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-ndtri-pytorch-cpu-standard"></a>[`scipy.special.ndtri [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-ndtri-cupy-gpu-standard"></a>[`scipy.special.ndtri [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-ndtri-jax-gpu-standard"></a>[`scipy.special.ndtri [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-ndtri-pytorch-gpu-standard"></a>[`scipy.special.ndtri [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L585) · Table ✅ · agrees · GPU · float64

<a id="section-special-pdtr"></a>

## [`scipy.special.pdtr`](../reference/special.md#special-pdtr)

- [ ] <a id="special-pdtr-array-api-strict-cpu-standard"></a>[`scipy.special.pdtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · agrees · CPU · float64
- [ ] <a id="special-pdtr-dask-cpu-standard"></a>[`scipy.special.pdtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtr-jax-cpu-standard"></a>[`scipy.special.pdtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtr-numpy-cpu-standard"></a>[`scipy.special.pdtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-pdtr-pytorch-cpu-standard"></a>[`scipy.special.pdtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtr-cupy-gpu-standard"></a>[`scipy.special.pdtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-pdtr-jax-gpu-standard"></a>[`scipy.special.pdtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-pdtr-pytorch-gpu-standard"></a>[`scipy.special.pdtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L605) · Table ⛔ · raised TypeError

<a id="section-special-pdtrc"></a>

## [`scipy.special.pdtrc`](../reference/special.md#special-pdtrc)

- [ ] <a id="special-pdtrc-array-api-strict-cpu-standard"></a>[`scipy.special.pdtrc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · agrees · CPU · float64
- [ ] <a id="special-pdtrc-dask-cpu-standard"></a>[`scipy.special.pdtrc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtrc-jax-cpu-standard"></a>[`scipy.special.pdtrc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtrc-numpy-cpu-standard"></a>[`scipy.special.pdtrc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-pdtrc-pytorch-cpu-standard"></a>[`scipy.special.pdtrc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtrc-cupy-gpu-standard"></a>[`scipy.special.pdtrc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-pdtrc-jax-gpu-standard"></a>[`scipy.special.pdtrc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-pdtrc-pytorch-gpu-standard"></a>[`scipy.special.pdtrc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L610) · Table ⛔ · raised TypeError

<a id="section-special-pdtri"></a>

## [`scipy.special.pdtri`](../reference/special.md#special-pdtri)

- [ ] <a id="special-pdtri-array-api-strict-cpu-standard"></a>[`scipy.special.pdtri [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · agrees · CPU · float64
- [ ] <a id="special-pdtri-dask-cpu-standard"></a>[`scipy.special.pdtri [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtri-jax-cpu-standard"></a>[`scipy.special.pdtri [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtri-numpy-cpu-standard"></a>[`scipy.special.pdtri [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-pdtri-pytorch-cpu-standard"></a>[`scipy.special.pdtri [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pdtri-cupy-gpu-standard"></a>[`scipy.special.pdtri [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-pdtri-jax-gpu-standard"></a>[`scipy.special.pdtri [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-pdtri-pytorch-gpu-standard"></a>[`scipy.special.pdtri [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L615) · Table ⛔ · raised TypeError

<a id="section-special-poch"></a>

## [`scipy.special.poch`](../reference/special.md#special-poch)

- [ ] <a id="special-poch-array-api-strict-cpu-standard"></a>[`scipy.special.poch [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · agrees · CPU · float64
- [ ] <a id="special-poch-dask-cpu-standard"></a>[`scipy.special.poch [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-poch-jax-cpu-standard"></a>[`scipy.special.poch [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-poch-numpy-cpu-standard"></a>[`scipy.special.poch [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-poch-pytorch-cpu-standard"></a>[`scipy.special.poch [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-poch-cupy-gpu-standard"></a>[`scipy.special.poch [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-poch-jax-gpu-standard"></a>[`scipy.special.poch [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-poch-pytorch-gpu-standard"></a>[`scipy.special.poch [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L629) · Table ⛔ · raised TypeError

<a id="section-special-polygamma"></a>

## [`scipy.special.polygamma`](../reference/special.md#special-polygamma)

- [ ] <a id="special-polygamma-array-api-strict-cpu-array-order"></a>[`scipy.special.polygamma [Array API Strict CPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · agrees · CPU · float64
- [ ] <a id="special-polygamma-dask-cpu-array-order"></a>[`scipy.special.polygamma [Dask CPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-polygamma-jax-cpu-array-order"></a>[`scipy.special.polygamma [JAX CPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-polygamma-numpy-cpu-array-order"></a>[`scipy.special.polygamma [NumPy CPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-polygamma-pytorch-cpu-array-order"></a>[`scipy.special.polygamma [PyTorch CPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · raised TypeError
- [ ] <a id="special-polygamma-array-api-strict-cpu-standard"></a>[`scipy.special.polygamma [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · agrees · CPU · float64
- [ ] <a id="special-polygamma-dask-cpu-standard"></a>[`scipy.special.polygamma [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-polygamma-jax-cpu-standard"></a>[`scipy.special.polygamma [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-polygamma-numpy-cpu-standard"></a>[`scipy.special.polygamma [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-polygamma-pytorch-cpu-standard"></a>[`scipy.special.polygamma [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-polygamma-cupy-gpu-array-order"></a>[`scipy.special.polygamma [CuPy GPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-polygamma-jax-gpu-array-order"></a>[`scipy.special.polygamma [JAX GPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-polygamma-pytorch-gpu-array-order"></a>[`scipy.special.polygamma [PyTorch GPU, array order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · raised TypeError
- [ ] <a id="special-polygamma-cupy-gpu-standard"></a>[`scipy.special.polygamma [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · raised AttributeError
- [ ] <a id="special-polygamma-jax-gpu-standard"></a>[`scipy.special.polygamma [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-polygamma-pytorch-gpu-standard"></a>[`scipy.special.polygamma [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L1582) · Table ✅ · agrees · GPU · float64

<a id="section-special-pseudo-huber"></a>

## [`scipy.special.pseudo_huber`](../reference/special.md#special-pseudo-huber)

- [ ] <a id="special-pseudo-huber-array-api-strict-cpu-standard"></a>[`scipy.special.pseudo_huber [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · agrees · CPU · float64
- [ ] <a id="special-pseudo-huber-dask-cpu-standard"></a>[`scipy.special.pseudo_huber [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pseudo-huber-jax-cpu-standard"></a>[`scipy.special.pseudo_huber [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pseudo-huber-numpy-cpu-standard"></a>[`scipy.special.pseudo_huber [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-pseudo-huber-pytorch-cpu-standard"></a>[`scipy.special.pseudo_huber [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-pseudo-huber-cupy-gpu-standard"></a>[`scipy.special.pseudo_huber [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-pseudo-huber-jax-gpu-standard"></a>[`scipy.special.pseudo_huber [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-pseudo-huber-pytorch-gpu-standard"></a>[`scipy.special.pseudo_huber [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L640) · Table ⛔ · raised TypeError

<a id="section-special-psi"></a>

## [`scipy.special.psi`](../reference/special.md#special-psi)

- [ ] <a id="special-psi-array-api-strict-cpu-standard"></a>[`scipy.special.psi [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · agrees · CPU · float64
- [ ] <a id="special-psi-dask-cpu-standard"></a>[`scipy.special.psi [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-psi-jax-cpu-standard"></a>[`scipy.special.psi [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-psi-numpy-cpu-standard"></a>[`scipy.special.psi [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-psi-pytorch-cpu-standard"></a>[`scipy.special.psi [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-psi-cupy-gpu-standard"></a>[`scipy.special.psi [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-psi-jax-gpu-standard"></a>[`scipy.special.psi [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-psi-pytorch-gpu-standard"></a>[`scipy.special.psi [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L983) · Table ✅ · agrees · GPU · float64

<a id="section-special-radian"></a>

## [`scipy.special.radian`](../reference/special.md#special-radian)

- [ ] <a id="special-radian-array-api-strict-cpu-standard"></a>[`scipy.special.radian [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · agrees · CPU · float64
- [ ] <a id="special-radian-dask-cpu-standard"></a>[`scipy.special.radian [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-radian-jax-cpu-standard"></a>[`scipy.special.radian [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-radian-numpy-cpu-standard"></a>[`scipy.special.radian [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-radian-pytorch-cpu-standard"></a>[`scipy.special.radian [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-radian-cupy-gpu-standard"></a>[`scipy.special.radian [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-radian-jax-gpu-standard"></a>[`scipy.special.radian [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-radian-pytorch-gpu-standard"></a>[`scipy.special.radian [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L988) · Table ⛔ · raised TypeError

<a id="section-special-rel-entr"></a>

## [`scipy.special.rel_entr`](../reference/special.md#special-rel-entr)

- [ ] <a id="special-rel-entr-array-api-strict-cpu-standard"></a>[`scipy.special.rel_entr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · agrees · CPU · float64
- [ ] <a id="special-rel-entr-dask-cpu-standard"></a>[`scipy.special.rel_entr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-rel-entr-jax-cpu-standard"></a>[`scipy.special.rel_entr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-rel-entr-numpy-cpu-standard"></a>[`scipy.special.rel_entr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-rel-entr-pytorch-cpu-standard"></a>[`scipy.special.rel_entr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-rel-entr-cupy-gpu-standard"></a>[`scipy.special.rel_entr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-rel-entr-jax-gpu-standard"></a>[`scipy.special.rel_entr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-rel-entr-pytorch-gpu-standard"></a>[`scipy.special.rel_entr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L645) · Table ✅ · agrees · GPU · float64

<a id="section-special-rgamma"></a>

## [`scipy.special.rgamma`](../reference/special.md#special-rgamma)

- [ ] <a id="special-rgamma-array-api-strict-cpu-standard"></a>[`scipy.special.rgamma [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · agrees · CPU · float64
- [ ] <a id="special-rgamma-dask-cpu-standard"></a>[`scipy.special.rgamma [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-rgamma-jax-cpu-standard"></a>[`scipy.special.rgamma [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-rgamma-numpy-cpu-standard"></a>[`scipy.special.rgamma [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-rgamma-pytorch-cpu-standard"></a>[`scipy.special.rgamma [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-rgamma-cupy-gpu-standard"></a>[`scipy.special.rgamma [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-rgamma-jax-gpu-standard"></a>[`scipy.special.rgamma [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-rgamma-pytorch-gpu-standard"></a>[`scipy.special.rgamma [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L994) · Table ⛔ · raised TypeError

<a id="section-special-sinc"></a>

## [`scipy.special.sinc`](../reference/special.md#special-sinc)

- [ ] <a id="special-sinc-array-api-strict-cpu-standard"></a>[`scipy.special.sinc [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · agrees · CPU · float64
- [ ] <a id="special-sinc-dask-cpu-standard"></a>[`scipy.special.sinc [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-sinc-jax-cpu-standard"></a>[`scipy.special.sinc [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-sinc-numpy-cpu-standard"></a>[`scipy.special.sinc [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-sinc-pytorch-cpu-standard"></a>[`scipy.special.sinc [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-sinc-cupy-gpu-standard"></a>[`scipy.special.sinc [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-sinc-jax-gpu-standard"></a>[`scipy.special.sinc [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-sinc-pytorch-gpu-standard"></a>[`scipy.special.sinc [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L11) · Table ✅ · agrees · GPU · float64

<a id="section-special-sindg"></a>

## [`scipy.special.sindg`](../reference/special.md#special-sindg)

- [ ] <a id="special-sindg-array-api-strict-cpu-standard"></a>[`scipy.special.sindg [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · agrees · CPU · float64
- [ ] <a id="special-sindg-dask-cpu-standard"></a>[`scipy.special.sindg [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-sindg-jax-cpu-standard"></a>[`scipy.special.sindg [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-sindg-numpy-cpu-standard"></a>[`scipy.special.sindg [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-sindg-pytorch-cpu-standard"></a>[`scipy.special.sindg [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-sindg-cupy-gpu-standard"></a>[`scipy.special.sindg [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-sindg-jax-gpu-standard"></a>[`scipy.special.sindg [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-sindg-pytorch-gpu-standard"></a>[`scipy.special.sindg [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1004) · Table ⛔ · raised TypeError

<a id="section-special-spence"></a>

## [`scipy.special.spence`](../reference/special.md#special-spence)

- [ ] <a id="special-spence-array-api-strict-cpu-standard"></a>[`scipy.special.spence [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · agrees · CPU · float64
- [ ] <a id="special-spence-dask-cpu-standard"></a>[`scipy.special.spence [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-spence-jax-cpu-standard"></a>[`scipy.special.spence [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-spence-numpy-cpu-standard"></a>[`scipy.special.spence [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-spence-pytorch-cpu-standard"></a>[`scipy.special.spence [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-spence-cupy-gpu-standard"></a>[`scipy.special.spence [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Table ⛔ · raised TypeError
- [ ] <a id="special-spence-jax-gpu-standard"></a>[`scipy.special.spence [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-spence-pytorch-gpu-standard"></a>[`scipy.special.spence [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L707) · Table ⛔ · raised TypeError

<a id="section-special-stdtr"></a>

## [`scipy.special.stdtr`](../reference/special.md#special-stdtr)

- [ ] <a id="special-stdtr-array-api-strict-cpu-standard"></a>[`scipy.special.stdtr [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · agrees · CPU · float64
- [ ] <a id="special-stdtr-dask-cpu-standard"></a>[`scipy.special.stdtr [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-stdtr-jax-cpu-standard"></a>[`scipy.special.stdtr [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-stdtr-numpy-cpu-standard"></a>[`scipy.special.stdtr [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-stdtr-pytorch-cpu-standard"></a>[`scipy.special.stdtr [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-stdtr-cupy-gpu-standard"></a>[`scipy.special.stdtr [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-stdtr-jax-gpu-standard"></a>[`scipy.special.stdtr [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-stdtr-pytorch-gpu-standard"></a>[`scipy.special.stdtr [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L715) · Table ⛔ · raised TypeError

<a id="section-special-stdtrit"></a>

## [`scipy.special.stdtrit`](../reference/special.md#special-stdtrit)

- [ ] <a id="special-stdtrit-array-api-strict-cpu-standard"></a>[`scipy.special.stdtrit [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · agrees · CPU · float64
- [ ] <a id="special-stdtrit-dask-cpu-standard"></a>[`scipy.special.stdtrit [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-stdtrit-jax-cpu-standard"></a>[`scipy.special.stdtrit [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Table ⛔ · raised TypeError
- [ ] <a id="special-stdtrit-numpy-cpu-standard"></a>[`scipy.special.stdtrit [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-stdtrit-pytorch-cpu-standard"></a>[`scipy.special.stdtrit [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-stdtrit-cupy-gpu-standard"></a>[`scipy.special.stdtrit [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-stdtrit-jax-gpu-standard"></a>[`scipy.special.stdtrit [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Table ⛔ · raised TypeError
- [ ] <a id="special-stdtrit-pytorch-gpu-standard"></a>[`scipy.special.stdtrit [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L726) · Table ⛔ · raised TypeError

<a id="section-special-tandg"></a>

## [`scipy.special.tandg`](../reference/special.md#special-tandg)

- [ ] <a id="special-tandg-array-api-strict-cpu-standard"></a>[`scipy.special.tandg [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · agrees · CPU · float64
- [ ] <a id="special-tandg-dask-cpu-standard"></a>[`scipy.special.tandg [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-tandg-jax-cpu-standard"></a>[`scipy.special.tandg [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-tandg-numpy-cpu-standard"></a>[`scipy.special.tandg [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-tandg-pytorch-cpu-standard"></a>[`scipy.special.tandg [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-tandg-cupy-gpu-standard"></a>[`scipy.special.tandg [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-tandg-jax-gpu-standard"></a>[`scipy.special.tandg [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-tandg-pytorch-gpu-standard"></a>[`scipy.special.tandg [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1097) · Table ⛔ · raised TypeError

<a id="section-special-xlog1py"></a>

## [`scipy.special.xlog1py`](../reference/special.md#special-xlog1py)

- [ ] <a id="special-xlog1py-array-api-strict-cpu-standard"></a>[`scipy.special.xlog1py [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · agrees · CPU · float64
- [ ] <a id="special-xlog1py-dask-cpu-standard"></a>[`scipy.special.xlog1py [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-xlog1py-jax-cpu-standard"></a>[`scipy.special.xlog1py [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-xlog1py-numpy-cpu-standard"></a>[`scipy.special.xlog1py [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-xlog1py-pytorch-cpu-standard"></a>[`scipy.special.xlog1py [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-xlog1py-cupy-gpu-standard"></a>[`scipy.special.xlog1py [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-xlog1py-jax-gpu-standard"></a>[`scipy.special.xlog1py [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-xlog1py-pytorch-gpu-standard"></a>[`scipy.special.xlog1py [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L702) · Table ✅ · agrees · GPU · float64

<a id="section-special-xlogy"></a>

## [`scipy.special.xlogy`](../reference/special.md#special-xlogy)

- [ ] <a id="special-xlogy-array-api-strict-cpu-standard"></a>[`scipy.special.xlogy [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · agrees · CPU · float64
- [ ] <a id="special-xlogy-dask-cpu-standard"></a>[`scipy.special.xlogy [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-xlogy-jax-cpu-standard"></a>[`scipy.special.xlogy [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-xlogy-numpy-cpu-standard"></a>[`scipy.special.xlogy [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-xlogy-pytorch-cpu-standard"></a>[`scipy.special.xlogy [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-xlogy-cupy-gpu-standard"></a>[`scipy.special.xlogy [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-xlogy-jax-gpu-standard"></a>[`scipy.special.xlogy [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-xlogy-pytorch-gpu-standard"></a>[`scipy.special.xlogy [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L696) · Table ✅ · agrees · GPU · float64

<a id="section-special-y0"></a>

## [`scipy.special.y0`](../reference/special.md#special-y0)

- [ ] <a id="special-y0-array-api-strict-cpu-standard"></a>[`scipy.special.y0 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · agrees · CPU · float64
- [ ] <a id="special-y0-dask-cpu-standard"></a>[`scipy.special.y0 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-y0-jax-cpu-standard"></a>[`scipy.special.y0 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-y0-numpy-cpu-standard"></a>[`scipy.special.y0 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-y0-pytorch-cpu-standard"></a>[`scipy.special.y0 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-y0-cupy-gpu-standard"></a>[`scipy.special.y0 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-y0-jax-gpu-standard"></a>[`scipy.special.y0 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-y0-pytorch-gpu-standard"></a>[`scipy.special.y0 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1107) · Table ✅ · agrees · GPU · float64

<a id="section-special-y1"></a>

## [`scipy.special.y1`](../reference/special.md#special-y1)

- [ ] <a id="special-y1-array-api-strict-cpu-standard"></a>[`scipy.special.y1 [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · agrees · CPU · float64
- [ ] <a id="special-y1-dask-cpu-standard"></a>[`scipy.special.y1 [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-y1-jax-cpu-standard"></a>[`scipy.special.y1 [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-y1-numpy-cpu-standard"></a>[`scipy.special.y1 [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-y1-pytorch-cpu-standard"></a>[`scipy.special.y1 [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-y1-cupy-gpu-standard"></a>[`scipy.special.y1 [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-y1-jax-gpu-standard"></a>[`scipy.special.y1 [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-y1-pytorch-gpu-standard"></a>[`scipy.special.y1 [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1112) · Table ✅ · agrees · GPU · float64

<a id="section-special-yn"></a>

## [`scipy.special.yn`](../reference/special.md#special-yn)

- [ ] <a id="special-yn-array-api-strict-cpu-scalar-order"></a>[`scipy.special.yn [Array API Strict CPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · agrees · CPU · float64
- [ ] <a id="special-yn-dask-cpu-scalar-order"></a>[`scipy.special.yn [Dask CPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-yn-jax-cpu-scalar-order"></a>[`scipy.special.yn [JAX CPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-yn-numpy-cpu-scalar-order"></a>[`scipy.special.yn [NumPy CPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-yn-pytorch-cpu-scalar-order"></a>[`scipy.special.yn [PyTorch CPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-yn-array-api-strict-cpu-standard"></a>[`scipy.special.yn [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · agrees · CPU · float64
- [ ] <a id="special-yn-dask-cpu-standard"></a>[`scipy.special.yn [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-yn-jax-cpu-standard"></a>[`scipy.special.yn [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · raised TypeError
- [ ] <a id="special-yn-numpy-cpu-standard"></a>[`scipy.special.yn [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-yn-pytorch-cpu-standard"></a>[`scipy.special.yn [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-yn-cupy-gpu-scalar-order"></a>[`scipy.special.yn [CuPy GPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-yn-jax-gpu-scalar-order"></a>[`scipy.special.yn [JAX GPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-yn-pytorch-gpu-scalar-order"></a>[`scipy.special.yn [PyTorch GPU, scalar order]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ⛔ · raised TypeError
- [ ] <a id="special-yn-cupy-gpu-standard"></a>[`scipy.special.yn [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-yn-jax-gpu-standard"></a>[`scipy.special.yn [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ⛔ · raised TypeError
- [ ] <a id="special-yn-pytorch-gpu-standard"></a>[`scipy.special.yn [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/functions.json#L748) · Table ⛔ · raised TypeError

<a id="section-special-zeta"></a>

## [`scipy.special.zeta`](../reference/special.md#special-zeta)

- [ ] <a id="special-zeta-array-api-strict-cpu-standard"></a>[`scipy.special.zeta [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · agrees · CPU · float64
- [ ] <a id="special-zeta-dask-cpu-standard"></a>[`scipy.special.zeta [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-zeta-jax-cpu-standard"></a>[`scipy.special.zeta [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-zeta-numpy-cpu-standard"></a>[`scipy.special.zeta [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-zeta-pytorch-cpu-standard"></a>[`scipy.special.zeta [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-zeta-cupy-gpu-standard"></a>[`scipy.special.zeta [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-zeta-jax-gpu-standard"></a>[`scipy.special.zeta [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-zeta-pytorch-gpu-standard"></a>[`scipy.special.zeta [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_basic.py#L3394) · Table ✅ · agrees · GPU · float64

<a id="section-special-zetac"></a>

## [`scipy.special.zetac`](../reference/special.md#special-zetac)

- [ ] <a id="special-zetac-array-api-strict-cpu-standard"></a>[`scipy.special.zetac [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · agrees · CPU · float64
- [ ] <a id="special-zetac-dask-cpu-standard"></a>[`scipy.special.zetac [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-zetac-jax-cpu-standard"></a>[`scipy.special.zetac [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-zetac-numpy-cpu-standard"></a>[`scipy.special.zetac [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Table ✅ · reference · CPU · float64
- [ ] <a id="special-zetac-pytorch-cpu-standard"></a>[`scipy.special.zetac [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Table ✅ · agrees · CPU · float64
- [ ] <a id="special-zetac-cupy-gpu-standard"></a>[`scipy.special.zetac [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Table ✅ · agrees · GPU · float64
- [ ] <a id="special-zetac-jax-gpu-standard"></a>[`scipy.special.zetac [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Table ⛔ · agrees · GPU · float64
- [ ] <a id="special-zetac-pytorch-gpu-standard"></a>[`scipy.special.zetac [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/special/_special_ufuncs.cpp#L1128) · Table ⛔ · raised TypeError

<a id="section-stats-ttest-1samp"></a>

## [`scipy.stats.ttest_1samp`](../reference/stats.md#stats-ttest-1samp)

- [ ] <a id="stats-ttest-1samp-array-api-strict-cpu-standard"></a>[`scipy.stats.ttest_1samp [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · agrees · CPU · float64
- [ ] <a id="stats-ttest-1samp-dask-cpu-standard"></a>[`scipy.stats.ttest_1samp [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Table ✅ · agrees · CPU · float64
- [ ] <a id="stats-ttest-1samp-jax-cpu-standard"></a>[`scipy.stats.ttest_1samp [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Table ✅ · agrees · CPU · float64
- [ ] <a id="stats-ttest-1samp-numpy-cpu-standard"></a>[`scipy.stats.ttest_1samp [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Table ✅ · reference · CPU · float64
- [ ] <a id="stats-ttest-1samp-pytorch-cpu-standard"></a>[`scipy.stats.ttest_1samp [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Table ✅ · agrees · CPU · float64
- [ ] <a id="stats-ttest-1samp-cupy-gpu-standard"></a>[`scipy.stats.ttest_1samp [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Table ✅ · agrees · GPU · float64
- [ ] <a id="stats-ttest-1samp-jax-gpu-standard"></a>[`scipy.stats.ttest_1samp [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Table ✅ · agrees · GPU · float64
- [ ] <a id="stats-ttest-1samp-pytorch-gpu-standard"></a>[`scipy.stats.ttest_1samp [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L6119) · Table ⛔ · raised TypeError

<a id="section-stats-zscore"></a>

## [`scipy.stats.zscore`](../reference/stats.md#stats-zscore)

- [ ] <a id="stats-zscore-array-api-strict-cpu-standard"></a>[`scipy.stats.zscore [Array API Strict CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · agrees · CPU · float64
- [ ] <a id="stats-zscore-dask-cpu-standard"></a>[`scipy.stats.zscore [Dask CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Table ✅ · agrees · CPU · float64
- [ ] <a id="stats-zscore-jax-cpu-standard"></a>[`scipy.stats.zscore [JAX CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Table ✅ · agrees · CPU · float64
- [ ] <a id="stats-zscore-numpy-cpu-standard"></a>[`scipy.stats.zscore [NumPy CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Table ✅ · reference · CPU · float64
- [ ] <a id="stats-zscore-pytorch-cpu-standard"></a>[`scipy.stats.zscore [PyTorch CPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Table ✅ · agrees · CPU · float64
- [ ] <a id="stats-zscore-cupy-gpu-standard"></a>[`scipy.stats.zscore [CuPy GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Table ✅ · agrees · GPU · float64
- [ ] <a id="stats-zscore-jax-gpu-standard"></a>[`scipy.stats.zscore [JAX GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Table ✅ · agrees · GPU · float64
- [ ] <a id="stats-zscore-pytorch-gpu-standard"></a>[`scipy.stats.zscore [PyTorch GPU, standard]`](https://github.com/scipy/scipy/blob/v1.18.1/scipy/stats/_stats_py.py#L2672) · Table ✅ · agrees · GPU · float64
