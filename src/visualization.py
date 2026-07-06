"""Plotly visualization helpers for dashboard."""
import plotly.express as px


def timeseries(df, x='timestamp', y='value', color='asset_id'):
    return px.line(df, x=x, y=y, color=color)
