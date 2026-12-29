# World-Population-Python

Reproducible continent-level population totals and weighted growth from the existing historical 1970–2022 CSV. Country codes are validated for uniqueness and populations for non-negativity. Growth is calculated from aggregate populations, not averaged country percentages. Historical snapshot only; source provenance and coverage remain unverified.

## Reproduce

Requires Python 3.12; no external dependencies.

```sh
python analyse.py
python -m unittest discover -s tests
```

Automated checks run on GitHub Actions. Original exploratory assets are retained.

## Missing data
Growth and endpoint totals use matched complete country records only. Incomplete records are excluded from both endpoints and counted by continent; totals therefore represent covered countries, not necessarily the entire continent. Missing values are never replaced with zero.
