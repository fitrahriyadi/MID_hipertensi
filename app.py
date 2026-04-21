import streamlit as st
import joblib
import pandas as pd
import os
import json

# =========================
# CONFIG
# =========================
st.set_page_config(
    page_title="Prediksi Hipertensi",
    page_icon="🩺",
    layout="wide"
)

# =========================
# MODEL OPTIONS
# =========================
MODEL_OPTIONS = {
    "🏆 Random Forest 80:20 (TERBAIK)": "Random_Forest_80-20",
    "Random Forest 70:30": "Random_Forest_70-30",
    "Random Forest 90:10": "Random_Forest_90-10",
    "SVM 80:20": "SVM_80-20",
    "SVM 70:30": "SVM_70-30",
    "SVM 90:10": "SVM_90-10",
    "KNN 80:20": "KNN_80-20",
    "KNN 70:30": "KNN_70-30",
    "KNN 90:10": "KNN_90-10"
}

# =========================
# LOAD ARTIFACT
# =========================
def load_artifacts(model_key):
    folder = "model_deploy"
    model, scaler, encoders, metadata = None, None, None, None

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if model_key in file:
            if file.startswith("model"):
                model = joblib.load(path)
            elif file.startswith("scaler"):
                scaler = joblib.load(path)
            elif file.startswith("encoders"):
                encoders = joblib.load(path)
            elif file.startswith("metadata"):
                with open(path) as f:
                    metadata = json.load(f)

    return model, scaler, encoders, metadata

# =========================
# SIDEBAR
# =========================
st.sidebar.title("🤖 Pengaturan Model")

model_choice = st.sidebar.selectbox(
    "Pilih Model",
    list(MODEL_OPTIONS.keys())
)

model_key = MODEL_OPTIONS[model_choice]
model, scaler, encoders, metadata = load_artifacts(model_key)

if model is None:
    st.error("❌ Model tidak ditemukan")
    st.stop()

# =========================
# INFO MODEL
# =========================
st.sidebar.markdown("### 📊 Informasi Model")
st.sidebar.metric("Akurasi", f"{metadata['akurasi_test']*100:.2f}%")
st.sidebar.metric("F1 Score", f"{metadata['f1_score']}%")
st.sidebar.write("Precision:", metadata["presisi"])
st.sidebar.write("Recall:", metadata["recall"])

# =========================
# MAIN UI
# =========================
st.title("🩺 Prediksi Risiko Hipertensi")
st.markdown("Masukkan data pasien untuk memprediksi risiko hipertensi.")

st.success("🏆 Model terbaik: Random Forest 80:20")

# =========================
# INPUT MANUAL
# =========================
st.subheader("📋 Input Data Pasien")

features = metadata["fitur"]
input_dict = {}

col1, col2 = st.columns(2)

for i, col in enumerate(features):
    target_col = col1 if i % 2 == 0 else col2

    with target_col:
        matched_encoder = None
        for enc_name, enc in encoders.items():
            if col.lower() in enc_name.lower():
                matched_encoder = enc
                break

        if matched_encoder:
            input_dict[col] = st.selectbox(col, matched_encoder.classes_)
        else:
            input_dict[col] = st.number_input(col, value=0.0)

# =========================
# PREPROCESS
# =========================
df_input = pd.DataFrame([input_dict])

# 🔥 ENCODING AMAN
for enc_name, encoder in encoders.items():
    if hasattr(encoder, "classes_"):
        classes = list(encoder.classes_)

        for col in df_input.columns:
            value = df_input[col].iloc[0]

            if isinstance(value, str) and value in classes:
                df_input[col] = encoder.transform(df_input[col])
                break

# pastikan urutan sama
df_input = df_input[features]

# scaling
df_scaled = scaler.transform(df_input)

# =========================
# PREDIKSI
# =========================
st.divider()

if st.button("🔍 Prediksi"):
    result = model.predict(df_scaled)

    st.subheader("📊 Hasil Prediksi")

    label_map = metadata["kelas_target"]
    hasil = label_map[str(result[0])]

    if hasil == "Tinggi":
        st.error(f"⚠️ Risiko: {hasil}")
    elif hasil == "Sedang":
        st.warning(f"⚠️ Risiko: {hasil}")
    else:
        st.success(f"✅ Risiko: {hasil}")

    st.info(f"Model digunakan: {model_choice}")