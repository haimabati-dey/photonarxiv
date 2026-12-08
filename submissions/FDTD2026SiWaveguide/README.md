# 1D FDTD Bragg Reflector & Silicon Waveguide Effective Index Benchmark

- **Authors:** Ada Lovelace (`https://orcid.org/0000-0000-0000-0001`), James Clerk Maxwell (`https://orcid.org/0000-0000-0000-0002`)
- **Date:** 2026-12-08
- **Domain:** FDTD / Time-Domain Electromagnetics
- **Solver:** Standalone Python 1D Yee-Grid FDTD (zero external dependencies)
- **License:** CC-BY-4.0 (data/text) & MIT (code)
- **Zenodo DOI:** Pending release

## Abstract

This reference submission demonstrates the PhotonArxiv directory structure, numerical metadata schema, and reproducible workflow using a self-contained 1D Yee-grid FDTD simulation of a quarter-wave dielectric Bragg mirror centered at $\lambda_0 = 1550	ext{ nm}$ ($n_{	ext{Si}} = 3.48$, $n_{	ext{SiO}_2} = 1.44$) alongside benchmark dispersion data.

## Numerical Setup

- **Spatial step ($\Delta z$):** $10	ext{ nm}$ ($pprox 44$ grid cells per material wavelength in silicon at $1550	ext{ nm}$)
- **Courant factor ($S_c$):** $0.99$ ($\Delta t = S_c \Delta z / c_0$)
- **Boundary conditions:** First-order Mur absorbing boundary conditions at domain edges
- **Source:** Gaussian-modulated broadband pulse centered at $\lambda_0 = 1550	ext{ nm}$

## Files Included

- `data/bragg_reflectance_benchmark.csv`: Reference analytical transfer-matrix reflectance spectrum ($1300	ext{–}1800	ext{ nm}$) for a 6-pair $	ext{Si}/	ext{SiO}_2$ Distributed Bragg Reflector.
- `code/fdtd_1d_bragg.py`: Standalone Python 3 Yee-grid FDTD solver computing time-domain field propagation and peak stopband reflectance without third-party libraries.

## Reproduction Steps

```bash
cd submissions/2026-si-waveguide-mode-fdtd
python3 code/fdtd_1d_bragg.py
```
