import streamlit as st
import pandas as pd
import joblib
import gdown
import os

# =========================
# DOWNLOAD MODEL
# =========================
if not os.path.exists("model.pkl"):
    url = "https://drive.google.com/uc?id=1Q3uuF56D_VGRE7tNG9NLydtNEBWZDUw5"
    gdown.download(url, "model.pkl", quiet=False)

# =========================
# LOAD MODEL
# =========================
model = joblib.load("model.pkl")

# 🔥 Ambil fitur asli model
feature_names = list(model.feature_names_in_)

st.title("Deteksi Potensi Fraud")
st.write("Masukkan data transaksi:")

# =========================
# INPUT USER
# =========================
step = st.number_input("step", min_value=0)
amount = st.number_input("amount", min_value=0.0)
oldbalanceOrg = st.number_input("oldbalanceOrg", min_value=0.0)
newbalanceOrig = st.number_input("newbalanceOrig", min_value=0.0)
oldbalanceDest = st.number_input("oldbalanceDest", min_value=0.0)
newbalanceDest = st.number_input("newbalanceDest", min_value=0.0)
isFlaggedFraud = st.selectbox("isFlaggedFraud", [0,1])

# =========================
# PREDIKSI
# =========================
if st.button("Prediksi"):

    # mapping sesuai model
    data_dict = {
        'step': step,
        'amount': amount,
        'oldbalanceOrg': oldbalanceOrg,
        'newbalanceOrig': newbalanceOrig,
        'oldbalanceDest': oldbalanceDest,
        'newbalanceDest': newbalanceDest,
        'isFlaggedFraud': isFlaggedFraud,
        'isFraud': 0
    }

    data = [[data_dict.get(col, 0) for col in feature_names]]
    df = pd.DataFrame(data, columns=feature_names)

    pred = model.predict(df)

    # =========================
    # RULE-BASED FRAUD
    # =========================
    # 🔥 kita tidak pakai jenis lagi
    if amount > 500000:
        status = "FRAUD"
    elif amount > 0:
        status = "BERPOTENSI FRAUD"
    else:
        status = "BUKAN FRAUD"

    # =========================
    # OUTPUT FINAL
    # =========================
    st.subheader("Status Fraud")

    if status == "FRAUD":
        st.error("🚨 FRAUD")
    elif status == "BERPOTENSI FRAUD":
        st.warning("⚠️ BERPOTENSI FRAUD")
    else:
        st.success("✅ AMAN")