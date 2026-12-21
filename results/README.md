# Historical reference results

`reference_metrics.csv` is transcribed programmatically from the saved output of the original academic notebook `AM_Trab3 (1).ipynb`, created December 17, 2026, and corresponds to the experiment discussed in the submitted report.

- Source: final common-test comparison cell; values stored at the three-decimal precision of its display.
- Neural nets: one run per architecture/window with 50 epochs and global seed 42.
- Baselines have no model fitting time; blank time values are intentional.
- These are historical observed results, not a newly executed benchmark. Model training times are environment-dependent.
- Figures in `figures/` are original notebook outputs from the same run. The 168-hour loss figure is from the correct final comparison cell.
- The later uploaded copy of the notebook could not be retrieved when this repository was prepared; the accessible copy's final metrics match the submitted report to rounding precision.
- New runs go under `runs/`. Prediction arrays and trained model weights from the original run are not available as complete archived artifacts here.
