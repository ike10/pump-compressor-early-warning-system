"""Map sensor patterns to maintenance recommendations."""

MAINTENANCE_RULES = [
    {
        'condition': 'vibration_high_and_temp_rising',
        'recommendation': 'Inspect bearing condition, lubrication, and alignment.'
    },
    {
        'condition': 'pressure_unstable_and_flow_drop',
        'recommendation': 'Check for cavitation, blockage, or seal issues.'
    }
]
