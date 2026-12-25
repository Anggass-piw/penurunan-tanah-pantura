"""Interpolasi IDW (Inverse Distance Weighting) untuk peta laju subsidensi."""
import numpy as np


def idw(x, y, values, grid_x, grid_y, power=2.0, eps=1e-6):
    gx, gy = np.meshgrid(grid_x, grid_y)
    out = np.zeros_like(gx, dtype=float)
    wsum = np.zeros_like(gx, dtype=float)
    for xi, yi, vi in zip(x, y, values):
        d = np.sqrt((gx - xi) ** 2 + (gy - yi) ** 2) + eps
        w = 1.0 / d ** power
        out += w * vi
        wsum += w
    return out / wsum


if __name__ == "__main__":
    import pandas as pd
    from pathlib import Path
    from trend_regression import trend_table
    root = Path(__file__).resolve().parents[1]
    t = trend_table(pd.read_csv(root / "data/insar_timeseries.csv"))
    grid = np.linspace(0, 1, 30)
    z = idw(t["lon"], t["lat"], t["rate_mm_per_year"], grid, grid)
    print("grid IDW:", z.shape, "| laju min/max (mm/tahun):", round(z.min(), 1), round(z.max(), 1))
