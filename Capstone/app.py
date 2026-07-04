import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Automatic CSV EDA Dashboard")

uploaded = st.file_uploader("Upload CSV", type=["csv"])

if uploaded:

    df = pd.read_csv(uploaded)

    st.header("Dataset")

    st.write(df.head())

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Columns")
    st.write(df.columns.tolist())

    st.subheader("Data Types")
    st.write(df.dtypes)

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    st.subheader("Duplicate Rows")
    st.write(df.duplicated().sum())

    st.subheader("Summary Statistics")
    st.write(df.describe())

    numeric = df.select_dtypes(include="number")

    if len(numeric.columns) > 1:

        st.subheader("Correlation Heatmap")

        fig, ax = plt.subplots(figsize=(8,6))
        sns.heatmap(numeric.corr(), annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig)

    st.subheader("Histogram")

    col = st.selectbox("Select Numeric Column", numeric.columns)

    fig, ax = plt.subplots()

    sns.histplot(df[col], kde=True, ax=ax)

    st.pyplot(fig)

    st.subheader("Boxplot")

    fig, ax = plt.subplots()

    sns.boxplot(y=df[col], ax=ax)

    st.pyplot(fig)

    cat_cols = df.select_dtypes(include="object").columns

    if len(cat_cols) > 0:

        st.subheader("Count Plot")

        cat = st.selectbox("Select Category", cat_cols)

        fig, ax = plt.subplots()

        sns.countplot(data=df, x=cat, ax=ax)

        plt.xticks(rotation=45)

        st.pyplot(fig)

    st.header("Automatic Insights")

    missing = df.isnull().sum().sort_values(ascending=False)

    st.write(f"Dataset has {df.shape[0]} rows and {df.shape[1]} columns.")

    st.write(f"Duplicate rows: {df.duplicated().sum()}")

    st.write("Columns with highest missing values:")

    st.write(missing.head())

    if len(numeric.columns) > 1:

        corr = numeric.corr().abs()

        corr.values[[range(len(corr))]*2] = 0

        high = corr.unstack().sort_values(ascending=False)

        st.write("Highest Correlation:")

        st.write(high.head(1))

    csv = df.describe().to_csv().encode()

    st.download_button(
        "Download Summary",
        csv,
        "summary.csv",
        "text/csv"
    )
    