"""Helpers to load raw and processed data."""
import pandas as pd
from pathlib import Path


def load_raw(path: str):
    p = Path(path)
    if p.suffix == '.csv':
        return pd.read_csv(p)
    raise ValueError('Unsupported format')
