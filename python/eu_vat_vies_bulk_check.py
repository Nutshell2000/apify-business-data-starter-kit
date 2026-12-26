"""Bulk validate EU VAT numbers (BTW, TVA, USt-ID) live against European Commission VIES.
Actor: https://apify.com/spellzcode/eu-vat-number-validator-vies ($4 / 1,000 VATs; invalid/timeouts free)
"""
import os
import pandas as pd
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    "vatNumbers": [
        "SE556703748501",
        "DE811907980",
        "FR40303265045",
        "NL820646660B01",
    ]
}

run = client.actor("spellzcode/eu-vat-number-validator-vies").call(
    run_input=run_input,
    max_total_charge_usd=1.0,
)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
df = pd.DataFrame(items)
df.to_csv("eu_vat_vies_results.csv", index=False)
print(df[["vatNumber", "valid", "name", "result"]].to_string(index=False))
