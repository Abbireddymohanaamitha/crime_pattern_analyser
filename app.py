import streamlit as st
import pandas as pd
from utils import authenticate_user, analyze_crime_data

st.set_page_config(page_title="Crime Pattern Analyzer Dashboard", layout="wide")

# Authentication
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🔐 Login to Crime Dashboard")
    user_id = st.text_input("Enter your User ID")
    if st.button("Login"):
        if authenticate_user(user_id):
            st.session_state.authenticated = True
            st.success("Login successful!")
        else:
            st.error("Invalid User ID. Access denied.")
    st.stop()

# Main Dashboard
st.title("🕵️ Crime Pattern Analyzer Dashboard")
uploaded_file = st.file_uploader("📂 Upload your crime dataset (CSV only)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("📊 Uploaded Crime Data")
    st.dataframe(df.head())

    st.subheader("📌 Crime Pattern Analysis")
    results = analyze_crime_data(df)
    st.dataframe(results)