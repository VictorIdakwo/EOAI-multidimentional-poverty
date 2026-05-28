# Earth Observation & AI for Multidimensional Poverty Estimation in Africa

End-to-end deep-learning system that estimates **Meta's Relative Wealth Index (RWI)** for African communities directly from satellite imagery, benchmarks the quality–cost trade-off across three sensor resolutions, and uses explainable-AI methods to make the predictions interpretable for policy.

> Companion project for a PhD application to **Chalmers University of Technology** on *Earth Observation, Data Science and AI for poverty estimation in Africa*.

---

## 1. Project objectives

| # | Objective | Where it lives in the notebook |
|---|-----------|--------------------------------|
| 1 | **Deep learning** for poverty estimation from Sentinel-2 imagery across African communities, space and time | Part 1 |
| 2 | **Cross-resolution comparison** — Pléiades (2 m) vs Sentinel-2 (10 m) vs Landsat-8/9 (30 m) to map the precision–cost Pareto frontier | Part 2 |
| 3 | **AI explainability** (Grad-CAM, Occlusion Sensitivity, Integrated Gradients) to reveal what visual features drive the model's predictions and build trust for policy use | Part 3 |
| 4 | **Country-by-country dashboards** with stratified sampling, spatial interpolation and clipping to true national boundaries | Part 4 |
| 5 | **Individual per-country maps** showing interpolated actual vs predicted RWI surfaces | Part 5 |

---

## 2. Study area

Eight African countries: **Nigeria, Ethiopia, Kenya, Tanzania, Ghana, Malawi, Rwanda, Uganda**.
Ground truth: **2,400** RWI grid cells (~2.4 km × 2.4 km each, 300 per country).

---

## 3. Pipeline at a glance

```
RWI (Meta, via GEE)                  Sentinel-2 / Landsat / Pléiades (via GEE)
        │                                            │
        └────────────┬───────────────────────────────┘
                     ▼
            2.4 km × 2.4 km patches
                     │
                     ▼
        4-channel (RGB + NIR) ResNet-18 regressor
                     │
        ┌────────────┼──────────────┐
        ▼            ▼              ▼
   Predictions   Explainability  Resolution
   (per cell)    (Grad-CAM /     benchmark
                  Occlusion /    (Pareto)
                  Integrated
                  Gradients)
        │
        ▼
   Interpolation + clipping to country polygons
        │
        ▼
   Per-country / continental dashboards
```

Architecture:
- Backbone: **ResNet-18** (ImageNet-pretrained, conv1 modified to accept 4 channels)
- Head: 512 → 256 → 64 → 1 (regression)
- Loss: MSE  •  Optimiser: AdamW (lr 1e-4, wd 1e-4)  •  Scheduler: Cosine annealing
- Validation: **5-fold cross-validation** with early stopping (patience = 5)
- Augmentation: random flips + ±15° rotation + ColorJitter on RGB-only (NIR untouched)
- Input size: 224 × 224

---

## 4. Repository structure

```
.
├── satellite_poverty_estimation.ipynb   # Main end-to-end notebook (Parts 1–5)
├── africa_boundary.geojson              # Single source of truth for all maps (ADM0_NAME)
├── africa_boundary.qmd                  # QGIS sidecar for the GeoJSON
├── generate_letter.py                   # Helper that produced the application letter
├── data/
│   ├── rwi_samples.csv                  # Cached Meta RWI samples queried from GEE
│   ├── predictions.csv                  # Per-sample actual vs predicted RWI
│   ├── country_performance*.csv         # Per-country R² / RMSE / MAE
│   ├── *.png                            # All result figures (training, dashboards, maps)
│   └── country_maps/                    # Per-country interpolated-RWI map PNGs
├── README.md
└── .gitignore                           # Excludes secret/, .venv/, large checkpoints
```

Excluded from version control (regenerable):
- `secret/` – GEE service-account key (see Section 6)
- `.venv/` – Python virtual environment
- `data/patches/` – downloaded satellite patches (~48 MB)
- `data/poverty_resnet18_rwi.pth` – trained model checkpoint (~45 MB)
- `data/rwi_interactive_map.html` – generated Folium map

---

## 5. Setup

### Requirements
- Python 3.10+ (3.13/3.14 tested)
- A Google Earth Engine account with a service-account key (see Section 6)
- Optional GPU: PyTorch will fall back to CPU if CUDA is unavailable

### Install
```bash
git clone https://github.com/VictorIdakwo/EOAI_multidimentional_poverty.git
cd EOAI_multidimentional_poverty
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux

pip install -r requirements.txt
```

If `requirements.txt` is not yet present, the notebook's first cell lists the packages:
```
earthengine-api  geemap  torch  torchvision
captum  scikit-learn  pandas  geopandas
matplotlib  seaborn  tqdm  fvcore  shapely
folium  python-docx
```

---

## 6. Google Earth Engine credentials (NOT included in this repo)

The notebook authenticates against GEE using a **service-account JSON key**, which is excluded from version control by `.gitignore`.

### How to get your own key

1. Create / sign in at **<https://earthengine.google.com>** and request access for your Google Cloud project.
2. In **Google Cloud Console**:
   - Open *IAM & Admin → Service Accounts → Create Service Account*
   - Grant the role **Earth Engine Resource Admin** (or at minimum *Earth Engine Resource Viewer*)
   - Open the new service account → *Keys → Add Key → Create new key → JSON*
3. Save the downloaded JSON file at:
   ```
   <repo-root>/secret/<your-service-account>.json
   ```
4. Register the service account email with GEE at <https://signup.earthengine.google.com/#!/service_accounts>.
5. Open the notebook and update **cell 1.1** (Authentication) so `SERVICE_ACCOUNT_KEY` points at the JSON file name you saved.

The notebook will then call `ee.Initialize(credentials=...)` and you can run the full pipeline.

---

## 7. Data sources

| Dataset | Source | How accessed |
|---------|--------|--------------|
| Relative Wealth Index (RWI) | Meta Data for Good — Chi et al., *PNAS 2022* | GEE community catalog: `projects/sat-io/open-datasets/facebook/relative_wealth_index` |
| Sentinel-2 SR Harmonized | Copernicus / ESA | GEE: `COPERNICUS/S2_SR_HARMONIZED` |
| Landsat-8/9 Collection 2 L2 | USGS / NASA | GEE: `LANDSAT/LC08/C02/T1_L2`, `LANDSAT/LC09/C02/T1_L2` |
| Pléiades (2 m) | Airbus | *Simulated in this notebook via bicubic upsampling of Sentinel-2* |
| Africa country boundaries | FAO GAUL (ADM0) | `africa_boundary.geojson` (bundled in the repo) |

---

## 8. Reproducing the results

1. Open `satellite_poverty_estimation.ipynb` in JupyterLab or VS Code.
2. Run **cells 0 → 1.1** to install dependencies and authenticate with GEE.
3. Run **cells 1.2 → 1.6** to load RWI ground truth and prepare patches.
   - On first run, `rwi_samples.csv` is fetched from GEE (~1 minute).
   - Synthetic patches are generated for a quick demo; replace by calling `download_patches(rwi_df, sensor="sentinel2")` to fetch real Sentinel-2 imagery.
4. Run **Part 1** for 5-fold cross-validated training.
5. Run **Part 2** for the resolution benchmark.
6. Run **Part 3** for explainability (Grad-CAM / Occlusion / Integrated Gradients).
7. Run **Part 4 → Part 5** for per-country interpolated maps clipped to national boundaries.

Generated artefacts land in `data/` and `data/country_maps/`.

---

## 9. Key results (with synthetic patches — replace with real GEE patches for real-world numbers)

- Sentinel-2 sits on the Pareto frontier between Pléiades and Landsat: open, frequent revisit, sufficient resolution to resolve settlement patterns.
- NIR consistently ranks high in gradient-based feature importance — a proxy for vegetation / agricultural productivity.
- Spatial interpolation surfaces clipped to FAO GAUL national polygons let policy-makers read RWI continuously across each country rather than at isolated sample points.

See `data/per_country_clipped_dashboard.png`, `data/continental_rwi_surfaces.png` and the per-country PNGs in `data/country_maps/`.

---

## 10. License & attribution

- Code: MIT (or update as you prefer)
- RWI: Chi G., Fang H., Chatterjee S., Blumenstock J. E. (2022). *Microestimates of wealth for all low- and middle-income countries.* PNAS.
- Sentinel-2: Copernicus / ESA — open.
- Landsat: USGS / NASA — open.
- Country boundaries: FAO GAUL.

---

## 11. Author

**Idakwo Victor Iko-ojo**
- Email: idakwovicks@gmail.com  •  idakwovicks@unimaid.edu.ng
- LinkedIn: <https://www.linkedin.com/in/victor-idakwo-8a838a12a>
- GitHub: <https://github.com/VictorIdakwo>  •  <https://github.com/IDAKWOVICTOR>
- Google Scholar: <https://scholar.google.com/citations?user=LGI28NYAAAAJ>