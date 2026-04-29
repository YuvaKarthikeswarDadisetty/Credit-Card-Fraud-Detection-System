import pandas as pd
import time
import random

def transaction_stream(df, speed=0.3):
    while True:
        sample = df.sample(1)

        # remove unwanted columns
        sample = sample.drop(["Class", "Time"], axis=1)

        # random realistic amount
        sample["Amount"] = round(random.uniform(1, 50000), 2)

        yield sample

        time.sleep(speed)