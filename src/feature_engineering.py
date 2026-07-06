"""Feature engineering for rolling stats, lag features, and sensor fusion.

Provides:
- rolling_stats: rolling mean/std/min/max for chosen window
- lag_features: lagged values for signals
- sensor_fusion_score: a simple composite indicating combined signal degradation
"""
import pandas as pd
import numpy as np


def rolling_stats(df: pd.DataFrame, signals=None, window=5):
    df = df.copy()
    if signals is None:
        signals = ['vibration_rms', 'temperature', 'pressure', 'flow_rate', 'motor_current']
    for s in signals:
        df[f'{s}_roll_mean_{window}'] = df.groupby('asset_id')[s].transform(lambda x: x.rolling(window, min_periods=1).mean())
        df[f'{s}_roll_std_{window}'] = df.groupby('asset_id')[s].transform(lambda x: x.rolling(window, min_periods=1).std())
        df[f'{s}_roll_max_{window}'] = df.groupby('asset_id')[s].transform(lambda x: x.rolling(window, min_periods=1).max())
        df[f'{s}_roll_min_{window}'] = df.groupby('asset_id')[s].transform(lambda x: x.rolling(window, min_periods=1).min())
    return df


def lag_features(df: pd.DataFrame, signals=None, lags=(1,2,3)):
    df = df.copy()
    if signals is None:
        signals = ['vibration_rms', 'temperature', 'pressure', 'flow_rate', 'motor_current']
    for lag in lags:
        for s in signals:
            df[f'{s}_lag_{lag}'] = df.groupby('asset_id')[s].shift(lag)
    return df


def sensor_fusion_score(df: pd.DataFrame):
    """Simple fusion: normalized combination of vibration, temperature, and current.

    Returns a value where higher indicates worse condition.
    """
    df = df.copy()
    # normalize signals per asset using rolling baseline (median)
    df['vib_norm'] = df.groupby('asset_id')['vibration_rms'].transform(lambda x: (x - x.median()) / (x.std() + 1e-6))
    df['temp_norm'] = df.groupby('asset_id')['temperature'].transform(lambda x: (x - x.median()) / (x.std() + 1e-6))
    df['curr_norm'] = df.groupby('asset_id')['motor_current'].transform(lambda x: (x - x.median()) / (x.std() + 1e-6))
    df['sensor_fusion'] = (df['vib_norm'].clip(lower=0) * 0.5) + (df['temp_norm'].clip(lower=0) * 0.3) + (df['curr_norm'].clip(lower=0) * 0.2)
    return df


def process_pipeline(df: pd.DataFrame, window=5, lags=(1,2,3), fill_method='ffill_bfill'):
    df = df.copy()
    # basic cleaning
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df = df.sort_values(['asset_id','timestamp'])
    # missing data handling per asset
    if fill_method == 'ffill_bfill':
        df = df.groupby('asset_id').apply(lambda x: x.ffill().bfill()).reset_index(drop=True)
    elif fill_method == 'interpolate':
        df = df.groupby('asset_id').apply(lambda x: x.interpolate().ffill().bfill()).reset_index(drop=True)
    else:
        # leave as-is
        df = df.reset_index(drop=True)
    df = rolling_stats(df, window=window)
    df = lag_features(df, lags=lags)
    df = sensor_fusion_score(df)
    return df
