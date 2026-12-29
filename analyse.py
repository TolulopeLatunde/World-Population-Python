import csv
import json
from pathlib import Path

def summarise(rows):
    totals = {}
    seen = set()
    for row in rows:
        key = row["CCA3"]
        if not key or key in seen:
            raise ValueError("Missing or duplicate country code")
        seen.add(key)
        a,b = int(row["1970 Population"]),int(row["2022 Population"])
        if min(a,b)<0:
            raise ValueError("Negative population")
        group = totals.setdefault(row["Continent"],[0,0])
        group[0]+=a
        group[1]+=b
    return [{"continent":k,"population_1970":a,"population_2022":b,"growth_pct":100*(b-a)/a if a else None} for k,(a,b) in sorted(totals.items())]

if __name__ == "__main__":
    with (Path(__file__).parent/"Python Exploratory Data Analysis/world_population.csv").open(encoding="utf-8-sig",newline="") as f:
        print(json.dumps(summarise(csv.DictReader(f)),indent=2))
