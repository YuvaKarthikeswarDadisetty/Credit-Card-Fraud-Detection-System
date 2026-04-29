import seaborn as sns
import matplotlib.pyplot as plt
import os

def perform_eda(df):
    print("\n📊 Running EDA...")

    os.makedirs("images", exist_ok=True)

    # Class distribution
    plt.figure(figsize=(6,4))
    sns.countplot(x='Class', data=df)
    plt.title("Fraud vs Normal")
    plt.savefig("images/class_distribution.png")
    plt.close()

    # Amount distribution
    plt.figure(figsize=(8,5))
    sns.histplot(df['Amount'], bins=50)
    plt.title("Amount Distribution")
    plt.savefig("images/amount_distribution.png")
    plt.close()

    # Fraud distribution
    fraud = df[df['Class'] == 1]

    plt.figure(figsize=(8,5))
    sns.histplot(fraud['Amount'], bins=50, color='red')
    plt.title("Fraud Amount")
    plt.savefig("images/fraud_amount.png")
    plt.close()

    # Heatmap
    plt.figure(figsize=(12,8))
    sns.heatmap(df.corr(), cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.savefig("images/correlation_heatmap.png")
    plt.close()

    print("✅ EDA images saved")