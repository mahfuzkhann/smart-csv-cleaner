import streamlit as st
import pandas as pd
from cleaner import clean_csv_data

# Page configuration
st.set_page_config(
    page_title="CSV Cleaner & Validator",
    page_icon="🧹",
    layout="wide"
)

# App Title and Subtitle
st.title("🧹 CSV Cleaner & Data Validator")
st.write("Upload your messy CSV file to automatically clean headers, trim whitespace, remove duplicates, and validate data.")

st.divider()

# File Uploader
uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])

if uploaded_file is not None:
    try:
        # Load the CSV file
        df_raw = pd.read_csv(uploaded_file)
        
        st.subheader("1. Raw Data Preview")
        st.dataframe(df_raw.head(), width="stretch")
        st.caption(f"Total Rows: {df_raw.shape[0]} | Total Columns: {df_raw.shape[1]}")

        # Action Button to trigger cleaning
        if st.button("✨ Clean CSV Data", type="primary"):
            # Run the clean_csv_data function from cleaner.py
            cleaned_df, report = clean_csv_data(df_raw)

            st.divider()
            st.subheader("2. Summary Report")

            # Display metrics in columns
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Headers Processed", report.get("headers_cleaned", 0))
            col2.metric("Duplicates Removed", report.get("duplicates_removed", 0))
            col3.metric("Missing Cells Filled", report.get("missing_values_filled", 0))
            col4.metric("Invalid Emails Flagged", report.get("invalid_emails_flagged", 0))

            st.divider()
            st.subheader("3. Cleaned Data Preview")
            st.dataframe(cleaned_df, width="stretch")
            st.caption(f"Total Rows: {cleaned_df.shape[0]} | Total Columns: {cleaned_df.shape[1]}")

            # Download Cleaned CSV Button
            csv_data = cleaned_df.to_csv(index=False).encode('utf-8')
            
            st.download_button(
                label="📥 Download Cleaned CSV",
                data=csv_data,
                file_name="cleaned_data.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"An error occurred while reading the file: {e}")

else:
    st.info("Please upload a CSV file to get started.")