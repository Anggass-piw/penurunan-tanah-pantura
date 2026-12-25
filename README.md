# penurunan-tanah-pantura

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Bencana%20%26%20Kebencanaan-F97316?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Analisis tren penurunan tanah dari data time-series InSAR, interpolasi IDW, dan peta proyeksi penurunan kumulatif 5/10/15 tahun ke depan.

![Preview penurunan-tanah-pantura](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
