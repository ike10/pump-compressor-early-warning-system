"""Synthetic data generation for pumps and compressors.

Implements realistic patterns: normal operation, gradual degradation,
anomaly/failure events, maintenance resets, sensor drift, missing data,
and simple causal relationships (vibration -> temperature, vibration -> pressure).
"""
import pandas as pd
import numpy as np
from pathlib import Path


def _time_index(start, periods, freq):
    return pd.date_range(start=start, periods=periods, freq=freq)


def _simulate_asset(asset_id, start, periods, freq, seed=None):
    rng = np.random.default_rng(seed)
    idx = _time_index(start, periods, freq)
    asset_type = 'pump' if asset_id.startswith('P') else 'compressor'

    # base operating levels (can be tuned per asset)
    base = {
        'pump': dict(vib=0.8, temp=55.0, press=5.0, flow=100.0, curr=8.0),
        'compressor': dict(vib=1.2, temp=65.0, press=7.0, flow=150.0, curr=12.0),
    }[asset_type]

    t = np.arange(periods)

    # Normal signals with noise
    vibration = rng.normal(base['vib'], 0.05, size=periods)
    temperature = rng.normal(base['temp'], 0.2, size=periods)
    pressure = rng.normal(base['press'], 0.1, size=periods)
    flow = rng.normal(base['flow'], base['flow']*0.01, size=periods)
    current = rng.normal(base['curr'], 0.2, size=periods)

    # Choose a degradation start and failure window
    degr_start = int(periods * rng.uniform(0.4, 0.7))
    degr_len = int(periods * rng.uniform(0.05, 0.15))
    fail_start = degr_start + int(degr_len * rng.uniform(0.6, 0.9))
    fail_len = max(5, int(degr_len * rng.uniform(0.3, 0.8)))

    # Gradual degradation: vibration ramps up
    for i in range(degr_start, periods):
        ramp = (i - degr_start) / max(1, (periods - degr_start))
        vibration[i] += ramp * rng.uniform(0.5, 2.0)
        # temperature lags behind vibration
        temperature[i] += max(0, ramp - 0.05) * rng.uniform(0.5, 2.0)
        # motor current slowly increases
        current[i] += ramp * rng.uniform(0.1, 0.8)
        # flow degrades slightly
        flow[i] -= ramp * rng.uniform(0.1, 1.0)
        # pressure becomes more variable (instability)
        pressure[i] += rng.normal(0, 0.05 + ramp*0.5)

    # Failure / anomaly event: spikes and marked labels
    anomaly_label = np.zeros(periods, dtype=int)
    failure_mode = [None] * periods
    fm = None
    if fail_start < periods:
        anomaly_label[fail_start: min(periods, fail_start+fail_len)] = 1
        fm = rng.choice([
            'bearing_wear','seal_leakage','cavitation','misalignment','flow_blockage','lubrication_issue','motor_overload'
        ])
        # apply acute changes during failure window
        vibration[fail_start:fail_start+fail_len] *= rng.uniform(1.5, 3.0)
        temperature[fail_start:fail_start+fail_len] += rng.uniform(2.0, 10.0)
        current[fail_start:fail_start+fail_len] *= rng.uniform(1.1, 1.8)
        flow[fail_start:fail_start+fail_len] *= rng.uniform(0.5, 0.9)
        for i in range(fail_start, min(periods, fail_start+fail_len)):
            failure_mode[i] = fm

    # Maintenance event: occurs after failure and resets some signals
    maintenance_event = [None] * periods
    if fail_start + fail_len + 5 < periods:
        maint_idx = fail_start + fail_len + int(rng.uniform(1, 5))
        maintenance_event[maint_idx] = True
        # simple reset: reduce vibration and temperature after maintenance
        for i in range(maint_idx, periods):
            vibration[i] -= rng.uniform(0.2, 1.0)
            temperature[i] -= rng.uniform(0.5, 2.0)
            current[i] -= rng.uniform(0.1, 0.5)

    # Introduce missing data and sensor drift
    missing_mask = rng.random(periods) < 0.01
    vibration[missing_mask] = np.nan

    # Build DataFrame
    df = pd.DataFrame(dict(
        timestamp=_time_index(start, periods, freq),
        asset_id=asset_id,
        asset_type=asset_type,
        vibration_rms=vibration,
        vibration_peak=np.nan_to_num(vibration) * rng.uniform(1.2, 2.2),
        temperature=temperature,
        pressure=pressure,
        flow_rate=flow,
        motor_current=current,
        operating_hours=np.arange(periods),
        anomaly_label=anomaly_label,
        failure_mode=failure_mode,
        maintenance_event=maintenance_event
    ))

    return df


def generate_and_save(output_path='data/synthetic/synthetic_dataset.csv',
                      assets=None, start='2025-01-01', periods=1440, freq='1T', seed=42):
    """Generate dataset for multiple assets and save to CSV.

    Parameters
    - output_path: relative path to save CSV
    - assets: list of asset ids (defaults P-101,P-102,C-201,C-202)
    - periods: number of time points per asset
    """
    if assets is None:
        assets = ['P-101','P-102','C-201','C-202']
    dfs = []
    for i, a in enumerate(assets):
        dfs.append(_simulate_asset(a, start, periods, freq, seed=seed+i))
    out = pd.concat(dfs, ignore_index=True)
    p = Path(output_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(p, index=False)
    return str(p)
