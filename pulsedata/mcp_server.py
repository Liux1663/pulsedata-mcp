"""Official Model Context Protocol (MCP) stdio server for PulseData Labs official feeds."""

from __future__ import annotations

import json
from typing import Any

from mcp.server.fastmcp import FastMCP

from pulsedata.client import PulseDataClient

mcp = FastMCP(
    name="pulsedata",
    website_url="https://vulnpulse.asia",
    instructions=(
        "Query live structured US government feeds with zero API key needed for starter lookups: "
        "CISA KEV zero-days (VulnPulse), SEC Form 4 insider trading (InsiderPulse), "
        "openFDA product recalls (RecallRadar), Grants.gov federal funding (GrantPulse), "
        "and US Treasury OFAC SDN sanctions screening (SanctionCheck)."
    ),
)


def _dump(payload: Any) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=False)


@mcp.tool()
def search_cisa_kev(query: str = "2026") -> str:
    """Search actively exploited US CISA KEV vulnerabilities by CVE ID, vendor, product or year."""
    with PulseDataClient() as client:
        return _dump(client.search_cves(query))


@mcp.tool()
def lookup_cve(cve_id: str) -> str:
    """Get CVSS score, ransomware status, BOD 22-01 patch due date and OSV packages for a CVE ID."""
    with PulseDataClient() as client:
        return _dump(client.get_cve(cve_id))


@mcp.tool()
def lookup_sec_insider_trades(ticker: str) -> str:
    """Get latest SEC Form 4 executive cash buys/sells and XBRL revenue/EPS for a US stock ticker."""
    with PulseDataClient() as client:
        return _dump(client.get_insider_trades(ticker))


@mcp.tool()
def search_fda_recalls(query: str = "Class") -> str:
    """Search official US FDA Class I, II and III food, drug and medical device recalls."""
    with PulseDataClient() as client:
        return _dump(client.search_recalls(query))


@mcp.tool()
def lookup_fda_recall(recall_number: str) -> str:
    """Get complete reason, recalling firm, lot/NDC code info and status for an FDA recall number."""
    with PulseDataClient() as client:
        return _dump(client.get_recall(recall_number))


@mcp.tool()
def search_federal_grants(query: str = "AI") -> str:
    """Search live open and forecasted US federal funding opportunities from Grants.gov."""
    with PulseDataClient() as client:
        return _dump(client.search_grants(query))


@mcp.tool()
def screen_ofac_sanctions(query: str) -> str:
    """Screen a company, person, vessel or program name against US Treasury OFAC SDN entities."""
    with PulseDataClient() as client:
        return _dump(client.screen_sanctions(query))


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
