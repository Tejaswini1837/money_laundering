def generate_report(df):

    suspicious = df[df["RiskScore"] >= 70]

    suspicious.to_csv("reports/suspicious_transactions.csv", index=False)

    print("Suspicious transaction report generated")