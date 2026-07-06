# Methodology

This project follows an end-to-end predictive maintenance methodology:

1. Data design and generation (synthetic) — create realistic multivariate time-series representing pumps and compressors.
2. Exploratory data analysis — visualize trends, distributions, missingness, and event timelines.
3. Feature engineering — rolling statistics, lag features, and sensor-fusion composites.
4. Baseline rules — static thresholds to compare to ML approaches.
5. Anomaly detection — Isolation Forest baseline plus optional advanced models.
6. Health scoring — explainable composite health score (0-100).
7. Fault propagation — transfer entropy or lag-correlation proxy to infer directional influence.
8. Recommendation engine — map signals to maintenance actions.
9. Dashboard — Streamlit interactive visualization for stakeholders.
10. Reporting — technical and executive deliverables.
