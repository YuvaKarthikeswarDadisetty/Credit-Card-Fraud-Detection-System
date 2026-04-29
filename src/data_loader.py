import pandas as pd

def load_data(path="data/creditcard.csv"):
    print("📥 Loading dataset...")
    df = pd.read_csv(path)

    print("\n✅ First 5 rows:\n", df.head())
    print("\n📊 Shape:", df.shape)

    print("\nℹ️ Info:")
    print(df.info())

    print("\n📊 Class Distribution:\n", df['Class'].value_counts())

    return df