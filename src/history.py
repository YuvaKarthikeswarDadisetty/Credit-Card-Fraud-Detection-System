import pandas as pd
import os

HISTORY_FILE = "data/history.csv"

def save_transaction(amount, result):
    os.makedirs("data", exist_ok=True)

    new_data = pd.DataFrame({
        "Amount": [amount],
        "Result": [result]
    })

    if os.path.exists(HISTORY_FILE):
        df = pd.read_csv(HISTORY_FILE)
        df = pd.concat([df, new_data], ignore_index=True)
    else:
        df = new_data

    df.to_csv(HISTORY_FILE, index=False)


def load_history():
    if os.path.exists(HISTORY_FILE):
        return pd.read_csv(HISTORY_FILE)
    return pd.DataFrame(columns=["Amount", "Result"])