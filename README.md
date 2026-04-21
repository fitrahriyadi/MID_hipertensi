

## 🚀 Demo Aplikasi

🔗 **Link Deploy (Streamlit Cloud):**
(https://hipertensi-fitrahriyadi-e1e123032.streamlit.app/)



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

## 📁 Struktur Folder Aplikasi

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


