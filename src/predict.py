# ==========================================
# PREDICTION SYSTEM (REAL-TIME SIMULATION)
# ==========================================

import joblib
import numpy as np

def load_model():
    print("\n📦 Loading saved model...")
    model = joblib.load("models/fraud_model.pkl")
    print("✅ Model loaded successfully!")
    return model


def predict_transaction(model):
    print("\n💳 Enter Transaction Details")

    try:
        amount = float(input("Enter Transaction Amount: "))
    except:
        print("❌ Invalid input. Using default value.")
        amount = 100.0

    # Dummy values for V1–V28 (since real features are PCA)
    dummy_features = np.zeros(28)

    # Combine features
    input_data = np.concatenate((dummy_features, [amount]))
    input_data = input_data.reshape(1, -1)

    # Prediction
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        print("\n🚨 FRAUD ALERT! Transaction is suspicious.")
    else:
        print("\n✅ Transaction is Safe.")

    return prediction