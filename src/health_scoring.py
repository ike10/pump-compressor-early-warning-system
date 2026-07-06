"""Compute explainable health score from multiple signal proxies."""
import numpy as np

def compute_health_score(row):
    # Simple weighted heuristic: 0-100 (higher is healthier)
    score = 100.0
    # penalize vibration
    score -= min(max(row.get('vibration_rms',0)-1.0,0)*20,40)
    # penalize temperature deviation
    score -= min(max(row.get('temperature',0)-60,0)*5,20)
    # penalize anomaly score if present
    if 'anomaly_score' in row:
        score -= min(row['anomaly_score']*50,50)
    return max(0, min(100, score))
