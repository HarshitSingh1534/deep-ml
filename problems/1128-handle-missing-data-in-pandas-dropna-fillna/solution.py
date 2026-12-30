import pandas as pd


def solution(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # 1. Drop columns with fraction of missing values > 0.5
    col_null_frac = df.isnull().mean(axis=0)
    df = df.loc[:, col_null_frac <= 0.5]

    # 2. Drop rows with fraction of missing values > 0.5 (across remaining columns)
    row_null_frac = df.isnull().mean(axis=1)
    df = df.loc[row_null_frac <= 0.5]

    # 3. Fill remaining missing values
    for col in df.columns:
        if df[col].isnull().any():
            if pd.api.types.is_numeric_dtype(df[col]):
                df[col] = df[col].fillna(df[col].mean())
            else:
                modes = df[col].mode()
                if not modes.empty:
                    df[col] = df[col].fillna(modes.iloc[0])

    # Reset index to 0, 1, 2, ...
    return df.reset_index(drop=True)