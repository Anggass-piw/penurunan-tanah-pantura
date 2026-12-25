"""Peta proyeksi penurunan tanah 2030 dan 2040."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from trend_regression import trend_table
from interpolation_idw import idw

ROOT = Path(__file__).resolve().parents[1]


def project_map(years_ahead=(5, 10, 15), out=ROOT / "outputs/subsidence_projection.png"):
    out.parent.mkdir(exist_ok=True)
    t = trend_table(pd.read_csv(ROOT / "data/insar_timeseries.csv"))
    gx = np.linspace(t["lon"].min(), t["lon"].max(), 60)
    gy = np.linspace(t["lat"].min(), t["lat"].max(), 60)
    base = idw(t["lon"], t["lat"], t["rate_mm_per_year"], gx, gy)
    fig, axes = plt.subplots(1, len(years_ahead) + 1, figsize=(16, 4))
    for ax, yr, field in zip(axes, (0,) + tuple(years_ahead), (base,) + tuple(base * y for y in years_ahead)):
        im = ax.imshow(field, origin="lower", cmap="inferno_r",
                       extent=[gx.min(), gx.max(), gy.min(), gy.max()], aspect="auto")
        ax.set_title("Laju (mm/tahun)" if yr == 0 else f"Proyeksi {2025 + yr} (mm)")
        ax.scatter(t["lon"], t["lat"], s=8, c="cyan", edgecolor="black", linewidth=0.3)
        plt.colorbar(im, ax=ax, fraction=0.046)
    fig.suptitle("Penurunan Tanah Pantura - Laju dan Proyeksi Kumulatif")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, t


if __name__ == "__main__":
    out, t = project_map()
    print("peta proyeksi:", out)
    print("titik dengan subsidensi > 50 mm/tahun:", int((t["rate_mm_per_year"].abs() > 50).sum()))
