import pandas as pd

def transform_orders(df):
    df = df.copy()  # Avoid SettingWithCopyWarning

    # Convert columns to correct types
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')  # Convert string 'Nan' to NaN

    # Drop rows where either date or amount is missing
    df = df.dropna(subset=['order_date', 'amount'])

    # Calculate revenue with 18% tax
    df['revenue'] = df['amount'] * 1.18

    return df