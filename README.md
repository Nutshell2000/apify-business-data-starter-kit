# SpellzCode Apify Starter Kit (n8n, Python, Node.js & MCP)

Ready-to-run automation workflows, Python scripts, and Model Context Protocol (MCP) configs for official company registers, EU VAT/KYB compliance, Google Trends, ATS career jobs, SEC Form D funding, and no-login LinkedIn enrichment on [Apify](https://apify.com/spellzcode).

Every Actor is **pay-per-result** (no monthly rental). Empty lookups, invalid inputs, and refused pages are never charged. Apify's free **$5/month platform credit** covers ~2,500 Google Trends reports, ~1,666 Swedish Bolagsverket company lookups, ~1,250 EU VIES VAT checks, or ~2,500 LinkedIn profiles.

## Included Actors & Quick Links

| Use Case | Apify Actor | Free-Plan Rate | Free Browser Builder |
|---|---|---:|---|
| Google Trends (multi-country, custom dates, trending now) | [spellzcode/google-trends](https://apify.com/spellzcode/google-trends?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $2.00 / 1K | [Input Builder](https://spellzcode-apps.revmesh2074.workers.dev/apify/google-trends-bulk-api/) |
| Swedish Company Data (Bolagsverket + SCB, 6y accounts) | [spellzcode/sweden-company-register-lookup](https://apify.com/spellzcode/sweden-company-register-lookup?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $3.00 / 1K | [Org.nr Validator](https://spellzcode-apps.revmesh2074.workers.dev/apify/bolagsverket-api-swedish-company-data/) |
| Sweden New Companies & Lead Lists | [spellzcode/sweden-new-companies-leads](https://apify.com/spellzcode/sweden-new-companies-leads?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $3.00 / 1K | [Org.nr Validator](https://spellzcode-apps.revmesh2074.workers.dev/apify/bolagsverket-api-swedish-company-data/) |
| Nordic Company Register (Sweden, Norway Brreg, Finland PRH) | [spellzcode/nordic-company-register-lookup](https://apify.com/spellzcode/nordic-company-register-lookup?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $4.00 / 1K | [Org.nr Validator](https://spellzcode-apps.revmesh2074.workers.dev/apify/bolagsverket-api-swedish-company-data/) |
| EU VAT Bulk Validator (VIES: BTW, TVA, USt-ID) | [spellzcode/eu-vat-number-validator-vies](https://apify.com/spellzcode/eu-vat-number-validator-vies?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $4.00 / 1K | [VAT Pre-Validator](https://spellzcode-apps.revmesh2074.workers.dev/apify/eu-vat-bulk-vies-check/) |
| EU Company KYB (Register + VIES + US/EU/UN/UK Sanctions + LEI) | [spellzcode/eu-company-kyb-check](https://apify.com/spellzcode/eu-company-kyb-check?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $20.00 / 1K | [VAT Pre-Validator](https://spellzcode-apps.revmesh2074.workers.dev/apify/eu-vat-bulk-vies-check/) |
| Career Site Jobs API (311K+ direct ATS jobs) | [spellzcode/career-site-jobs-search](https://apify.com/spellzcode/career-site-jobs-search?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $2.00 / 1K | [Query Builder](https://spellzcode-apps.revmesh2074.workers.dev/apify/career-jobs-hiring-signals-api/) |
| Companies Hiring Now (B2B Hiring-Signal Leads) | [spellzcode/companies-hiring-now](https://apify.com/spellzcode/companies-hiring-now?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $5.00 / 1K | [Query Builder](https://spellzcode-apps.revmesh2074.workers.dev/apify/career-jobs-hiring-signals-api/) |
| LinkedIn Profile Enrichment (No Login / Cookies) | [spellzcode/linkedin-profile-data](https://apify.com/spellzcode/linkedin-profile-data?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $2.00 / 1K | [URL Cleaner](https://spellzcode-apps.revmesh2074.workers.dev/apify/linkedin-profile-enrichment-no-login/) |
| LinkedIn Champion Job-Change Alerts (No Login) | [spellzcode/linkedin-job-change-tracker](https://apify.com/spellzcode/linkedin-job-change-tracker?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $1.00 / 1K | [URL Cleaner](https://spellzcode-apps.revmesh2074.workers.dev/apify/linkedin-profile-enrichment-no-login/) |
| SEC Form D Startup Funding Leads | [spellzcode/sec-funding-rounds-tracker](https://apify.com/spellzcode/sec-funding-rounds-tracker?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $10.00 / 1K | [Filter Builder](https://spellzcode-apps.revmesh2074.workers.dev/apify/sec-form-d-startup-funding-api/) |
| Website Tech Stack Detector (Technographics) | [spellzcode/website-tech-stack-detector](https://apify.com/spellzcode/website-tech-stack-detector?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $3.00 / 1K | [Filter Builder](https://spellzcode-apps.revmesh2074.workers.dev/apify/sec-form-d-startup-funding-api/) |
| Bulk Email Verifier & List Cleaner (DNS/MX) | [spellzcode/bulk-email-list-cleaner](https://apify.com/spellzcode/bulk-email-list-cleaner?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $0.50 / 1K | [Email Pre-Cleaner](https://spellzcode-apps.revmesh2074.workers.dev/apify/bulk-email-verifier-cleaner/) |
| Nano Banana AI Image Generator API (No Key) | [spellzcode/nano-banana-ai-image-generator](https://apify.com/spellzcode/nano-banana-ai-image-generator?utm_source=github&utm_medium=starter_kit&utm_campaign=readme) | $0.005 / img + model | [Prompt Builder](https://spellzcode-apps.revmesh2074.workers.dev/apify/nano-banana-ai-image-api/) |

**Localized European tools & UK sponsor directory:** [Svenska (Bolagsverket)](https://spellzcode-apps.revmesh2074.workers.dev/apify/sv/bolagsverket-api/) · [Deutsch (USt-IdNr.)](https://spellzcode-apps.revmesh2074.workers.dev/apify/de/ust-id-bulk-pruefen/) · [Nederlands (BTW)](https://spellzcode-apps.revmesh2074.workers.dev/apify/nl/btw-nummer-bulk-controleren/) · [Français (TVA)](https://spellzcode-apps.revmesh2074.workers.dev/apify/fr/verifier-numero-tva-masse/) · [622 UK Licensed Visa Sponsors](https://spellzcode-apps.revmesh2074.workers.dev/apify/uk-visa-sponsor-jobs-sample/)

## 1. Ready-to-Import n8n Workflows (`n8n/`)

No community packages required — every workflow uses built-in n8n HTTP Request nodes against Apify's synchronous `run-sync-get-dataset-items` endpoint:

1. `n8n/01-google-trends-weekly-rising-queries.json` — Weekly multi-country Google Trends + rising queries monitor
2. `n8n/02-bolagsverket-new-swedish-companies.json` — Weekly newly registered Swedish AB companies from Bolagsverket
3. `n8n/03-eu-vat-kyb-sanctions-webhook.json` — Real-time Webhook for EU supplier KYB + VIES + 4-list sanctions screening
4. `n8n/04-companies-hiring-now-b2b-leads.json` — Daily B2B companies actively hiring target roles (with `monitorName` dedupe)
5. `n8n/05-linkedin-champion-job-changes.json` — Weekly LinkedIn job-change detector for CRM champions (no cookies)
6. `n8n/06-sec-form-d-funded-startups.json` — Daily newly funded US startups from SEC Form D filings
7. `n8n/07-bulk-email-list-hygiene.json` — Bulk email list syntax, disposable, and DNS/MX verification (~10,000 free/mo)
8. `n8n/08-nano-banana-bulk-product-images.json` — Batch AI product & marketing image generation (Nano Banana, no API key)

**Setup in n8n (30 seconds):**
1. Import any `.json` file from `n8n/` into n8n (`Workflows -> Import from File`).
2. Add a Header Auth credential or set `APIFY_TOKEN` in your n8n environment variables (`Authorization: Bearer <APIFY_TOKEN>`).
3. Click **Test workflow** — every workflow sets `maxTotalChargeUsd=1` as a built-in safety cap.

## 2. Python Quickstarts (`python/`)

```bash
pip install -r python/requirements.txt
export APIFY_TOKEN="apify_api_..."

python python/google_trends_multi_country_csv.py
python python/bolagsverket_bulk_financials.py
python python/eu_vat_vies_bulk_check.py
python python/companies_hiring_now_leads.py
```

## 3. Claude Desktop / Cursor / Windsurf MCP Config (`mcp/`)

Paste `mcp/claude-cursor-mcp.json` into your MCP client config and replace `YOUR_APIFY_TOKEN` with your Apify API token. Five flagship Actors also run in **Apify Standby Mode** with direct low-latency Streamable HTTP `/mcp` endpoints:
- `https://spellzcode--google-trends.apify.actor/mcp` (`get_google_trends`, `get_trending_searches`)
- `https://spellzcode--sweden-company-register-lookup.apify.actor/mcp` (`lookup_swedish_company`)
- `https://spellzcode--eu-vat-number-validator-vies.apify.actor/mcp` (`validate_eu_vat`)
- `https://spellzcode--eu-company-kyb-check.apify.actor/mcp` (`check_eu_company`, `validate_iban`)
- `https://spellzcode--career-site-jobs-search.apify.actor/mcp` (`search_career_site_jobs`)

## License

MIT
