"""Update DAILY_RADAR.md with live CISA KEV CVEs, US FDA Recalls & Federal Grants (stdlib only)."""

from __future__ import annotations

import datetime as dt
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT_FILE = ROOT / "DAILY_RADAR.md"


def _fetch_json(url: str) -> list[dict]:
    req = urllib.request.Request(url, headers={"User-Agent": "pulsedata-mcp-daily-bot/1.0"})
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return list(data.get("results") or [])


def main() -> int:
    cves = _fetch_json("https://vulnpulse.asia/api/search?q=2026")[:8]
    recalls = _fetch_json("https://recallradar-pseo-saas.onrender.com/api/search?q=Class")[:6]
    grants = _fetch_json("https://rapidapi-6in1-gateway.onrender.com/grants/api/search?q=AI")[:5]

    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    lines = [
        "# Daily Official US Security, FDA & Federal Grants Radar",
        "",
        f"> Auto-synced from [VulnPulse](https://vulnpulse.asia), [RecallRadar](https://recallradar-pseo-saas.onrender.com), [InsiderPulse](https://insider.vulnpulse.asia), and [GrantPulse](https://rapidapi-6in1-gateway.onrender.com/grants/) | Latest snapshot: **{today} UTC**",
        "> Query all feeds without an API key via `pulsedata-mcp`: `pip install git+https://github.com/Liux1663/pulsedata-mcp.git`",
        "",
        "## 1. Latest Actively Exploited US CISA KEV CVEs",
        "| CVE ID | Vendor | Product | Date Added | Ransomware | Live Advisory |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for c in cves:
        cid = c.get("cve_id", "")
        ransom = "YES" if (c.get("isRansomware") or c.get("ransomware")) else "Exploited"
        lines.append(
            f"| `{cid}` | {c.get('vendor', '-')} | {c.get('product', '-')} | {c.get('date_added', '-')} | {ransom} | [Details](https://vulnpulse.asia/cve/{cid}) |"
        )

    lines.extend([
        "",
        "- Free 10-row CISA CSV sample: https://vulnpulse.asia/api/sample.csv",
        "- Interactive API & Postman Docs: https://vulnpulse.asia/api-docs",
        "",
        "## 2. Recent US FDA Recall Enforcement Highlights",
        "| Recall # | Recalling Firm | Category | Class | Report Date | Details |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ])
    for r in recalls:
        rn = r.get("recall_number", "")
        lines.append(
            f"| `{rn}` | {r.get('firm', '-')} | {r.get('category', '-')} | {r.get('classification', '-')} | {r.get('report_date', '-')} | [Audit](https://recallradar-pseo-saas.onrender.com/recall/{rn}) |"
        )

    lines.extend([
        "",
        "- Free 10-row FDA CSV sample: https://recallradar-pseo-saas.onrender.com/api/sample.csv",
        "",
        "## 3. Open US Federal Grants & NIH/SBIR Highlights",
        "| Opp # | Agency | Title | Closes | Link |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ])
    for g in grants:
        oid = g.get("opp_id", "")
        title = str(g.get("title", "-")).replace("|", "/")[:90]
        lines.append(
            f"| `{g.get('opp_number', '-')}` | {g.get('agency_code', '-')} | {title} | {g.get('close_date', '-')} | [View](https://rapidapi-6in1-gateway.onrender.com/grants/grant/{oid}) |"
        )

    lines.extend([
        "",
        "---",
        "Need 10,338+ US SEC Form 4 insider trades (`https://insider.vulnpulse.asia/api/sample.csv`) or full offline CSVs? See [README.md](./README.md).",
        "",
    ])

    new_body = "\n".join(lines)
    OUT_FILE.write_text(new_body, encoding="utf-8")
    print(f"DAILY_RADAR.md updated ({len(cves)} CVEs, {len(recalls)} recalls, {len(grants)} grants)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
