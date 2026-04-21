

## 🚀 Demo Aplikasi

🔗 **Link Deploy (Streamlit Cloud):**
(https://hipertensi-fitrahriyadi-e1e123032.streamlit.app/)

## 📌 Tujuan Penelitian

Menganalisis dan membandingkan kinerja beberapa algoritma Machine Learning dalam klasifikasi risiko hipertensi menggunakan data kesehatan pasien.

---

## 🤖 Algoritma yang Digunakan

* Random Forest
* Support Vector Machine (SVM)
* K-Nearest Neighbor (KNN)

🏆 Model terbaik: **Random Forest (split 80:20)** dengan akurasi tinggi.

---

## 📊 Fitur Dataset

Aplikasi menggunakan fitur berikut:

* Age
* Salt_Intake
* Stress_Score
* BP_History
* Sleep_Duration
* BMI
* Medication
* Family_History
* Exercise_Level
* Smoking_Status

---

## 📁 Struktur Folder

```
hipertensi-app/
│
├── app.py                  # Aplikasi Streamlit
├── requirements.txt       # Dependencies
├── model_deploy/          # Model hasil training
│   ├── model_*.pkl
│   ├── scaler_*.pkl
│   ├── encoders_*.pkl
│   └── metadata_*.json
└── notebook.ipynb         # Notebook training (Google Colab)
```

---

## ⚙️ Cara Menjalankan Secara Lokal

1. Clone repository:

```
git clone https://github.com/username/hipertensi-streamlit.git
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Jalankan aplikasi:

```
streamlit run app.py
```

---

## 📈 Hasil Model Terbaik

* Akurasi: 98.2%
* F1-Score: 98.2%
* Precision: 98.21%
* Recall: 98.2%

---

## 🎯 Fitur Aplikasi

* Input data pasien secara manual
* Pemilihan model Machine Learning
* Prediksi risiko hipertensi (Rendah, Sedang, Tinggi)
* Informasi performa model

---

## 👨‍💻 Pengembang

Nama: (Isi Nama Kamu)
Universitas: Universitas Halu Oleo

---

## 📌 Catatan

Aplikasi ini dibuat untuk keperluan penelitian dan edukasi, bukan untuk diagnosis medis resmi.
