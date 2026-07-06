"""Anomaly detection utilities (Isolation Forest baseline)."""
from sklearn.ensemble import IsolationForest
import numpy as np
import pandas as pd


def fit_isolation_forest(X, contamination=0.02, random_state=42):
    model = IsolationForest(n_estimators=100, contamination=contamination, random_state=random_state)
    model.fit(X)
    return model


def anomaly_score(model, X):
    # sklearn's decision_function: higher is more normal — invert for intuitive score
    scores = -model.decision_function(X)
    return scores


def run_isolation_on_df(df: pd.DataFrame, feature_cols, contamination=0.02, random_state=42):
    """Fit Isolation Forest on `feature_cols` and return df with anomaly columns.

    Adds:
    - `anomaly_score` (float)
    - `anomaly_flag` (0/1)
    - `anomaly_severity` (Low/Watch/Warning/Critical)
    """
    X = df[feature_cols].fillna(0).values
    model = fit_isolation_forest(X, contamination=contamination, random_state=random_state)
    scores = anomaly_score(model, X)
    df = df.copy()
    df['anomaly_score'] = scores
    # flag top contamination fraction as anomalies
    thresh = np.percentile(scores, 100 * (1 - contamination))
    df['anomaly_flag'] = (scores >= thresh).astype(int)

    # severity bucketing
    df['anomaly_severity'] = 'Normal'
    df.loc[df['anomaly_score'] > thresh, 'anomaly_severity'] = 'Watch'
    df.loc[df['anomaly_score'] > (thresh * 1.5), 'anomaly_severity'] = 'Warning'
    df.loc[df['anomaly_score'] > (thresh * 2.0), 'anomaly_severity'] = 'Critical'
    return df, model
