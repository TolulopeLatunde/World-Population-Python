import csv
import json
from pathlib import Path

def summarise(rows):
    totals = {}
    seen = set()
    excluded = {}
    for row in rows:
        key = row["CCA3"]
        if not key or key in seen:
            raise ValueError("Missing or duplicate country code")
        seen.add(key)
        if not row["1970 Population"].strip() or not row["2022 Population"].strip():
            continent = row["Continent"]
            excluded[continent] = excluded.get(continent, 0) + 1
            continue
        a,b = int(row["1970 Population"]),int(row["2022 Population"])
        if min(a,b)<0:
            raise ValueError("Negative population")
        group = totals.setdefault(row["Continent"],[0,0])
        group[0]+=a
        group[1]+=b
    return [{"continent":k,"population_1970":totals[k][0] if k in totals else None,"population_2022":totals[k][1] if k in totals else None,"growth_pct":100*(totals[k][1]-totals[k][0])/totals[k][0] if k in totals and totals[k][0] else None,"excluded_incomplete_countries":excluded.get(k,0)} for k in sorted(totals.keys() | excluded.keys())]

if __name__ == "__main__":
    with (Path(__file__).parent/"Python Exploratory Data Analysis/world_population.csv").open(encoding="utf-8-sig",newline="") as f:
        print(json.dumps(summarise(csv.DictReader(f)),indent=2))
