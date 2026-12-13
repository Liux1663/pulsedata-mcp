# PulseData Open SDK & MCP Server (`pulsedata-mcp`)

[![Glama MCP Server](https://glama.ai/mcp/servers/Liux1663/pulsedata-mcp/badges/score.svg)](https://glama.ai/mcp/servers/Liux1663/pulsedata-mcp)
[![PyPI version](https://img.shields.io/pypi/v/pulsedata-mcp)](https://pypi.org/project/pulsedata-mcp/)

**Rated `A` on Glama (7 inspected tools)** — inspect capabilities or try all 7 tools online on the [Glama MCP Server Listing](https://glama.ai/mcp/servers/Liux1663/pulsedata-mcp) and [Glama MCP Inspector](https://glama.ai/mcp/inspector).

> **Need a custom Python scraper, batch PDF/Invoice-to-Excel `.exe` tool, Shopify API automation, or production FastAPI pipeline?**
> Direct fixed-price engineering by the author of `pulsedata-mcp` (`$95–$1,895`, full clean source ownership): **[Fixed Quote & Live Demos (`vulnpulse.asia/hire`)](https://vulnpulse.asia/hire)** · **[Order via Fiverr Escrow](https://www.fiverr.com/pulsedata_dev)**

Zero-API-key **Python SDK**, **CLI**, and **Model Context Protocol (MCP) Server** for official US government security, financial, healthcare & compliance feeds:

| Feed | Live Web Terminal | Zero-Key Tool / Method | Full Bulk CSV / Pro / SLA |
| :--- | :--- | :--- | :--- |
| **US CISA KEV + NVD + OSV CVEs** | [vulnpulse.asia](https://vulnpulse.asia) | `search_cves`, `get_cve` | [VulnPulse Pro ($19/mo)](https://vulnpulse.asia/pricing) |
| **US SEC Form 4 & XBRL (10,338 stocks)** | [insider.vulnpulse.asia](https://insider.vulnpulse.asia) | `search_stocks`, `get_insider_trades` | [InsiderPulse Pro ($19/mo)](https://insider.vulnpulse.asia/pricing) |
| **US FDA Drug/Food/Device Recalls (88k+)** | [RecallRadar](https://recallradar-pseo-saas.onrender.com) | `search_recalls`, `get_recall` | [RecallRadar Pro ($29/mo)](https://recallradar-pseo-saas.onrender.com/pricing) |
| **US Federal Grants & NIH/SBIR** | [GrantPulse](https://rapidapi-6in1-gateway.onrender.com/grants/) | `search_grants` | [GrantPulse Pricing](https://rapidapi-6in1-gateway.onrender.com/grants/pricing) |
| **US Treasury OFAC SDN Sanctions KYC** | [SanctionCheck](https://rapidapi-6in1-gateway.onrender.com/sanctions/) | `screen_sanctions` | [SanctionCheck Pricing](https://rapidapi-6in1-gateway.onrender.com/sanctions/pricing) |

---

## 1. 60-Second Python Quickstart

```bash
pip install pulsedata-mcp
# (or from GitHub source: pip install git+https://github.com/Liux1663/pulsedata-mcp.git)
```

```python
from pulsedata import PulseDataClient

with PulseDataClient() as client:
    # 1. Inspect actively exploited CVE + ransomware status
    cve = client.get_cve("CVE-2024-3094")
    print(cve["severity"], cve["cvssScore"], cve["inCisaKev"])

    # 2. Fetch SEC Form 4 cash insider buys & XBRL revenue/EPS
    nvda = client.get_insider_trades("NVDA")
    print(nvda["summary"], nvda["recentForm4Trades"][:2])

    # 3. Download a free 10-row sample CSV for Excel/Pandas
    csv_text = client.sample_csv("cisa")
```

Or directly from the terminal:

```bash
pulsedata cve CVE-2024-3094
pulsedata insider NVDA
pulsedata recall Salmonella
pulsedata grants AI
pulsedata sanctions Russia
```

---

## 2. Claude Desktop / Cursor / Windsurf MCP Setup

Give your AI coding or research assistant direct access to live CISA CVEs, SEC filings, FDA recalls, Federal Grants, and OFAC sanctions with **zero API key required** for starter queries:

```json
{
  "mcpServers": {
    "pulsedata": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/Liux1663/pulsedata-mcp", "pulsedata-mcp"]
    }
  }
}
```

Or if installed locally via `pip install git+https://github.com/Liux1663/pulsedata-mcp.git`:

```json
{
  "mcpServers": {
    "pulsedata": {
      "command": "pulsedata-mcp"
    }
  }
}
```

### Exposed MCP Tools
- `search_cisa_kev(query)` — search CISA KEV catalog by vendor, product or year
- `lookup_cve(cve_id)` — get CVSS score, ransomware status, BOD 22-01 due date & OSV fixed versions
- `lookup_sec_insider_trades(ticker)` — get latest Form 4 insider buys/sells & SEC XBRL revenue/EPS
- `search_fda_recalls(query)` — search US FDA food, drug & medical device recalls
- `lookup_fda_recall(recall_number)` — get lot/NDC codes, reason & distribution scope
- `search_federal_grants(query)` — search open & forecasted Grants.gov opportunities
- `screen_ofac_sanctions(query)` — screen entities against 19,635+ US Treasury OFAC SDN records

---

## 3. Custom Engineering Services (Direct or Fiverr Escrow)

Built and maintained directly by the author of `pulsedata-mcp` — fixed pricing, clean Git handoff, zero agency bloat:

| Service | Fixed Price | Direct Quote / Fiverr Escrow |
| :--- | :--- | :--- |
| **Batch PDF Invoice / Customs-to-Excel Tool (`.exe` GUI) & Python Scrapers** | `$95–$495` | [Order on Fiverr Escrow](https://www.fiverr.com/pulsedata_dev/build-a-custom-python-scraper-or-batch-pdf-to-excel-extractor) · [Direct Quote](https://vulnpulse.asia/hire) |
| **Shopify Admin API, Webhooks & Chargeback Evidence PDF Engines** | `$195–$1,195` | [Order on Fiverr Escrow](https://www.fiverr.com/pulsedata_dev/build-shopify-api-automations-webhooks-and-custom-backend-tools) · [Direct Quote](https://vulnpulse.asia/hire) |
| **Production FastAPI Backends, REST APIs & Live Ops Dashboards** | `$295–$1,895` | [Order on Fiverr Escrow](https://www.fiverr.com/pulsedata_dev/build-a-production-python-fastapi-backend-rest-api-or-dashboard) · [Direct Quote](https://vulnpulse.asia/hire) |
| **72-Hour Turnkey Compliance-in-a-Box (Private CISA + OFAC + FDA Pipelines)** | `$1,500–$2,900` | [Enterprise Spec](https://vulnpulse.asia/enterprise) · Email `support@vulnpulse.asia` |

---

## 4. Need Full Historical Archives, Bulk CSVs, or Commercial SLA?

- **Hosted 13,659-Row CSV Snapshot (One-Time, No Subscription)**: [Card / Alipay via Creem ($79 once)](https://www.creem.io/product/prod_1MUwG2ighoB02LIPmw9ZQd) · [PayPal / Apple Pay via Gumroad ($79 once)](https://liuxia5.gumroad.com/l/vkfyp)
- **Daily Auto-Synced Feed Snapshot**: [DAILY_RADAR.md](./DAILY_RADAR.md) *(auto-updated daily via GitHub Actions)*
- **Production n8n Automation Vault (4 Zero-Scraper JSON Bots)**: [Card / Alipay via Creem ($39 once)](https://www.creem.io/product/prod_NSdcURLOblF82z06rdLwE) · [PayPal / Apple Pay via Gumroad ($39 once)](https://liuxia5.gumroad.com/l/ozmrfl)
- **Custom SOC / Fund Feed Integration ($299 one-time setup)**: Email `support@vulnpulse.asia` (`SETUP`)
- **High-Throughput Commercial REST APIs**: [RapidAPI PulseData Suite](https://rapidapi.com/%E5%88%98%E9%91%AB/api/b2b-ecommerce-sec-ai-data-intelligence-suite)
- **Interactive API Docs & Postman Collections**:
  - https://vulnpulse.asia/api-docs
  - https://insider.vulnpulse.asia/api-docs
  - https://recallradar-pseo-saas.onrender.com/api-docs

<!-- mcp-name: io.github.Liux1663/pulsedata-mcp -->
