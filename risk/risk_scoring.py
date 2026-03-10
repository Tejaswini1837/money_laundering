def calculate_risk(df):

    df["RiskScore"] = 0

    df.loc[df["Amount"] > 500000, "RiskScore"] += 50
    df.loc[df["Anomaly"] == -1, "RiskScore"] += 40

    return df