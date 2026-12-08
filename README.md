# PhotonArxiv

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)

**PhotonArxiv** is a zero-cost, community-operated open-science repository for **FDTD, numerical electromagnetics, and nanophotonics** research artifacts—powered by **GitHub**, **Zenodo**, and **ORCID**.

> *Note: PhotonArxiv is an independent, community-curated simulation and reproducible artifact repository and is not affiliated with arXiv.org.*

## What Belongs in PhotonArxiv

- **FDTD & Numerical Electromagnetics Benchmarks:** Grid-convergence tests, PML boundary condition studies, dispersion models, and solver comparisons (Meep, Lumerical, Tidy3D, openEMS, custom Yee-grid codes).
- **Nanophotonics & Metasurface Designs:** Unit-cell phase/amplitude libraries, photonic crystal bandstructures, waveguide mode profiles, and inverse-design datasets.
- **Reproducible Simulation Workflows:** Input scripts, geometry files (`.gds`, `.stl`), material dispersion tables, and post-processing notebooks paired with documented outputs.
- **Replication Studies & Technical Notes:** Independent verification of published photonic device simulations, negative results, and numerical stability notes.

## Quick Start for Contributors

1. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for simulation documentation, metadata, and licensing requirements.
2. Open a [New Submission Issue](../../issues/new?template=submission.yml) to propose your simulation artifact or study.
3. Fork `photonarxiv`, add your submission under `submissions/<year>-<slug>/`, and open a Pull Request referencing your submission issue.
4. Once automated validation checks pass and community reviewers verify reproducibility, maintainers merge your work and publish a tagged GitHub release to mint a permanent Zenodo DOI.

## Repository Structure

```text
photonarxiv/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── submission.yml          # Structured intake for FDTD / nanophotonics submissions
│   │   └── peer_review.yml         # Structured peer-review checklist for community reviewers
│   └── workflows/
│       └── validate_submission.yml # Automated CI checks on pull requests
├── docs/
│   └── index.md                    # Public GitHub Pages catalog
├── submissions/
│   └── 2026-si-waveguide-mode-fdtd/ # Reference FDTD simulation submission
├── CITATION.cff                    # Machine-readable repository citation metadata
├── CODE_OF_CONDUCT.md              # Community standards and moderation policy
├── CONTRIBUTING.md                 # Submission rules, review workflow, and acceptance criteria
├── LICENSE                         # CC-BY-4.0 default repository license
└── README.md                       # Repository overview and setup instructions
```

## Final Setup Steps (After Uploading)

1. **Connect to Zenodo:** Log in at [zenodo.org](https://zenodo.org/) using your GitHub account, enable `photonarxiv` under **GitHub** settings, and create the **PhotonArxiv** Zenodo Community.
2. **Mint your first DOI:** Publish a `v0.1.0` GitHub Release to trigger Zenodo archiving, then replace `10.5281/zenodo.XXXXXXX` above with your minted DOI.
3. **Enable GitHub Pages:** In **Settings > Pages**, set **Source** to **Deploy from a branch**, select `main` and `/docs`, and save.
