# Financial Transaction Monitoring System (AML)

## Overview
The **Financial Transaction Monitoring System** is a Python-based project designed to detect suspicious financial transactions and potential fraud using **data analysis, rule-based detection, and machine learning techniques**.

Financial institutions monitor transactions to prevent illegal activities such as **money laundering and financial fraud**. This project simulates a simplified Anti-Money Laundering (AML) monitoring system that processes transaction data, detects anomalies, and generates reports for compliance analysis.

The system analyzes **10,000+ financial transactions** and flags high-risk transactions based on predefined rules and anomaly detection models.

---

## Key Features

- Financial transaction data processing  
- ETL pipeline for data cleaning and validation  
- Rule-based detection for large transactions  
- Machine learning anomaly detection using Isolation Forest  
- Risk scoring engine for transaction risk classification  
- Suspicious transaction report generation  
- Interactive transaction monitoring dashboard  

---

## Technologies Used

**Programming Language:**  
- Python  

**Libraries:**  
- Pandas  
- NumPy  
- Scikit-learn  
- Matplotlib  
- Seaborn  
- Streamlit  

**Tools:**  
- Visual Studio Code  
- Git  
- GitHub  

---

## Dataset

Due to the confidentiality of real banking data, a **synthetic financial transaction dataset** is generated using Python.

The dataset contains **10,000+ transaction records** with the following attributes:

- TransactionID  
- AccountID  
- Amount  
- TransactionType  
- Location  

Generate the dataset using:

```bash
python data/generate_dataset.py

System Workflow
1. Data Extraction

Transaction data is loaded from the dataset.

2. Data Cleaning

Missing values are removed and data types are validated.

3. Rule-Based Detection

Transactions exceeding ₹5,00,000 are flagged as potentially suspicious.

4. Machine Learning Detection

The Isolation Forest algorithm detects anomalous transaction patterns.

5. Risk Scoring

Transactions are assigned risk scores based on suspicious characteristics.

6. Report Generation

High-risk transactions are exported as a Suspicious Transaction Report.


Installation

Clone the repository:

git clone https://github.com/yourusername/financial-transaction-monitoring.git

Navigate to the project folder:

cd financial-transaction-monitoring

Install required dependencies:

pip install pandas numpy scikit-learn matplotlib seaborn streamlit
Running the Project
Step 1: Generate Transaction Dataset
python data/generate_dataset.py
Step 2: Run the Transaction Monitoring System
python main.py

This will:

Process transaction data

Detect suspicious transactions

Generate fraud monitoring reports

Running the Dashboard

To launch the monitoring dashboard:

python -m streamlit run dashboard/dashboard.py

Open the URL shown in the terminal (usually http://localhost:8501
) in your browser.

The dashboard allows you to visualize transactions, anomalies, and risk levels interactively.

Output

The system generates a report containing suspicious transactions:

reports/suspicious_transactions.csv

This report contains high-risk transactions identified by the system.