import streamlit as st
import matplotlib.pyplot as plt

def show_analytics(df):
    if df.empty:
        st.warning("No data available")
        return

    st.subheader("Fraud vs Safe Transactions")

    counts = df["Result"].value_counts()

    fig, ax = plt.subplots()
    counts.plot(kind="bar", ax=ax)
    ax.set_title("Fraud vs Safe")
    st.pyplot(fig)

    st.subheader("Fraud Percentage")

    fraud_rate = (counts.get("Fraud", 0) / len(df)) * 100
    st.metric("Fraud Rate (%)", round(fraud_rate, 2))