"""Data preprocessing utilities: resampling, imputation, and smoothing."""
import pandas as pd

def basic_preprocess(df: pd.DataFrame):
    df = df.copy()
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values(['asset_id','timestamp'])
    return df
