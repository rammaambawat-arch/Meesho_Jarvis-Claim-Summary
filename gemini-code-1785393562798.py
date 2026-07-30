import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Team Dashboard", layout="wide")
st.title("📊 Team Analytics Dashboard")

# Point to your local file path on D: drive
LOCAL_FILE_PATH = r"D:\your_folder_name\data.csv"  # <-- Replace with your folder and file name

# Sidebar controls
st.sidebar.header("Data Source")
uploaded_file = st.sidebar.file_uploader("Or upload a new file:", type=["csv", "xlsx"])

# Load data logic
@st.cache_data(ttl=5)  # Auto-refreshes if file changes
def load_data(file_source):
    if file_source.name.endswith('.csv') if hasattr(file_source, 'name') else file_source.endswith('.csv'):
        return pd.read_csv(file_source)
    else:
        return pd.read_excel(file_source)

df = None

# 1. Check if user uploaded a manual file
if uploaded_file is not None:
    df = load_data(uploaded_file)
    st.sidebar.success("Using uploaded file!")

# 2. Otherwise auto-load from D: Drive
elif os.path.exists(LOCAL_FILE_PATH):
    df = load_data(LOCAL_FILE_PATH)
    st.sidebar.info("Auto-loaded data from D: Drive")

else:
    st.error(f"Local file not found at: `{LOCAL_FILE_PATH}`. Please check the folder path or upload a file.")

# Display Dashboard Content
if df is not None:
    # Summary Metrics
    st.subheader("Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Rows", f"{len(df):,}")
    
    numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
    if numeric_cols:
        target_col = col1.selectbox("Select metric:", numeric_cols)
        col2.metric(f"Total {target_col}", f"{df[target_col].sum():,.2f}")
        col3.metric(f"Average {target_col}", f"{df[target_col].mean():,.2f}")

        # Charts
        st.subheader("Visual Analysis")
        st.bar_chart(df[target_col])
    
    # Data Table Preview
    with st.expander("View Full Dataset"):
        st.dataframe(df)