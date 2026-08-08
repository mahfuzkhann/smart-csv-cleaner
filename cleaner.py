import pandas as pd
import re

def clean_csv_data(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    A simple and clean function to auto-clean CSV data.
    """
    cleaned_df = df.copy()
    report = {}

    # 1. Clean Headers (Remove special chars, replace spaces with underscores)
    old_cols = cleaned_df.columns.tolist()
    new_cols = [
        re.sub(r'[^\w\s]', '', str(col)).strip().lower().replace(" ", "_")
        for col in old_cols
    ]
    cleaned_df.columns = new_cols
    report["headers_cleaned"] = len(old_cols)

    # 2. Trim Spaces from text cells
    string_cols = cleaned_df.select_dtypes(include=['object', 'string']).columns
    for col in string_cols:
        cleaned_df[col] = cleaned_df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

    # 3. Remove Duplicate Rows
    duplicates_found = cleaned_df.duplicated().sum()
    cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)
    report["duplicates_removed"] = int(duplicates_found)

    # 4. Fill Missing Values with 'N/A'
    missing_found = cleaned_df.isnull().sum().sum()
    cleaned_df = cleaned_df.fillna("N/A")
    report["missing_values_filled"] = int(missing_found)

    # 5. Basic Email Validation
    invalid_emails_found = 0
    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    
    for col in cleaned_df.columns:
        if "email" in col:
            cleaned_df[col] = cleaned_df[col].astype(str).str.lower()
            for value in cleaned_df[col]:
                if value != "n/a" and not re.match(email_regex, value):
                    invalid_emails_found += 1
                    
    report["invalid_emails_flagged"] = invalid_emails_found

    # Convert all columns to string to prevent PyArrow data-type errors
    cleaned_df = cleaned_df.astype(str)

    return cleaned_df, report


# --- Test code to run in terminal ---
if __name__ == "__main__":
    # Sample messy data for testing
    messy_data = {
        ' Full Name# ': [' Rahim Uddin ', 'KARIM KHAN', ' Rahim Uddin ', 'Sumi Akter '],
        'Email Address': ['RAHIM@GMAIL.COM ', 'karim@yahoo.com', 'RAHIM@GMAIL.COM ', 'sumi-invalid-email'],
        ' Age ': [' 25 ', ' 30', ' 25 ', None],
        'City': [' Dhaka', 'Chittagong ', ' Dhaka', ' Sylhet ']
    }

    df = pd.DataFrame(messy_data)
    print("--- Original Messy Data ---")
    print(df)
    print("\n" + "="*40 + "\n")

    # Clean the data
    clean_df, summary = clean_csv_data(df)

    print("--- Cleaned Data ---")
    print(clean_df)
    
    print("\n--- Summary Report ---")
    for key, value in summary.items():
        print(f"{key}: {value}")