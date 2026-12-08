---

### 3. Buat Repository di GitHub & Push Source Code
1. Buka [github.com](https://github.com) (login sebagai `bagasaditya24`), klik tombol **`+` $\rightarrow$ `New repository`**.
2. Isi **Repository name**: `diabetes-prediction-app`
3. Pilih **Public**, lalu klik **Create repository** (biarkan kosong, jangan centang README/gitignore karena sudah kita buat di lokal).
4. Di terminal folder utama **`C:\Users\UseR\Documents\ngoding\diabetes-prediction-app`**, jalankan perintah berikut secara berurutan:
   ```powershell
   git init
   git add .
   git commit -m "Tugas Besar Part 3: Diabetes Risk Prediction App (Vue + FastAPI + RF Model)"
   git branch -M main
   git remote add origin https://github.com/bagasaditya24/diabetes-prediction-app.git
   git push -u origin main