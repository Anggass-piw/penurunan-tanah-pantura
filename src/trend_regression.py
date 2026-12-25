"""Regresi tren subsidensi (mm/tahun) per titik InSAR."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def fit_linear(years, displacement_mm):
    """Kembalikan kemiringan (mm/tahun), intersep, R^2, dan RMSE."""
    x = np.asarray(years, dtype=float); y = np.asarray(displacement_mm, dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    pred = slope * x + intercept
    ss_res = float(np.sum((y - pred) ** 2)); ss_tot = float(np.sum((y - y.mean()) ** 2))
    return {"rate_mm_per_year": float(slope), "intercept": float(intercept),
            "r2": float(1 - ss_res / ss_tot) if ss_tot > 0 else 1.0,
            "rmse_mm": float(np.sqrt(ss_res / len(y)))}


def trend_table(df):
    rows = []
    for point_id, g in df.groupby("point_id"):
        g = g.sort_values("date")
        t = (pd.to_datetime(g["date"]) - pd.to_datetime(g["date"].min())).dt.days / 365.25
        res = fit_linear(t, g["displacement_mm"])
        rows.append({"point_id": point_id, "lat": g["lat"].iloc[0], "lon": g["lon"].iloc[0],
                     "rate_mm_per_year": round(res["rate_mm_per_year"], 2),
                     "r2": round(res["r2"], 3), "rmse_mm": round(res["rmse_mm"], 2)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    df = pd.read_csv(ROOT / "data/insar_timeseries.csv")
    t = trend_table(df)
    print(t.sort_values("rate_mm_per_year").head(10).to_string(index=False))
