# Bike Sharing Analysis Dashboard

## Project Structure

```bash
submission/
│
├── dashboard/
│   ├── main_data.csv
│   └── dashboard.py
│
├── data/
│   ├── day.csv
│   └── hour.csv
│
├── notebook.ipynb
├── requirements.txt
└── README.md
```

---

# Setup Environment

## Setup Environment - Anaconda
```bash
conda create --name bike-sharing python=3.9
conda activate bike-sharing
pip install -r requirements.txt
```

---

## Setup Environment - Shell/Terminal
```bash
mkdir proyek_analisis_data
cd proyek_analisis_data
pipenv install
pipenv shell
pip install -r requirements.txt
```

---

# Run Streamlit Dashboard

Masuk ke folder dashboard:

```bash
cd dashboard
```

Jalankan dashboard:

```bash
streamlit run dashboard.py
```

Akses melalui browser:

```bash
http://localhost:8501
```

---

# Analysis Highlights

Dashboard menampilkan insight dari hasil analisis berikut:

- **Seasonal Demand Analysis**  
  Pengaruh musim terhadap permintaan penyewaan sepeda.

- **Weather Impact Analysis**  
  Pengaruh kondisi cuaca terhadap jumlah penyewaan.

- **Demand Pattern Exploration**  
  Pola permintaan berdasarkan jenis hari dan jam operasional.

- **Manual Demand Clustering**  
  Segmentasi permintaan rendah, sedang, dan tinggi.

- **Interactive Visualization Dashboard**  
  Visualisasi interaktif untuk menyampaikan insight dan kesimpulan analisis.

---

# Requirements
Library utama yang digunakan:

- pandas  
- numpy  
- matplotlib  
- seaborn  
- streamlit  

Dependensi lengkap tersedia di:

```bash
requirements.txt
```