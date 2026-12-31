# Virtual Sensor Interface Specification

**Project:** Sensor Monitor (simulated) — Task 01: Define interfaces  
**Version:** 1.0  
**Input basis:** supplied `practice-data.csv` and `data-dictionary.csv`

## 1. Record interface

The input is a CSV file with exactly these six columns, in this order:

| Field | Type | Unit / format | Contract |
|---|---|---|---|
| `sample_id` | string | — | Required, non-empty, preserved as text; unique within a file |
| `timestamp` | string | ISO 8601 date/time | Required; must include timezone (`Z` or UTC offset) |
| `sensor` | string | — | Required; one of `voltage`, `current`, `temperature` |
| `value` | number | Sensor-specific (below) | Required; finite numeric value, >= 0 |
| `threshold` | number | Same unit as `value` | Required; finite numeric value, >= 0 |
| `status` | string | — | Required; one of `open`, `pending`, `closed` |

### Sensor names and units

| `sensor` | Unit assigned by this project | Notes |
|---|---|---|
| `voltage` | volts (V) | Assumed unit; source dictionary does not specify a physical unit |
| `current` | amperes (A) | Assumed unit; source dictionary does not specify a physical unit |
| `temperature` | degrees Celsius (°C) | Assumed unit; source dictionary does not specify a physical unit |

**Important:** The supplied dictionary describes `value` and `threshold` only as fictional practice values. It does not state units, ranges, calibration, or threshold direction. The units above are explicit project assumptions for a coherent interface, not facts supplied by the source.

## 2. Interface behavior

- One CSV row represents one virtual sensor sample.
- `value` and `threshold` use the same unit selected by `sensor`.
- `threshold_exceeded` is derived as `value >= threshold` (high-side threshold assumption).
- Original six input fields are retained in the output; `unit` and `threshold_exceeded` are appended.
- Input data is not silently repaired. Missing or invalid required values cause validation failure.
- This is a file-based simulation interface; it does not connect to physical sensors or hardware.

## 3. Validation constraints

1. Header must match the six documented fields exactly and in order.
2. Required fields must not be blank or missing.
3. `sample_id` must be unique.
4. `timestamp` must parse as timezone-aware ISO 8601.
5. `sensor` and `status` must belong to the enumerations above.
6. `value` and `threshold` must be finite, non-negative numbers.

## 4. Example record

```csv
sample_id,timestamp,sensor,value,threshold,status
SAMPLE-DEMO-001,2026-01-01T08:00:00Z,voltage,42,60,open
```

Interpreted output: `unit=V`, `threshold_exceeded=false`.

## 5. Out of scope / limitations

No sensor calibration, hardware protocol, sampling rate, accuracy, physical range, alarm severity, or status-transition rules were supplied. They are not invented here. The threshold comparison is a documented demonstration rule only.
