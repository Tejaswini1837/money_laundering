import streamlit as st
import pandas as pd

df = pd.read_csv("data/transactions.csv")

st.title("Financial Transaction Monitoring Dashboard")

st.write("Sample Transactions")
st.write(df.head())

st.write("Transaction Statistics")
st.write(df.describe())