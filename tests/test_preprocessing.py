"""Exercise the actual notebook preprocessing and alignment cells offline.

Synthetic data are used here. No network calls or TensorFlow training.
"""
import json
import unittest
from pathlib import Path
from contextlib import redirect_stdout
import io

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score


ROOT = Path(__file__).resolve().parents[1]
NB = json.loads((ROOT / "bike_sharing_forecasting.ipynb").read_text(encoding="utf-8"))
CELLS = {cell["id"]: cell for cell in NB["cells"]}


def run_cells(scope, indices):
    # Explicit whitelist of pure preprocessing/evaluation cells, not training or download.
    allowed = {7, 12, 29, 30, 32, 33, 34, 35, 36, 64, 65, 66, 67, 79, 80}
    with redirect_stdout(io.StringIO()):
        for i in indices:
            if i not in allowed:
                raise ValueError("Only reviewed preprocessing cells are allowed")
            key = f"orig-{i:03d}"
            exec(compile("".join(CELLS[key]["source"]), key, "exec"), scope)


class TestNotebookPreprocessing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Same grid as the dataset. The test gaps were deliberately selected
        # to leave 1,902 complete 168-hour windows, including a boundary gap.
        grid = pd.date_range("2011-01-01", "2012-12-31 23:00", freq="h")
        n = len(grid)
        test_start = int(n * .85)
        missing = [55, 260, 500] + [test_start + k for k in (200, 600, 1000, 1400, 2578)]
        data = pd.DataFrame({
            "dteday": grid.strftime("%Y-%m-%d"),
            "hr": grid.hour,
            "cnt": np.arange(n, dtype=float) + 1,
        }).drop(index=missing).reset_index(drop=True)
        cls.scope = dict(np=np, pd=pd, MinMaxScaler=MinMaxScaler, dados=data,
                         mean_squared_error=mean_squared_error,
                         mean_absolute_error=mean_absolute_error,
                         r2_score=r2_score)
        run_cells(cls.scope, [7, 12, 29, 30, 32, 33, 34, 35, 36, 64, 65, 66, 67])

    def test_train_only_scaler(self):
        g = self.scope
        expected = np.nanmax(g["treino"])
        self.assertEqual(g["scaler"].data_max_[0], expected)
        self.assertGreater(np.nanmax(g["serie_norm"][g["fim_validacao"]:]), 1)

    def test_chronological_windows_and_missing_values(self):
        g = self.scope
        for w, x_key, y_key, dates_key in (
            (24, "X_test", "y_test", "datas_teste"),
            (168, "X_teste_168", "Y_teste_168", "datas_teste_168"),
        ):
            x, y, dates = g[x_key], g[y_key], g[dates_key]
            self.assertEqual(x.shape[1:], (w, 1))
            self.assertFalse(np.isnan(x).any())
            self.assertFalse(np.isnan(y).any())
            positions = g["datas"].get_indexer(dates)
            self.assertTrue((positions >= g["fim_validacao"]).all())
            np.testing.assert_allclose(
                x[:, -1, 0], g["serie_norm"][positions - 1, 0], rtol=1e-6
            )
            np.testing.assert_allclose(
                x[:, 0, 0], g["serie_norm"][positions - w, 0], rtol=1e-6
            )
            np.testing.assert_allclose(
                y[:, 0], g["serie_norm"][positions, 0], rtol=1e-6
            )

    def test_common_index_baselines_and_metrics(self):
        g = self.scope.copy()
        # Oracle predictions are synthetic placeholders, not trained model results.
        for model in ("rnn", "lstm", "gru"):
            g[f"predicoes_{model}"] = g["scaler"].inverse_transform(g["y_teste"])
            g[f"predicoes_{model}_168"] = g["scaler"].inverse_transform(g["Y_teste_168"])
        run_cells(g, [79, 80])
        df = g["df"]
        self.assertEqual(len(df), 1902)
        expected = pd.DatetimeIndex(g["datas_teste"]).intersection(
            pd.DatetimeIndex(g["datas_teste_168"])
        )
        self.assertEqual(list(df.index), list(expected))
        for column, lag in (("Hora anterior", 1), ("Sazonal 24h", 24), ("Sazonal 168h", 168)):
            np.testing.assert_allclose(df[column], g["dados"]["cnt"].shift(lag).loc[df.index])
        self.assertEqual(len(g["resultados"]), 9)
        self.assertLess(g["resultados"].set_index("Modelo").loc["LSTM 24h", "RMSE"], 1e-2)


if __name__ == "__main__":
    unittest.main()
