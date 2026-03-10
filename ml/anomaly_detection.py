from sklearn.ensemble import IsolationForest

def detect_anomalies(df):

    model = IsolationForest(contamination=0.01, random_state=42)

    df["Anomaly"] = model.fit_predict(df[["Amount"]])

    return df