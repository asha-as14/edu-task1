import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# ---------------------------------------------
# App Configuration
# ---------------------------------------------
st.set_page_config(page_title="EV Vehicle Data Dashboard", page_icon="🚗", layout="wide")

st.title("🚗 Electric Vehicle Data Analysis Dashboard")
st.markdown("Analyze and visualize EV specifications interactively using Streamlit.")

# ---------------------------------------------
# Load Dataset
# ---------------------------------------------
file_path = r"D:\Week-1-main\Week-1-main\cars_data_RAW.csv"

if not os.path.exists(file_path):
    st.error(f"❌ CSV file not found at `{file_path}`. Please upload or place it in the project folder.")
    uploaded = st.file_uploader("📂 Upload your cars_data_RAW.csv file", type=["csv"])
    if uploaded:
        df = pd.read_csv(uploaded)
        st.success("✅ File uploaded successfully!")
    else:
        st.stop()
else:
    df = pd.read_csv(file_path)
    st.success("✅ Dataset loaded successfully!")

# ---------------------------------------------
# Clean & Process Data
# ---------------------------------------------
st.subheader("🧹 Data Cleaning and Preprocessing")

df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Convert columns if present
if 'Price' in df.columns:
    df['Price'] = df['Price'].replace('[\$,]', '', regex=True).astype(float)

if 'Range' in df.columns:
    df['Range_km'] = df['Range'].astype(str).str.extract(r"([-+]?\d*\.?\d+)")[0].astype(float)

if 'TopSpeed' in df.columns:
    df['TopSpeed_kmph'] = df['TopSpeed'].astype(str).str.extract(r"([-+]?\d*\.?\d+)")[0].astype(float)

st.write("✅ Data cleaned successfully!")

# ---------------------------------------------
# Display Dataset
# ---------------------------------------------
st.subheader("📊 Preview of Dataset")
st.dataframe(df.head())

# ---------------------------------------------
# Data Statistics
# ---------------------------------------------
st.subheader("📈 Dataset Summary")
st.write(df.describe())

# ---------------------------------------------
# Visualization 1: Price vs Range
# ---------------------------------------------
st.subheader("💰 Price vs Range Visualization")

if 'Range_km' in df.columns and 'Price' in df.columns:
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(data=df, x='Range_km', y='Price', color='blue', ax=ax)
    ax.set_title("Price vs Range of EVs")
    ax.set_xlabel("Range (km)")
    ax.set_ylabel("Price (₹ or $)")
    st.pyplot(fig)

# ---------------------------------------------
# Visualization 2: Top Speed vs Price
# ---------------------------------------------
st.subheader("🏎️ Top Speed vs Price")

if 'TopSpeed_kmph' in df.columns and 'Price' in df.columns:
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.scatterplot(data=df, x='TopSpeed_kmph', y='Price', color='green', ax=ax)
    ax.set_title("Top Speed vs Price of EVs")
    ax.set_xlabel("Top Speed (km/h)")
    ax.set_ylabel("Price (₹ or $)")
    st.pyplot(fig)

# ---------------------------------------------
# Visualization 3: Range Distribution
# ---------------------------------------------
st.subheader("📊 Range Distribution")

if 'Range_km' in df.columns:
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.histplot(df['Range_km'], kde=True, color='orange', bins=20, ax=ax)
    ax.set_title("Distribution of EV Range")
    ax.set_xlabel("Range (km)")
    ax.set_ylabel("Count")
    st.pyplot(fig)

# ---------------------------------------------
# Save Cleaned Data
# ---------------------------------------------
output_path = r"D:\Week-1-main\Week-1-main\cars_data_CLEAN.csv"
df.to_csv(output_path, index=False)
st.success(f"✅ Cleaned data saved successfully to: `{output_path}`")
