# Pump & Compressor Early Warning System — Project Brief

## Title
Pump & Compressor Early Failure Warning System

## Problem Statement
Pumps and compressors are critical rotating assets across oil & gas, marine, power, and industrial sectors. Unexpected failures lead to downtime, safety risks, and financial loss. This project demonstrates how multivariate sensor data can be used to detect early signs of degradation, estimate asset health, and provide maintenance actions.

## Target audience
- Reliability engineers
- Maintenance managers
- Condition monitoring and service companies

## Asset types
- Pump: P-101, P-102
- Compressor: C-201, C-202

## Sensor variables
See data/data-dictionary.md

## Failure modes
- Pumps: bearing wear, seal leakage, cavitation, misalignment, blocked inlet, lubrication degradation, motor overload
- Compressors: bearing degradation, overheating, pressure instability, abnormal current draw, flow restriction, valve leakage, lubrication issue

## Assumptions
- Data is synthetic and labelled as such.
- Operating conditions can change; models should be robust to context.

## Expected outputs
- Early warning alerts
- Asset health scores
- Fault-driver explanations
- Transfer-entropy / directional influence analysis (prototype)
- Maintenance recommendations

## Success criteria
- Alerts precede simulated failure events by a measurable lead time
- Health score aligns with degradation periods
- Recommendations are actionable and mapped to signals

## Limitations
- Synthetic dataset is a proxy and not a substitute for client field data

## Next steps
- Phase 2: generate synthetic dataset
- Phase 3: EDA and feature engineering
