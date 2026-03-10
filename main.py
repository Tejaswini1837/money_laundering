from etl.data_processing import load_data, clean_data
from rules.rule_engine import detect_large_transactions
from ml.anomaly_detection import detect_anomalies
from risk.risk_scoring import calculate_risk
from reports.report_generator import generate_report


df = load_data()

df = clean_data(df)

df = detect_large_transactions(df)

df = detect_anomalies(df)

df = calculate_risk(df)

generate_report(df)

print("AML Transaction Monitoring Completed")