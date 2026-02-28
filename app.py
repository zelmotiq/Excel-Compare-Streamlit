import streamlit as st
import pandas as pd

st.set_page_config(page_title="Excel Compare", layout="wide")

st.title("📊 Excel Compare Tool")
st.write("Upload two Excel files and compare them")

col1, col2 = st.columns(2)

with col1:
    file1 = st.file_uploader("Upload first Excel file", type=["xlsx"])

with col2:
    file2 = st.file_uploader("Upload second Excel file", type=["xlsx"])

if file1 and file2:
    df1 = pd.read_excel(file1)
    df2 = pd.read_excel(file2)

    st.subheader("Summary")
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows in File 1", len(df1))
    c2.metric("Rows in File 2", len(df2))
    c3.metric("Common Columns", len(set(df1.columns) & set(df2.columns)))

    st.divider()

    p1, p2 = st.columns(2)
    with p1:
        st.write("📄 File 1 preview")
        st.dataframe(df1.head(50), use_container_width=True)

    with p2:
        st.write("📄 File 2 preview")
        st.dataframe(df2.head(50), use_container_width=True)

    common_cols = list(set(df1.columns) & set(df2.columns))

    if common_cols:
        st.divider()
        st.subheader("Difference check")

        key = st.selectbox("Select a key column to compare", common_cols)

        a = set(df1[key].astype(str))
        b = set(df2[key].astype(str))

        only_1 = sorted(a - b)
        only_2 = sorted(b - a)

        d1, d2 = st.columns(2)
        with d1:
            st.metric("Only in File 1", len(only_1))
            st.dataframe(pd.DataFrame(only_1, columns=[key]))

        with d2:
            st.metric("Only in File 2", len(only_2))
            st.dataframe(pd.DataFrame(only_2, columns=[key]))
else:
    st.info("⬆️ Upload two Excel files to start")
