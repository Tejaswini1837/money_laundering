import pandas as pd
import numpy as np

np.random.seed(42)

n = 10000

data = {
    "TransactionID": range(1, n+1),
    "AccountID": np.random.randint(1000, 2000, n),
    "Amount": np.random.randint(1000, 1000000, n),
    "TransactionType": np.random.choice(
        ["Transfer", "Withdrawal", "Deposit", "Payment"], n
    ),
    "Location": np.random.choice(
        ["Hyderabad", "Mumbai", "Delhi", "Chennai", "Bangalore"], n
    )
}

df = pd.DataFrame(data)

df.to_csv("data/transactions.csv", index=False)

print("Dataset generated successfully")