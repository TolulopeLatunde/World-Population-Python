# Population change by continent

This analysis uses a historical 1970–2022 CSV to calculate population totals and growth by continent. The script checks for duplicate country codes and negative populations, then calculates growth from the combined population at each endpoint. Source provenance and coverage need verification.

## Run the analysis

Requires Python 3.12; no external dependencies.

```sh
python analyse.py
python -m unittest discover -s tests
```

GitHub Actions runs the same checks.

## Missing data
Growth calculations use the same countries at both endpoints. A country missing either value is counted as excluded, so the totals describe the countries with complete records. Missing values stay missing.
