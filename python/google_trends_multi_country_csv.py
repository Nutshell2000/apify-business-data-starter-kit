"""Export multi-country Google Trends interest + rising queries to CSV via Apify.
Actor: https://apify.com/spellzcode/google-trends ($2 / 1,000 reports; $5 free credit = ~2,500 reports)
"""
import os
import pandas as pd
from apify_client import ApifyClient

token = os.environ["APIFY_TOKEN"]
client = ApifyClient(token)

run_input = {
    "keywords": ["chatgpt", "claude", "gemini"],
    "countries": ["US", "GB", "DE"],
    "timeRange": "past-90-days",
    "searchType": "web",
    "includeRegions": True,
    "includeRelatedQueries": True,
}

run = client.actor("spellzcode/google-trends").call(
    run_input=run_input,
    max_total_charge_usd=1.0,
)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())

summary = [
    {
        "keyword": r.get("keyword"),
        "geo": r.get("geo"),
        "average": r.get("average"),
        "peak": r.get("peak"),
        "peakDate": r.get("peakDate"),
        "latest": r.get("latest"),
        "topRising": ", ".join(
            q.get("query", "")
            for q in ((r.get("relatedQueries") or {}).get("rising") or [])[:5]
        ),
    }
    for r in items
]

df = pd.DataFrame(summary)
df.to_csv("google_trends_multi_country.csv", index=False)
print(df.to_string(index=False))
