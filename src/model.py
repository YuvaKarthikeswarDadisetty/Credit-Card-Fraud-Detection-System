# ==========================================
# MODEL TRAINING & EVALUATION
# ==========================================

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
from imblearn.over_sampling import SMOTE
import seaborn as sns
import matplotlib.pyplot as plt
import os
import joblib

def train_model(X_train, X_test, y_train, y_test):
    print("\n🤖 Starting Model Training...")

    # Create images folder if not exists
    os.makedirs("images", exist_ok=True)

    # ================================
    # APPLY SMOTE (HANDLE IMBALANCE)
    # ================================
    print("\n🚀 Applying SMOTE (Balancing Data)...")

    sm = SMOTE(random_state=42)
    X_train_res, y_train_res = sm.fit_resample(X_train, y_train)

    print("\n📊 Class Distribution Before SMOTE:\n")
    print(y_train.value_counts())

    print("\n📊 Class Distribution After SMOTE:\n")
    print(y_train_res.value_counts())

    # ================================
    # TRAIN MODEL
    # ================================
    print("\n⏳ Training Random Forest Model (please wait)...")

    model = RandomForestClassifier(
        n_estimators=50,   # reduced for faster training
        random_state=42,
        n_jobs=-1          # use all CPU cores
    )

    model.fit(X_train_res, y_train_res)

    print("✅ Model Training Completed!")

    # ================================
    # PREDICTIONS
    # ================================
    print("\n🔍 Making Predictions...")
    y_pred = model.predict(X_test)

    # ================================
    # EVALUATION
    # ================================
    print("\n📊 Classification Report:\n")
    print(classification_report(y_test, y_pred))

    # ================================
    # CONFUSION MATRIX
    # ================================
    print("\n📉 Generating Confusion Matrix...")

    cm = confusion_matrix(y_test, y_pred)

    plt.figure(figsize=(6, 4))
    sns.heatmap(cm, annot=True, fmt='d')
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    plt.savefig("images/confusion_matrix.png")
    plt.close()

    print("✅ Saved: images/confusion_matrix.png")

    # ================================
    # RETURN MODEL
    # ================================


    # Save model
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/fraud_model.pkl")

    print("💾 Model saved as models/fraud_model.pkl")
    return model