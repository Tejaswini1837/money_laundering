def detect_large_transactions(df):

    threshold = 500000

    df["LargeTransaction"] = df["Amount"] > threshold

    return df