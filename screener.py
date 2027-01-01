"""Reproducible evidence-based research screen (not an investment recommendation).
No dependencies: Python 3.10+ standard library.
"""
import csv
import json
from pathlib import Path
from collections import Counter
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
LANES = ("Diligence queue", "Watchlist", "Benchmark", "Investment precedents", "Exclude / monitor M&A")
SEGMENTS = ("Enterprise CX agents", "Commerce CX", "Voice AI", "Agent assist & QA")
AS_OF = "2027-01-01"

def load_companies(path=ROOT / "data" / "companies.csv"):
    with Path(path).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    names = set()
    for row in rows:
        name = row["company"]
        if not name or name.casefold() in names:
            raise ValueError(f"Duplicate or empty company: {name!r}")
        names.add(name.casefold())
        if row["lane"] not in LANES or row["segment"] not in SEGMENTS:
            raise ValueError(f"Invalid category: {name}")
        if row["signal"] not in {"measured_named", "named", "measured_anonymous", "unverified"}:
            raise ValueError(f"Unknown evidence signal: {name}")
        if row["theme_fit"] not in {"direct", "adjacent"} or row["deployment"] not in {"deployed", "product_only"}:
            raise ValueError(f"Unrecognized screening field: {name}")
        for key in ("evidence_url", "capital_url", "additional_url"):
            value = row[key]
            if (key == "evidence_url" or value) and (urlparse(value).scheme != "https" or not urlparse(value).netloc):
                raise ValueError(f"Invalid source URL for {name}: {key}")
        if row["capital_amount_usd_m"]:
            if not row["capital_url"] or float(row["capital_amount_usd_m"]) <= 0:
                raise ValueError(f"Missing capital evidence for {name}")
        if row["capital_year"] and not 2000 <= int(row["capital_year"]) <= int(AS_OF[:4]):
            raise ValueError(f"Invalid year for {name}")
    return rows

def score(row):
    """Score public evidence and thematic proximity; no private finance is estimated."""
    amount = float(row["capital_amount_usd_m"]) if row["capital_amount_usd_m"] else None
    year = int(row["capital_year"]) if row["capital_year"] else None
    components = {
        "Theme proximity": 30 if row["theme_fit"] == "direct" else 20,
        "Customer evidence": {"measured_named":30, "named":20, "measured_anonymous":10, "unverified":0}[row["signal"]],
        "Deployment specificity": 10 if row["deployment"] == "deployed" else 0,
        "Capital context": 20 if amount is not None and 15 <= amount <= 50 else 10 if amount is not None else 5 if row["capital_url"] else 0,
        "Capital source freshness": 10 if year and year >= 2025 else 5 if year and year >= 2022 else 0
    }
    return components

def screen(rows):
    ranked = []
    for row in rows:
        comp = score(row)
        ranked.append({**row, "score":sum(comp.values()), "components":comp,
                       "priority_eligible":row["lane"] == "Diligence queue"})
    return sorted(ranked, key=lambda r:(LANES.index(r["lane"]), -r["score"], r["company"].casefold()))

def build():
    rows = screen(load_companies())
    stylesheet = (ROOT / "vendor" / "neobrutalismcss-1.0.0.css").read_text(encoding="utf-8")
    template = (ROOT / "dashboard_template.html").read_text(encoding="utf-8")
    output = ROOT / "data" / "screened_companies.csv"
    fields = [k for k in rows[0] if k != "components"] + ["score_theme","score_customer","score_deployment","score_capital","score_freshness"]
    with output.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields)
        w.writeheader()
        for row in rows:
            base={k:v for k,v in row.items() if k != "components"}
            base.update(zip(fields[-5:],row["components"].values()))
            w.writerow(base)
    payload = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
    dashboard = template.replace("__NEOBRUTALISM_CSS__", stylesheet).replace("__COMPANY_DATA__", payload)
    (ROOT / "dashboard.html").write_text(dashboard, encoding="utf-8")
    print(f"Built {len(rows)} records from {len(set(r['segment'] for r in rows))} segments")
    print("Lanes:",dict(Counter(r["lane"] for r in rows)))
    print("Diligence queue:")
    for row in rows:
        if row["priority_eligible"]:
            print(f"  {row['score']:>3}  {row['company']}")

if __name__ == "__main__":
    build()
