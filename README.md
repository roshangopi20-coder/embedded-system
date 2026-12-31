# Sensor Monitor (Simulated) — Interface Definition

A small, reproducible Python project for the Embedded Systems Internship Task 01, **Define interfaces**.

## What is included
- `INTERFACE_SPEC.md` — virtual sensor interface, field types, units, assumptions and constraints.
- `data/practice-data.csv` — unchanged supplied practice input.
- `data/data-dictionary.csv` — unchanged supplied dictionary.
- `data/validation-template-original.csv` — unchanged supplied validation template.
- `src/sensor_monitor.py` — CSV contract validator and demonstration processor.
- `output/sensor-monitor-output.csv` — validated input plus derived unit and threshold flag.
- `evidence/validation-results.csv` and `evidence/validation-log.txt` — three validation cases and observed evidence.

## Requirements
- Python 3.9 or later
- No third-party packages

## Run
From the repository root:

```bash
python src/sensor_monitor.py data/practice-data.csv -o output/sensor-monitor-output.csv
```

A valid input prints JSON with `valid: true` and writes the output CSV. Invalid input prints the errors and exits with status 1 without writing a successful output.

## Original-to-output workflow
1. Keep the supplied CSV and dictionary unchanged in `data/`.
2. Read the six documented fields.
3. Validate required fields, enumerations, timestamp, uniqueness and numeric constraints.
4. For valid rows, append `unit` and `threshold_exceeded` to the original six fields.
5. Review the recorded test evidence.

## Assumptions and decisions
- The supplied dictionary does not define physical units. For this interface only, `voltage` is V, `current` is A and `temperature` is °C.
- Both `value` and `threshold` use the unit associated with `sensor`.
- `threshold_exceeded` means `value >= threshold`; this is a documented high-side comparison assumption.
- `status` is treated as a categorical label, not recalculated.
- Blank values are errors; they are not replaced with zero or guessed values.
- Constraint test data is synthetic and labeled as such.

## Validation summary
Three cases are included: supplied normal dataset, empty input, and a synthetic negative-value constraint violation. See `evidence/validation-results.csv` and `evidence/validation-log.txt`.

## Limitations
This is a simulated CSV interface, not a hardware driver. No physical sensor, calibration, supported physical range, sampling cadence, transport protocol, or status workflow was provided. The selected units and threshold direction are assumptions and should be confirmed before any real deployment.

## Safety / data handling
Only the supplied fictional practice data and clearly labeled synthetic validation data are used. No credentials, personal information, production services, or real sensor devices are involved.
