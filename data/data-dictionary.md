# Data Dictionary

Columns:
- timestamp: ISO 8601 timestamp
- asset_id: string, e.g., P-101, C-201
- asset_type: 'pump' or 'compressor'
- vibration_rms: root-mean-square vibration (mm/s or m/s^2 units)
- vibration_peak: peak vibration
- temperature: bearing or oil temperature (°C)
- pressure: process pressure (bar or psi)
- flow_rate: process flow (m3/h or L/s)
- motor_current: electrical current (A)
- operating_hours: cumulative runtime
- speed_rpm: shaft speed (optional)
- oil_temperature: oil temperature (°C, optional)
- anomaly_label: synthetic label (0 normal, 1 anomaly)
- failure_mode: synthetic failure mode text (optional)
- maintenance_event: timestamp or flag when maintenance occurred

Notes:
- All synthetic data must be clearly labelled as synthetic.
- Units are illustrative; specify units used when generating synthetic data.
