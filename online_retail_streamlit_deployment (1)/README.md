# Online Retail II — Retail Intelligence Dashboard

Dashboard Streamlit tujuh halaman untuk Final Project Data Mining & Visualisasi. Aplikasi ini mempertahankan struktur analisis proyek Online Retail II dan membaca hasil preprocessing/modeling dari notebook, bukan membuat data sintetis.

## Halaman

1. **Executive Dashboard** — KPI, tren bulanan, produk dan negara teratas, serta insight ringkas.
2. **Sales & Revenue Analysis** — tren harian/bulanan/kuartalan, pola jam transaksi, distribusi nilai invoice, dan perbandingan dua rentang tanggal yang dipilih secara independen.
3. **Product & Country Analysis** — ranking produk, pencarian produk global/lokal, konsentrasi revenue, performa negara, audit StockCode, dan panel tambahan Apriori.
4. **Customer Analytics & RFM** — distribusi Recency/Frequency/Monetary, segmentasi pelanggan, kontribusi Monetary, dan customer explorer.
5. **K-Means Clustering** — pemilihan fitur dan K, evaluasi Elbow/Silhouette, PCA 2D, profil cluster, dan pemilihan titik grafik untuk melihat detail pelanggan.
6. **Hierarchical Clustering** — linkage, distance metric yang valid, K, dendrogram, PCA/feature-pair, profil cluster, dan detail pelanggan.
7. **Model Comparison & Business Insights** — evaluasi kedua model pada sampel pelanggan yang sama, perbandingan ukuran/profil cluster, pemilihan model sumber rekomendasi, dan rekomendasi yang diturunkan dari profil aktual model tersebut.

## Filter dan interaksi

- Filter tanggal dan negara global berlaku untuk analisis transaksi dan produk.
- Pencarian produk global berlaku pada halaman Product & Country Analysis.
- Metrik global Revenue/Quantity menjadi pilihan awal metrik pada halaman terkait; kontrol lokal tetap dapat diubah.
- Periode A dan B pada Sales & Revenue dipilih terpisah, tidak dipaksakan sama durasi.
- Grafik Plotly tertentu mendukung point selection. Detail titik terpilih ditampilkan sebagai tabel.
- Tabel yang relevan dapat diunduh sebagai CSV.
- RFM dan clustering menggunakan seluruh periode historis agar segmentasi pelanggan tidak berubah hanya karena filter tanggal tampilan. RFM hanya menggunakan Customer ID valid.

## Warna

- Deep Navy `#172A46`
- Royal Blue `#315B8A`
- Gold `#C49A45`
- Sand `#D8C8A8`
- Ivory `#F8F5EF`
- Slate Gray `#64748B`

## File data yang dibutuhkan

Letakkan file berikut satu folder dengan `app.py`:

- `monthly_summary.csv`
- `product_summary.csv`
- `country_summary.csv`
- `rfm_customer_segments.csv`
- `invoice_summary.csv.gz`
- `product_sales_daily.csv.gz`

File pendukung/opsional:

- `stockcode_summary.csv`
- `stockcode_audit.csv`
- `cluster_profile.csv`
- `kmeans_model_selection.csv`
- `kmeans_model_evaluation.csv`
- `association_rules.csv`
- `frequent_itemsets.csv`
- `apriori_model_evaluation.csv`

Dua file granular disimpan dalam gzip agar lebih kecil untuk repository dan lebih cepat diunduh. `pandas.read_csv` membaca `.csv.gz` secara otomatis.

**Penting:** CSV granular wajib untuk memastikan filter tanggal/negara dan analisis produk bekerja penuh. Aplikasi akan menolak start jika file utama/granular hilang atau kosong, alih-alih menampilkan KPI parsial yang dapat menyesatkan.

## Menjalankan lokal

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Menyiapkan data dari notebook

Jalankan notebook `Online_Retail_II_Final_Revisi_Diperbaiki.ipynb` secara berurutan sampai ekspor deployment selesai. Notebook menghasilkan seluruh CSV/CSV.GZ yang diperlukan. Untuk panel Apriori, jalankan juga sel instalasi `mlxtend`, Apriori, dan ekspor aturan asosiasi; aplikasi akan menampilkan pesan jika file aturan belum berisi hasil.

## Metodologi dan batasan komputasi

- Transaksi tanpa Customer ID tetap masuk analisis penjualan, produk, negara, dan basket jika memenuhi syarat pembelian.
- RFM hanya memakai transaksi produk dengan Customer ID valid.
- Monetary adalah nilai pembelian historis, bukan prediksi CLV probabilistik.
- Hierarchical Clustering dibatasi pada sampel deterministik maksimal 3.000 pelanggan karena kebutuhan memori/waktu linkage meningkat kuadratik.
- Perbandingan K-Means dan Hierarchical memakai sampel pelanggan yang sama, fitur yang sama, dan nilai K yang sama.
- Metrik yang tidak terdefinisi (NaN) tidak dihitung sebagai kemenangan dalam rekomendasi model.
- Rekomendasi bisnis selalu menggunakan profil model yang dipilih pengguna atau model yang unggul pada mayoritas metrik valid. Jika tidak ada pemenang mayoritas, kondisi tersebut dinyatakan secara eksplisit.

## Deployment

Pertahankan main file path yang sudah digunakan oleh Streamlit Community Cloud: `online_retail_streamlit/app.py`. Perubahan di workspace lokal belum mengubah deployment; commit source dan file data ke repository yang sama untuk memicu redeployment.
