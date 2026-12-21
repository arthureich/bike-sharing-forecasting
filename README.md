# Bike Sharing Demand Forecasting

A comparative time-series forecasting study of simple RNN, LSTM and GRU for hourly bicycle rental demand. The project examines whether a longer historical window improves one-hour-ahead prediction, using daily and weekly demand patterns and three naive forecasting baselines.

**Authors:** Arthur Augusto Eich and Heloisa Aparecida Alves  
**Affiliation:** Graduate Program in Computing (PPGComp), UNIOESTE, 2026.

## Key finding

In the original academic experiment, **LSTM with a 24-hour lookback achieved the lowest RMSE (52.929 rentals)**, reducing RMSE by approximately **49.3%** versus the best baseline (weekly seasonal naive). A longer window improved the simple RNN and GRU but did not improve LSTM; it increased training time for every neural architecture.

![Comparison of RMSE for 24- and 168-hour lookback windows](figures/rmse_by_window.png)

## Dataset and experimental design

- **Source:** [UCI Bike Sharing](https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset), Capital Bikeshare, 2011–2012.
- 17,379 original hourly rows; regularizing the timestamp index reveals 165 missing hours.
- Target: `cnt`, using only its real historical values. `casual` and `registered` are not model inputs.
- Chronological 70% / 15% / 15% split; Min-Max scaling fitted on training observations only.
- 24- and 168-hour windows; one-step-ahead rolling forecasts with prior actual observations available.
- Windows with missing inputs or targets are discarded, not imputed. Interpolation is limited to training-set statistical analysis.
- Three simple baselines: previous hour, same hour yesterday, and same hour last week.
- Simple RNN / LSTM / GRU: 50 recurrent units, one linear output, Adam, MSE loss, 50 epochs, batch size 32, no shuffle, global seed 42.
- Final evaluation aligns all models on a common set of **1,902 valid test timestamps**.

| Split | Hours | Valid windows (24 h) | Valid windows (168 h) |
|---|---:|---:|---:|
| Training | 12,280 | 10,551 | 7,306 |
| Validation | 2,632 | 2,632 | 2,632 |
| Test | 2,632 | 2,474 | 1,902 |

## Historical results

The table uses the stored output of the academic experiment, not a re-training performed for this repository. RMSE and MAE are in units of bicycle rentals. Training time is measured in the original Colab session.

| Model | RMSE | MAE | R² | Training (s) |
|---|---:|---:|---:|---:|
| **LSTM (24 h)** | **52.929** | **35.264** | **0.943** | 253.114 |
| GRU (168 h) | 53.935 | 36.422 | 0.941 | 1,516.178 |
| Simple RNN (168 h) | 54.899 | 38.030 | 0.939 | 409.546 |
| LSTM (168 h) | 55.023 | 36.801 | 0.939 | 931.387 |
| GRU (24 h) | 57.094 | 37.561 | 0.934 | 328.469 |
| Simple RNN (24 h) | 61.086 | 41.005 | 0.924 | 135.859 |
| Seasonal weekly | 104.368 | 60.309 | 0.779 | — |
| Previous hour | 131.953 | 86.947 | 0.647 | — |
| Seasonal daily | 135.630 | 82.049 | 0.627 | — |

Full results, including MSE and parameter counts: [reference_metrics.csv](results/reference_metrics.csv).

![Actual demand and forecasts on the first 168 common test timestamps](figures/forecast_24h.png)

## Reproduce

From the repository root, with Python 3.11 or 3.12:

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell instead:
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

Open `bike_sharing_forecasting.ipynb` and run all cells. The data cell downloads `hour.csv` from UCI if needed. An offline copy of the file can be placed under `data/`. The notebook is also suitable for Colab (with access to the notebook and the dataset URL). The suggested dependency ranges are not an exact lockfile for the original Colab run, whose package versions were not recorded.

A full run trains six networks sequentially and may take substantial time, particularly on a CPU. A quick execution check can set environment variable `BIKE_EPOCHS=1` before opening Jupyter; this is **not** the reference experiment. New metrics, predictions and run metadata are exported to `runs/`.

Run the lightweight offline preprocessing/alignment tests (synthetic inputs; no neural network training):

```bash
python -m unittest discover -s tests -v
```

## Repository layout

```text
bike_sharing_forecasting.ipynb  # Academic workflow, organized and sanitized
requirements.txt               # Suggested dependency ranges
data/README.md                  # Dataset acquisition and attribution
results/reference_metrics.csv   # Historical comparison
figures/                        # Selected historical charts
tests/                          # Offline data-window and alignment tests
RELEASE_CHECKLIST.md             # Publication and versioning notes
```

## Interpretation and limitations

The study compares fixed model configurations; it does not establish a universally superior architecture. Longer windows also reduce the number of training examples. The test set contains only timestamps with complete valid windows for all models. This is a rolling one-hour-ahead setting, not an autonomous week-ahead forecast or a production deployment. Other limitations include a single training run per configuration, absence of hyperparameter search, univariate inputs, potential variation across hardware/software, and a baseline set limited to simple naive methods. Future work could include calendar/weather covariates, repeated runs, rolling-origin model selection and stronger statistical baselines.

## Authors and attribution

Academic work developed collaboratively by **Arthur Augusto Eich and Heloisa Aparecida Alves**, for Machine Learning coursework in the Graduate Program in Computing (PPGComp), UNIOESTE, 2026. The portfolio edition preserves shared authorship and documents technical preparation separately; individual contributions are not attributed without agreement.

Dataset citation: Fanaee-T, H. (2013). *Bike Sharing* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5W894. UCI lists the dataset under CC BY 4.0.

This academic collaboration has no code-distribution license assigned in this package. Keep the repository private until the coauthor and any relevant course-material permissions are confirmed. Do not assume that the dataset license covers the notebook or report.
