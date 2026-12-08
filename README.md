# globalvisions-data (Zero-Dependency Python CLI & SDK)

Instant Python CLI and SDK for **[Global Visions Agent Data APIs](https://globalvisions.it/agent-data/)** and free compliance/GEO auditors — zero third-party dependencies (pure Python stdlib).

## Quickstart

```bash
pip install git+https://github.com/lrnzsp/globalvisions-data-cli.git

# 1. Free 10-point AI Agent Readiness & llms.txt audit
gv-data audit https://globalvisions.it

# 2. Free EU AI Act risk classification (Regulation (EU) 2024/1689)
gv-data eu-ai-act "Support Copilot" --domain customer_support_chatbot

# 3. Free live OSV.dev CVE dependency scan
gv-data sbom package.json

# 4. Free live previews of all 10 data feeds (Polymarket, EU TED, SEC EDGAR, DeFiLlama, ECB FX...)
gv-data pod prediction-arb --preview
```

## Python SDK Example

```python
from globalvisions_data import GlobalVisionsClient

client = GlobalVisionsClient(api_key="gv_live_YOUR_KEY")  # From €0.99 / 15 calls at globalvisions.it/agent-data
print(client.audit_site("https://stripe.com")["score"])
print(client.fetch_pod("prediction-arb", limit=5))
```

## Run Hosted on Apify Store (Pay-Per-Event)

Run these tools serverless on Apify with zero API key setup (**[apify.com/lrnz](https://apify.com/lrnz)**):
- **EU TED Tenders Intelligence (`$0.01/event`):** https://apify.com/lrnz/aoe-eu-ted-tenders-intelligence
- **Polymarket Mispricing Scanner (`$0.01/event`):** https://apify.com/lrnz/globalvisions-polymarket-mispricing-scanner
- **AI Agent Readiness & GEO Auditor (`$0.05/event`):** https://apify.com/lrnz/ai-agent-readiness-geo-auditor
- **EU AI Act Article 50 Classifier (`$0.05/event`):** https://apify.com/lrnz/eu-ai-act-article-50-classifier
- **EU CRA SBOM & CVE Auditor (`$0.05/event`):** https://apify.com/lrnz/eu-cra-sbom-cve-auditor

## Ecosystem Links
- **10 Live APIs (from €0.99):** https://globalvisions.it/agent-data/
- **MCP Server (16 tools, Glama listed):** https://glama.ai/mcp/servers/lrnzsp/globalvisions-agent-data-mcp
- **n8n Community Node:** https://github.com/lrnzsp/n8n-nodes-globalvisions-agent-data
- **GitHub Action (GEO & EU CRA CI):** https://github.com/lrnzsp/globalvisions-compliance-action

## License
MIT © Global Visions OÜ
