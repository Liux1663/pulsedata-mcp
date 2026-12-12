"""Lightweight synchronous client wrapping PulseData Labs public JSON & CSV endpoints."""

from __future__ import annotations

from typing import Any, Literal
from urllib.parse import quote

import httpx

ENDPOINTS: dict[str, str] = {
    "vulnpulse": "https://vulnpulse.asia",
    "insiderpulse": "https://insider.vulnpulse.asia",
    "recallradar": "https://recallradar-pseo-saas.onrender.com",
    "grantpulse": "https://rapidapi-6in1-gateway.onrender.com/grants",
    "sanctioncheck": "https://rapidapi-6in1-gateway.onrender.com/sanctions",
}


class PulseDataError(RuntimeError):
    """Raised when an upstream PulseData endpoint returns a network or HTTP error."""


class PulseDataClient:
    """Zero-key Python client for CISA KEV, SEC Form 4, openFDA, Grants.gov & OFAC SDN."""

    def __init__(
        self,
        timeout: float = 20.0,
        rapidapi_key: str | None = None,
        transport: httpx.BaseTransport | None = None,
        endpoints: dict[str, str] | None = None,
    ) -> None:
        self.endpoints = {**ENDPOINTS, **(endpoints or {})}
        headers = {"User-Agent": "pulsedata-mcp/0.1.0", "Accept": "application/json"}
        if rapidapi_key:
            headers["X-RapidAPI-Key"] = rapidapi_key.strip()
        self._client = httpx.Client(
            timeout=timeout,
            headers=headers,
            follow_redirects=True,
            transport=transport,
        )

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> PulseDataClient:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _get(self, service: str, path: str, params: dict[str, str] | None = None, expect_json: bool = True) -> Any:
        base = self.endpoints[service].rstrip("/")
        url = f"{base}{path}"
        try:
            resp = self._client.get(url, params=params)
            resp.raise_for_status()
            return resp.json() if expect_json else resp.text
        except httpx.HTTPError as exc:
            raise PulseDataError(f"Request to {url} failed: {exc}") from exc

    @staticmethod
    def _require_query(value: str, label: str) -> str:
        clean = value.strip()
        if not clean:
            raise ValueError(f"{label} must be a non-empty string.")
        return clean

    # --- CISA KEV / NVD / OSV (VulnPulse) ---

    def search_cves(self, query: str = "2026") -> dict[str, Any]:
        """Search actively exploited US CISA KEV vulnerabilities by CVE, vendor or year."""
        return self._get("vulnpulse", "/api/search", params={"q": query.strip()})

    def get_cve(self, cve_id: str) -> dict[str, Any]:
        """Fetch live CVSS, ransomware flag, patch deadline and OSV packages for a CVE ID."""
        clean = self._require_query(cve_id, "cve_id").upper()
        return self._get("vulnpulse", f"/api/cve/{quote(clean, safe='')}")

    # --- SEC EDGAR Form 4 & XBRL (InsiderPulse) ---

    def search_stocks(self, query: str) -> dict[str, Any]:
        """Search 10,338+ US SEC public companies by ticker or company name."""
        clean = self._require_query(query, "query")
        return self._get("insiderpulse", "/api/search", params={"q": clean})

    def get_insider_trades(self, ticker: str) -> dict[str, Any]:
        """Fetch XBRL financials and latest SEC Form 4 executive cash buys/sells for a ticker."""
        clean = self._require_query(ticker, "ticker").upper()
        return self._get("insiderpulse", f"/api/stock/{quote(clean, safe='')}")

    # --- US FDA Drug / Food / Device Recalls (RecallRadar) ---

    def search_recalls(self, query: str = "Class") -> dict[str, Any]:
        """Search US FDA Class I/II/III food, drug and medical device recalls."""
        return self._get("recallradar", "/api/search", params={"q": query.strip()})

    def get_recall(self, recall_number: str) -> dict[str, Any]:
        """Fetch official FDA recall reason, recalling firm, lot code info and distribution scope."""
        clean = self._require_query(recall_number, "recall_number").upper()
        return self._get("recallradar", f"/api/recall/{quote(clean, safe='')}")

    # --- US Federal Grants & OFAC Sanctions ---

    def search_grants(self, query: str = "AI") -> dict[str, Any]:
        """Search open and forecasted US Federal Grants & NIH/SBIR opportunities."""
        clean = self._require_query(query, "query")
        return self._get("grantpulse", "/api/search", params={"q": clean})

    def screen_sanctions(self, query: str) -> dict[str, Any]:
        """Screen counterparties, vessels or programs against 19,635+ US Treasury OFAC SDN entities."""
        clean = self._require_query(query, "query")
        return self._get("sanctioncheck", "/api/search", params={"q": clean})

    # --- Free 10-Row Sample CSV Downloads ---

    def sample_csv(self, product: Literal["cisa", "sec", "fda"] = "cisa") -> str:
        """Download a 10-row UTF-8 sample CSV for schema verification without authentication."""
        service_map = {"cisa": "vulnpulse", "sec": "insiderpulse", "fda": "recallradar"}
        if product not in service_map:
            raise ValueError("product must be one of: cisa, sec, fda")
        return self._get(service_map[product], "/api/sample.csv", expect_json=False)
