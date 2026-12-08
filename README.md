
<p align="center">
  <img src="./assets/banner.svg" alt="Puskesmas Jaka Kencana Banner" width="100%" />
</p>

<h1 align="center">Sistem Deteksi Dini Risiko Diabetes</h1>

<p align="center">
  <strong>Machine Learning Deployment — Random Forest Classifier (Pruned)</strong>
  <br />
  Sistem prediksi risiko diabetes berbasis web dengan integrasi FastAPI dan Vue.js 3.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Vue.js-3-4FC08D?style=for-the-badge&logo=vuedotjs&logoColor=white" alt="Vue.js" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white" alt="Tailwind CSS" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="Scikit-Learn" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Project-Healthcare-10B981?style=flat-square" alt="Healthcare" />
  <img src="https://img.shields.io/badge/Model-Random%20Forest-0F766E?style=flat-square" alt="Random Forest" />
  <img src="https://img.shields.io/badge/Status-Academic%20Project-64748B?style=flat-square" alt="Academic Project" />
</p>

---

## 📌 Tentang Proyek

**Sistem Deteksi Dini Risiko Diabetes** merupakan aplikasi berbasis web yang dikembangkan sebagai tahap deployment (Tugas Besar Part 3 — Mata Kuliah Machine Learning).

Aplikasi ini bertujuan untuk melakukan prediksi dini risiko penyakit diabetes berdasarkan **8 parameter klinis pasien** menggunakan algoritma **Random Forest Classifier (Pruned)**.

Model Machine Learning yang telah melalui proses preprocessing dan evaluasi diintegrasikan ke dalam arsitektur client-server modern dengan teknologi:

- **Backend:** FastAPI sebagai REST API untuk menjalankan proses inferensi model.
- **Frontend:** Vue.js 3 sebagai framework antarmuka pengguna.
- **Styling:** Tailwind CSS untuk membangun tampilan responsif dan modern.
- **Machine Learning:** Scikit-Learn untuk pengembangan dan implementasi model prediksi.

---

## ✨ Fitur Utama

| Fitur | Deskripsi |
|---|---|
| 🔍 Prediksi Real-Time | Mengklasifikasikan hasil menjadi Berisiko Diabetes atau Normal / Tidak Berisiko beserta probabilitasnya. |
| 🧠 Feature Engineering | Menghitung indikator klinis tambahan seperti `High_Glucose`, `Obese_BMI`, dan `Glucose_per_Age` secara otomatis di backend. |
| ⚡ Quick Sample | Menyediakan data simulasi Contoh Normal dan Contoh Berisiko untuk pengujian model secara instan. |
| 📊 Analisis Klinis | Menampilkan indikator glukosa tinggi dan kategori obesitas berdasarkan BMI. |
| 📱 Responsive Interface | Antarmuka modern berbasis Vue.js 3 dan Tailwind CSS yang dapat digunakan pada berbagai ukuran layar. |

---

## 🧠 Spesifikasi Model Machine Learning

Model utama yang digunakan dalam aplikasi ini adalah Random Forest Classifier dengan pendekatan pruning untuk mengoptimalkan kompleksitas model.

| Komponen | Keterangan |
|---|---|
| Algoritma | Random Forest Classifier |
| Optimasi Model | Pre-Pruning dan Post-Pruning (`ccp_alpha`) |
| Status Evaluasi | Goodfit |
| Kriteria Evaluasi | Train-Test Accuracy Gap ≤ 5% dan Test Accuracy > 80% |
| Preprocessing | Median Imputation, IQR Outlier Handling, dan StandardScaler |
| Jumlah Fitur | 8 fitur utama + 3 fitur klinis tambahan |
| Artefak Model | `diabetes_model.pkl` dan `scaler.pkl` |

### Parameter Input Model

**8 Fitur Utama:**

1. `Pregnancies`
2. `Glucose`
3. `BloodPressure`
4. `SkinThickness`
5. `Insulin`
6. `BMI`
7. `DiabetesPedigreeFunction`
8. `Age`

**3 Fitur Klinis Tambahan:**

1. `High_Glucose`
2. `Obese_BMI`
3. `Glucose_per_Age`

---

## 📂 Struktur Direktori

```text
diabetes-prediction-app/
│
├── backend/
│   ├── diabetes_model.pkl
│   ├── scaler.pkl
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.vue
│   │   ├── main.js
│   │   └── style.css
│   │
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── assets/
│   └── banner.svg
│
├── .gitignore
└── README.md
```

---

## 🚀 Instalasi dan Menjalankan Aplikasi

Ikuti langkah berikut untuk menjalankan aplikasi secara lokal.

### 1. Clone Repository

```bash
git clone https://github.com/bagasaditya24/diabetes-prediction-app.git

cd diabetes-prediction-app
```

### 2. Menjalankan Backend (FastAPI)

Buka terminal pertama:

```bash
cd backend

pip install -r requirements.txt

uvicorn main:app --reload --port 8000
```

Backend API akan berjalan pada:

- API: http://127.0.0.1:8000
- Swagger Documentation: http://127.0.0.1:8000/docs

### 3. Menjalankan Frontend (Vue.js 3)

Buka terminal kedua:

```bash
cd frontend

npm install

npm run dev
```

Buka browser dan akses:

http://localhost:5173

---

## 🔌 Dokumentasi API

Aplikasi menyediakan endpoint untuk melakukan prediksi risiko diabetes.

### Endpoint

| Method | Endpoint | Deskripsi |
|---|---|---|
| POST | `/predict` | Melakukan prediksi risiko diabetes berdasarkan parameter klinis pasien. |

### Request Body

Contoh data yang dikirimkan ke API:

```json
{
  "pregnancies": 4,
  "glucose": 168,
  "blood_pressure": 84,
  "skin_thickness": 36,
  "insulin": 185,
  "bmi": 35.8,
  "pedigree": 0.78,
  "age": 52
}
```

### Response

Contoh hasil respons dari API:

```json
{
  "prediction": 1,
  "label": "Berisiko Diabetes",
  "probability": 84.5,
  "clinical_flags": {
    "high_glucose": true,
    "obese_bmi": true
  }
}
```

**Keterangan:**

| Parameter | Keterangan |
|---|---|
| `prediction` | Hasil klasifikasi model (1 = Berisiko, 0 = Normal). |
| `label` | Label hasil prediksi. |
| `probability` | Persentase probabilitas hasil prediksi dari model. |
| `high_glucose` | Indikator glukosa tinggi. |
| `obese_bmi` | Indikator kategori obesitas berdasarkan BMI. |

---

## 👨‍💻 Pengembang

<p align="center">
  <strong>Bagas Aditya</strong>
  <br />
  Teknik Informatika — Universitas Indraprasta PGRI (UNINDRA)
  <br />
  Kelas R7U
  <br />
  NPM: 202343501625
</p>

<p align="center">
  <a href="https://github.com/bagasaditya24">
    <img src="https://img.shields.io/badge/GitHub-Bagas%20Aditya-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Profile" />
  </a>
</p>

---

<p align="center">
  <strong>🏥 Puskesmas Jaka Kencana</strong>
  <br />
  <sub>Digital Healthcare • Machine Learning • Early Risk Detection</sub>
</p>

<p align="center">
  <sub>
    Catatan: Aplikasi ini dikembangkan untuk keperluan akademik dan skrining awal berbasis Machine Learning. Hasil prediksi bukan merupakan diagnosis medis dan tidak menggantikan pemeriksaan maupun konsultasi dengan tenaga medis profesional.
  </sub>
</p>
