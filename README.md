<p align="center">
  <img src="./assets/banner.svg" alt="Puskesmas Jaka Kencana Banner" width="100%" />
</p>

# ðŸ©º Sistem Deteksi Dini Risiko Diabetes
**Implementasi Model Machine Learning (*Random Forest Classifier Pruned*) Berbasis Web Full-Stack**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Vue.js](https://img.shields.io/badge/Vue.js_3-4FC08D?style=for-the-badge&logo=vuedotjs&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

</div>

---

## ðŸ“Œ Deskripsi Proyek
Aplikasi web ini merupakan tahap *deployment* (Tugas Besar Part 3 â€” Mata Kuliah Machine Learning) untuk melakukan prediksi dini risiko penyakit diabetes berdasarkan 8 parameter klinis pasien. Sistem mengintegrasikan model **Random Forest Classifier (Pruned)** yang telah divalidasi dan mencapai kondisi **Goodfit** ke dalam arsitektur *client-server* modern menggunakan **FastAPI** sebagai *backend* dan **Vue.js + Tailwind CSS** sebagai *frontend*.

---

## âœ¨ Fitur Utama
* **Prediksi Real-Time:** Mengklasifikasikan kondisi pasien menjadi **Berisiko Diabetes** atau **Normal / Tidak Berisiko** beserta persentase probabilitasnya.
* **Feature Engineering Otomatis di Backend:** Menghitung indikator klinis tambahan (`High_Glucose`, `Obese_BMI`, dan `Glucose_per_Age`) serta melakukan *scaling* fitur secara otomatis sebelum diproses oleh model.
* **Simulasi Data Cepat (*Quick Sample*):** Dilengkapi tombol **Contoh Normal** dan **Contoh Berisiko** pada antarmuka web untuk mempermudah pengujian model secara instan.
* **Antarmuka Responsif:** Tampilan bersih dan ramah pengguna berbasis Vue.js 3 dan Tailwind CSS.

---

## ðŸ§  Spesifikasi Model Machine Learning
| Komponen | Keterangan |
| :--- | :--- |
| **Algoritma Utama** | Random Forest Classifier (*Pre-Pruning* & *Post-Pruning* `ccp_alpha`) |
| **Status Evaluasi** | **Goodfit** (*Train-Test Accuracy Gap* $\le$ 5%, *Test Accuracy* > 80%) |
| **Preprocessing** | Median Imputation, IQR Outlier Handling, & `StandardScaler` |
| **Fitur Input (8 Utama + 3 Klinis)** | `Pregnancies`, `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, `BMI`, `DiabetesPedigreeFunction`, `Age`, `High_Glucose`, `Obese_BMI`, `Glucose_per_Age` |
| **Artefak Model Tersimpan** | `backend/diabetes_model.pkl` & `backend/scaler.pkl` |

---

## ðŸ“‚ Struktur Direktori
```text
diabetes-prediction-app/
â”œâ”€â”€ backend/
â”‚   â”œâ”€â”€ diabetes_model.pkl     # Model Random Forest Classifier (Pruned) terlatih
â”‚   â”œâ”€â”€ scaler.pkl             # Objek StandardScaler dari tahap preprocessing
â”‚   â”œâ”€â”€ main.py                # REST API FastAPI & logika inferensi prediksi
â”‚   â””â”€â”€ requirements.txt       # Daftar dependensi Python
â”œâ”€â”€ frontend/
â”‚   â”œâ”€â”€ src/
â”‚   â”‚   â”œâ”€â”€ App.vue            # Komponen utama UI form & hasil analisis model
â”‚   â”‚   â”œâ”€â”€ main.js            # Entry point aplikasi Vue
â”‚   â”‚   â””â”€â”€ style.css          # Konfigurasi Tailwind CSS
â”‚   â”œâ”€â”€ index.html
â”‚   â”œâ”€â”€ package.json
â”‚   â””â”€â”€ vite.config.js
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```

---

## ðŸš€ Panduan Menjalankan Aplikasi Secara Lokal

### 1. Clone Repository
```bash
git clone [https://github.com/bagasaditya24/diabetes-prediction-app.git](https://github.com/bagasaditya24/diabetes-prediction-app.git)
cd diabetes-prediction-app
```

### 2. Jalankan Backend API (FastAPI)
Buka terminal pertama dan masuk ke direktori `backend`:
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
Server API akan berjalan di `http://127.0.0.1:8000` (dokumentasi interaktif Swagger tersedia di `http://127.0.0.1:8000/docs`).

### 3. Jalankan Frontend Web (Vue.js)
Buka terminal kedua dan masuk ke direktori `frontend`:
```bash
cd frontend
npm install
npm run dev
```
Buka browser dan akses alamat **`http://localhost:5173`**.

---

## ðŸ”Œ Dokumentasi Singkat API (`POST /predict`)

**Contoh Request Body (JSON):**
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

**Contoh Response (JSON):**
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

---

## ðŸ‘¨â€ðŸ’» Pengembang
* **Nama:** Bagas Aditya
* **NPM:** 202343501625
* **Kelas:** R7U â€” Teknik Informatika, Universitas Indraprasta PGRI (UNINDRA)

> **Catatan:** Aplikasi ini dibuat untuk keperluan akademik dan skrining awal berbasis Machine Learning, bukan sebagai pengganti diagnosis medis profesional.
