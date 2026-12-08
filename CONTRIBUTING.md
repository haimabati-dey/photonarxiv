# Contributing & Peer Review Guidelines — PhotonArxiv

Thank you for contributing to **PhotonArxiv**. Every submission is openly reviewed for physical/numerical clarity, open licensing, and reproducibility before being merged and archived with a Zenodo DOI.

## 1. Scope & Submission Standards

Submissions should focus on FDTD, computational electromagnetics (CEM), or nanophotonics and include:
- **Simulation Parameters:** Spatial resolution ($\Delta x, \Delta y, \Delta z$ or points per wavelength), Courant factor, boundary conditions (PML thickness, Bloch/periodic boundaries), source type/bandwidth, and material refractive index models ($n, k$ or Drude-Lorentz parameters).
- **Explicit Open License:** `CC-BY-4.0` or `CC0-1.0` for datasets/documentation, and `MIT`, `Apache-2.0`, or `GPL-3.0` for simulation scripts.
- **Runnable Code or Structured Data:** Scripts for open-source solvers (e.g., Meep, openEMS, S4, rcwa) or open-format data exports (`.csv`, `.h5`, `.npz`, `.json`, `.gds`) so reviewers without proprietary licenses can inspect results.

## 2. Step-by-Step Submission Workflow

### Step 1: Open a Submission Intake Issue
Go to **Issues > New Issue** and select **PhotonArxiv Submission Intake**. Provide your title, authors, ORCID iDs, solver/method details, abstract, license, and proposed folder slug (`YYYY-short-slug`).

### Step 2: Prepare Your Submission Folder
Fork `photonarxiv` and create a folder under `submissions/<year>-<slug>/` following `submissions/2026-si-waveguide-mode-fdtd/`:

```text
submissions/2026-your-slug/
├── README.md          # Title, authors, ORCIDs, simulation setup, and reproduction steps
├── metadata.yml       # Structured metadata validated automatically by GitHub Actions
├── LICENSE            # Open license for your submission
├── data/              # Simulation outputs, spectra, field slices, or material tables
└── code/              # Simulation scripts, geometry builders, and analysis/plotting code
```

### Step 3: Open a Pull Request
Open a Pull Request against `main` referencing your intake issue (`Closes #<issue-number>`). GitHub Actions will automatically check your folder naming, required files, and `metadata.yml` fields.

## 3. Open Peer Review Checklist

Community reviewers use the **Community Peer Review** issue form to evaluate:
1. **Numerical & Physical Soundness:** Are mesh resolution, PML placement, simulation runtime/shutoff criteria, and material models well justified?
2. **Reproducibility:** Do the provided scripts and data files run cleanly and match the reported figures/tables?
3. **Metadata & Licensing:** Are `metadata.yml`, `README.md`, `LICENSE`, and literature citations complete?

## 4. Acceptance & Zenodo DOI Archiving

Once at least two reviewers (including one maintainer) approve the Pull Request and CI checks pass:
1. A maintainer merges the Pull Request into `main`.
2. A maintainer publishes a tagged GitHub Release (e.g., `v1.0.0`) noting the accepted submission.
3. Zenodo mints a permanent DataCite DOI and indexes the release in the **PhotonArxiv** Zenodo Community.
