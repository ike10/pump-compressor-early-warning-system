"""Prototype transfer entropy / directional influence analysis.
If pyinform or similar is available, integrate; otherwise provide lag-correlation proxy.
"""
import numpy as np
import pandas as pd


def lag_correlation_matrix(df, signals, max_lag=5):
    # simple proxy: cross-correlation at positive lags
    assets = df['asset_id'].unique()
    results = {}
    for a in assets:
        sub = df[df['asset_id']==a].reset_index(drop=True)
        mat = pd.DataFrame(index=signals, columns=signals, data=0.0)
        for i in signals:
            for j in signals:
                vals = []
                for lag in range(1, max_lag+1):
                    vals.append(sub[i].corr(sub[j].shift(lag)))
                mat.loc[i,j] = np.nanmax(np.abs(vals))
        results[a] = mat
    return results
