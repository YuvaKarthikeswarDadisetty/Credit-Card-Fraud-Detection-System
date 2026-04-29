from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import os

def preprocess_data(df):
    print("\n⚙️ Preprocessing...")

    os.makedirs("images", exist_ok=True)

    # Drop Time
    df = df.drop(['Time'], axis=1)

    # Split
    X = df.drop('Class', axis=1)
    y = df['Class']

    # Scale Amount
    scaler = StandardScaler()
    X['Amount'] = scaler.fit_transform(X[['Amount']])

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Train Shape:", X_train.shape)
    print("Test Shape:", X_test.shape)

    # Save shapes image
    plt.figure(figsize=(6, 3))
    plt.text(0.1, 0.6, f"Train: {X_train.shape}", fontsize=12)
    plt.text(0.1, 0.4, f"Test: {X_test.shape}", fontsize=12)
    plt.axis('off')
    plt.savefig("images/data_shapes.png", bbox_inches='tight')
    plt.close()

    return X_train, X_test, y_train, y_test, df