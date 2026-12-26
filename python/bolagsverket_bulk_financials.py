"""Fetch official Swedish company data & up to 6 years of annual reports (Bolagsverket + SCB).
Actor: https://apify.com/spellzcode/sweden-company-register-lookup ($3 / 1,000 companies; misses free)
Note: Annual reports cover ~540,000 SME digital filers; large groups are omitted.
"""
import os
import pandas as pd
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "companies": [
        "556703-7485",
        "SE556042722001",
        "5563418499",
    ],
    "includeAccounts": True,
    "checkVat": False,
}

run = client.actor("spellzcode/sweden-company-register-lookup").call(
    run_input=run_input,
    max_total_charge_usd=1.0,
)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

rows = [
    {
        "orgNr": r.get("companyId"),
        "vatNumber": r.get("vatNumber"),
        "name": r.get("name"),
        "status": r.get("companyStatus"),
        "revenue_SEK": r.get("revenue"),
        "profit_SEK": r.get("profitAfterFinancialItems"),
        "employees": r.get("employees"),
        "city": (r.get("address") or {}).get("city"),
    }
    for r in items
]

df = pd.DataFrame(rows)
df.to_csv("swedish_companies_bolagsverket.csv", index=False)
print(df.to_string(index=False))
