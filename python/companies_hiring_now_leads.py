"""Pull B2B leads of companies actively hiring target roles across 6,300+ ATS career sites.
Actor: https://apify.com/spellzcode/companies-hiring-now ($5 / 1,000 companies; deduped via monitorName)
"""
import os
import pandas as pd
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "hiringFor": ["Account Executive", "Sales Engineer", "RevOps"],
    "locations": ["United States", "United Kingdom"],
    "postedWithinDays": 14,
    "minMatchingRoles": 2,
    "maxCompanies": 50,
    "monitorName": "weekly-sales-hiring-leads",
}

run = client.actor("spellzcode/companies-hiring-now").call(
    run_input=run_input,
    max_total_charge_usd=1.0,
)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
df = pd.DataFrame(items)
df.to_csv("companies_hiring_now.csv", index=False)
print(df[["company", "matchingRoles", "totalOpenRoles", "careersUrl"]].head(15).to_string(index=False))
