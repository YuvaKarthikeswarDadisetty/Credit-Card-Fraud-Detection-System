# ==========================================
# FINAL PRODUCTION-LEVEL FRAUD DASHBOARD 🔥
# ==========================================

import streamlit as st
import pandas as pd
import joblib
import time

from src.auth import login
from src.history import save_transaction, load_history
from src.analytics import show_analytics

# ===============================
# CONFIG
# ===============================
st.set_page_config(page_title="Fraud Detection System", layout="wide")

# ===============================
# LOGIN
# ===============================
if not login():
    st.warning("🔐 Please login to continue")
    st.stop()

# ===============================
# LOAD MODEL & DATA
# ===============================
@st.cache_resource
def load_model():
    return joblib.load("models/fraud_model.pkl")

@st.cache_data
def load_data():
    return pd.read_csv("data/creditcard.csv")

model = load_model()
df_sample = load_data()

feature_columns = [f"V{i}" for i in range(1, 29)] + ["Amount"]

# ===============================
# SIDEBAR
# ===============================
menu = st.sidebar.radio("📌 Navigation", [
    "🏠 Dashboard",
    "💳 Predict",
    "📂 Upload CSV",
    "📜 History",
    "📊 Analytics",
    "📡 Live Stream"
])

# ===============================
# DASHBOARD
# ===============================
if menu == "🏠 Dashboard":
    st.title("🏦 Fraud Monitoring Dashboard")

    history = load_history()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Transactions", len(history))
    col2.metric("Fraud Alerts", len(history[history["Result"] == "Fraud"]))
    col3.metric("Safe Transactions", len(history[history["Result"] == "Safe"]))

# ===============================
# SINGLE PREDICTION
# ===============================
elif menu == "💳 Predict":
    st.title("💳 Real-Time Fraud Detection")

    amount = st.number_input("Transaction Amount", 0.0, 100000.0, 100.0)

    if st.button("🔍 Analyze Transaction"):

        sample = df_sample.sample(1).drop(["Class", "Time"], axis=1)
        sample["Amount"] = amount
        sample = sample[feature_columns]

        pred = model.predict(sample)[0]
        prob = model.predict_proba(sample)[0][1]

        score = round(prob * 100, 2)

        st.progress(score / 100)
        st.metric("Fraud Probability (%)", f"{score}%")

        if score > 80:
            st.error("🚨 HIGH RISK FRAUD")
            result = "Fraud"
        elif score > 50:
            st.warning("⚠️ Suspicious Transaction")
            result = "Fraud"
        else:
            st.success("✅ Safe Transaction")
            result = "Safe"

        save_transaction(amount, result)

# ===============================
# CSV UPLOAD (FAST + CHUNK)
# ===============================
elif menu == "📂 Upload CSV":
    st.title("📂 Bulk Fraud Detection")

    file = st.file_uploader("Upload CSV", type=["csv"])

    if file:
        df = pd.read_csv(file)

        if "Amount" not in df.columns:
            st.error("CSV must contain 'Amount'")
        else:
            st.info("⚡ Processing large dataset...")

            CHUNK_SIZE = 10000
            total_rows = len(df)

            progress_bar = st.progress(0)

            results = []
            probs = []

            base_sample = df_sample.sample(1).drop(["Class", "Time"], axis=1)

            for i in range(0, total_rows, CHUNK_SIZE):

                chunk = df.iloc[i:i+CHUNK_SIZE]

                X = pd.concat([base_sample]*len(chunk), ignore_index=True)
                X["Amount"] = chunk["Amount"].values
                X = X[feature_columns]

                preds = model.predict(X)
                prob_chunk = model.predict_proba(X)[:, 1]

                results.extend(["Fraud" if p == 1 else "Safe" for p in preds])
                probs.extend((prob_chunk * 100).round(2))

                progress = min((i + CHUNK_SIZE) / total_rows, 1.0)
                progress_bar.progress(progress)

            df["Result"] = results
            df["Fraud Probability (%)"] = probs

            st.success("✅ Detection Completed!")
            st.dataframe(df.head(100))

            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Download Results", csv, "results.csv")

# ===============================
# HISTORY
# ===============================
elif menu == "📜 History":
    st.title("📜 Transaction History")
    st.dataframe(load_history())

# ===============================
# ANALYTICS
# ===============================
elif menu == "📊 Analytics":
    st.title("📊 Analytics Dashboard")
    show_analytics(load_history())

# ===============================
# LIVE STREAM (FIXED)
# ===============================
elif menu == "📡 Live Stream":
    st.title("📡 Ultra Real-Time Fraud Monitoring")

    if "running" not in st.session_state:
        st.session_state.running = False

    if "counter" not in st.session_state:
        st.session_state.counter = 0

    col1, col2 = st.columns(2)

    if col1.button("▶️ Start Streaming"):
        st.session_state.running = True

    if col2.button("⏹ Stop"):
        st.session_state.running = False

    st.markdown("---")

    placeholder = st.empty()

    if st.session_state.running:

        sample = df_sample.sample(1).drop(["Class", "Time"], axis=1)

        # FIXED SCALAR EXTRACTION
        amount_value = float(sample["Amount"].iloc[0])
        sample["Amount"] = round(amount_value, 2)

        sample = sample[feature_columns]

        pred = model.predict(sample)[0]
        prob = model.predict_proba(sample)[0][1]

        score = round(prob * 100, 2)

        st.session_state.counter += 1

        with placeholder.container():
            st.subheader(f"Transaction #{st.session_state.counter}")

            col1, col2 = st.columns(2)

            col1.metric("Amount", f"${sample['Amount'].iloc[0]}")
            col2.metric("Fraud Probability", f"{score}%")

            if score > 80:
                st.error("🚨 HIGH RISK FRAUD")
            elif score > 50:
                st.warning("⚠️ Suspicious Transaction")
            else:
                st.success("✅ Safe Transaction")

        time.sleep(0.8)
        st.rerun()