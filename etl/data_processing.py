import pandas as pd

def load_data():

    df = pd.read_csv("data/transactions.csv")

    return df


def clean_data(df):

    # remove missing values
    df = df.dropna()

    # convert amount to float
    df["Amount"] = df["Amount"].astype(float)

    return df