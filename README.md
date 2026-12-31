# Data Quality Audit Agent

Profiles tabular data: missing rates, exact duplicates, IQR outliers and a weighted quality score with grade.

Part of Prat's research/data agent series (batch A4, 2026-12-30). Mock LLM/corpus
by default: everything runs offline with the Python standard library only.
Outward actions (alerts, publishing) are approval-gated where present, and
every run emits an `audit` trail in its output.

## Run

```bash
python3 main.py --demo
python3 -m unittest discover -s tests -v
```

## Sample output (real run, 2026-12-30)

```
{
  "columns": {
    "sensor": {
      "missing_pct": 0.0
    },
    "temp": {
      "missing_pct": 16.7,
      "outliers": [
        95.0
      ],
      "mean": 41.64
    },
    "hum": {
      "missing_pct": 16.7,
      "outliers": [],
      "mean": 59.8
    }
  },
  "duplicates": 1,
  "score": 73.9,
  "grade": "C",
  "audit": [
    "IQR outlier rule",
    "score penalises missing/dupes/outliers"
  ]
}
```

## Files

- `data_quality_audit_agent.py` — core logic
- `main.py` — CLI
- `sample_rows.json` — sample input
- `tests/test_data_quality_audit_agent.py` — unit tests (7 passing)
- `REPORT.md` — build report
