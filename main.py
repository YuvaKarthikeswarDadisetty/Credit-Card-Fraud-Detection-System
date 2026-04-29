# ==========================================
# CREDIT CARD FRAUD DETECTION SYSTEM
# MAIN PIPELINE (PHASE 1 → 6)
# ==========================================

from src.data_loader import load_data
from src.preprocessing import preprocess_data
from src.eda import perform_eda
from src.model import train_model
from src.utils import create_folders
from src.predict import load_model, predict_transaction


def main():
    print("\n🚀 Starting Credit Card Fraud Detection Pipeline...\n")

    # Step 1: Create folders
    create_folders()

    # Step 2: Load dataset
    df = load_data()

    # Step 3: Preprocess
    X_train, X_test, y_train, y_test, df_clean = preprocess_data(df)

    # Step 4: EDA
    perform_eda(df_clean)

    # Step 5: Train model
    model = train_model(X_train, X_test, y_train, y_test)

    print("\n💾 Training completed & model saved!")

    # Step 6: Load model & predict
    model = load_model()
    predict_transaction(model)

    print("\n🎉 PHASE 6 COMPLETED SUCCESSFULLY!")


if __name__ == "__main__":
    main()