# penurunan-tanah-pantura

Analisis tren penurunan tanah dari data time-series InSAR, interpolasi IDW, dan peta proyeksi penurunan kumulatif 5/10/15 tahun ke depan.

## Struktur Proyek

```
penurunan-tanah-pantura/
├── .gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── insar_timeseries.csv
├── notebooks/
│   ├── tren_subsidensi.ipynb
├── outputs/
│   ├── subsidence_projection.png
├── src/
│   ├── interpolation_idw.py
│   ├── projection_map.py
│   ├── trend_regression.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/trend_regression.py
python src/projection_map.py
```

Notebook eksplorasi ada di `notebooks/tren_subsidensi.ipynb`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
