import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page title
st.title("Final Dataset & Performance Analysis Dashboard")

# Load datasets
@st.cache_data
def load_data():
    main_df = pd.read_csv("data/finalDataset0.2.csv")
    perf_df = pd.read_csv("data/performance_dataset.csv")
    return main_df, perf_df

main_df, perf_df = load_data()

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select Analysis",
    ["Overview of Final Dataset", "Performance Analysis"]
)

# 1. Overview of Final Dataset
if menu == "Overview of Final Dataset":
    st.header("Final Dataset Overview")
    st.write(main_df.head())

    st.subheader("Basic Statistics")
    st.write(main_df.describe())

    st.subheader("Column Distribution")
    selected_col = st.selectbox("Choose a column", main_df.columns)
    plt.figure(figsize=(8, 5))
    sns.histplot(main_df[selected_col], kde=True)
    st.pyplot(plt)

# 2. Performance Analysis
elif menu == "Performance Analysis":
    st.header("Performance Dataset Overview")
    st.write(perf_df.head())

    st.subheader("Performance Summary")
    st.write(perf_df.describe())

    # Example: correlation heatmap
    st.subheader("Correlation Heatmap")
    plt.figure(figsize=(10, 6))
    # Select only numeric columns for correlation
    numeric_perf_df = perf_df.select_dtypes(include=['number'])
    sns.heatmap(numeric_perf_df.corr(), annot=True, cmap="coolwarm")
    st.pyplot(plt)
