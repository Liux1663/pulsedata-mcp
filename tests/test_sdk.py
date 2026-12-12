"""Offline unit tests for pulsedata-mcp client, CLI and FastMCP server registration."""

from __future__ import annotations

import json
import unittest
from unittest.mock import patch

import httpx

from pulsedata.cli import main as cli_main
from pulsedata.client import PulseDataClient, PulseDataError
from pulsedata.mcp_server import (
    lookup_cve,
    lookup_fda_recall,
    lookup_sec_insider_trades,
    mcp,
    screen_ofac_sanctions,
    search_cisa_kev,
    search_fda_recalls,
    search_federal_grants,
)


def _mock_handler(request: httpx.Request) -> httpx.Response:
    path = request.url.path
    if path == "/api/search":
        if "insider" in request.url.host:
            return httpx.Response(200, json={"results": [{"ticker": "NVDA", "cik10": "0001045810"}]})
        if "recallradar" in request.url.host:
            return httpx.Response(200, json={"results": [{"recall_number": "H-0847-2026"}]})
        return httpx.Response(200, json={"results": [{"cve_id": "CVE-2024-3094", "isRansomware": True}]})
    if path == "/api/cve/CVE-2024-3094":
        return httpx.Response(200, json={"cveId": "CVE-2024-3094", "cvssScore": 10.0, "inCisaKev": True})
    if path == "/api/stock/NVDA":
        return httpx.Response(200, json={"ticker": "NVDA", "recentForm4Trades": [{"direction": "SELL"}]})
    if path == "/api/recall/H-0847-2026":
        return httpx.Response(200, json={"recallNumber": "H-0847-2026", "classification": "Class I"})
    if path == "/grants/api/search":
        return httpx.Response(200, json={"results": [{"opp_id": "361281"}]})
    if path == "/sanctions/api/search":
        return httpx.Response(200, json={"results": [{"ent_num": "53653"}]})
    if path == "/api/sample.csv":
        return httpx.Response(200, text="col1,col2\n1,2\n")
    return httpx.Response(404, json={"detail": "Not found"})


class TestPulseDataSDK(unittest.TestCase):
    def _client(self) -> PulseDataClient:
        return PulseDataClient(transport=httpx.MockTransport(_mock_handler))

    def test_client_endpoints(self) -> None:
        with self._client() as client:
            self.assertEqual(client.get_cve("cve-2024-3094")["cvssScore"], 10.0)
            self.assertEqual(client.search_cves("2026")["results"][0]["cve_id"], "CVE-2024-3094")
            self.assertEqual(client.get_insider_trades("nvda")["ticker"], "NVDA")
            self.assertEqual(client.search_stocks("NVDA")["results"][0]["ticker"], "NVDA")
            self.assertEqual(client.get_recall("h-0847-2026")["classification"], "Class I")
            self.assertEqual(client.search_recalls("Class")["results"][0]["recall_number"], "H-0847-2026")
            self.assertEqual(client.search_grants("AI")["results"][0]["opp_id"], "361281")
            self.assertEqual(client.screen_sanctions("Russia")["results"][0]["ent_num"], "53653")
            self.assertIn("col1,col2", client.sample_csv("cisa"))

    def test_validation_and_http_errors(self) -> None:
        with self._client() as client:
            with self.assertRaises(ValueError):
                client.get_cve("   ")
            with self.assertRaises(ValueError):
                client.sample_csv("unknown")  # type: ignore[arg-type]
            with self.assertRaises(PulseDataError):
                client.get_cve("CVE-9999-0000")

    def test_cli_and_mcp_tools(self) -> None:
        mock_transport = httpx.MockTransport(_mock_handler)

        def patched_factory(*args, **kwargs):
            kwargs["transport"] = mock_transport
            return PulseDataClient(*args, **kwargs)

        with patch("pulsedata.cli.PulseDataClient", side_effect=patched_factory):
            self.assertEqual(cli_main(["cve", "CVE-2024-3094"]), 0)
            self.assertEqual(cli_main(["insider", "NVDA"]), 0)
            self.assertEqual(cli_main(["recall", "H-0847-2026"]), 0)
            self.assertEqual(cli_main(["grants", "AI"]), 0)
            self.assertEqual(cli_main(["sanctions", "Russia"]), 0)
            self.assertEqual(cli_main(["sample", "sec"]), 0)

        with patch("pulsedata.mcp_server.PulseDataClient", side_effect=patched_factory):
            self.assertTrue(json.loads(search_cisa_kev("2026"))["results"])
            self.assertEqual(json.loads(lookup_cve("CVE-2024-3094"))["cvssScore"], 10.0)
            self.assertEqual(json.loads(lookup_sec_insider_trades("NVDA"))["ticker"], "NVDA")
            self.assertTrue(json.loads(search_fda_recalls("Class"))["results"])
            self.assertEqual(json.loads(lookup_fda_recall("H-0847-2026"))["recallNumber"], "H-0847-2026")
            self.assertTrue(json.loads(search_federal_grants("AI"))["results"])
            self.assertTrue(json.loads(screen_ofac_sanctions("Russia"))["results"])

        tool_names = {t.name for t in mcp._tool_manager.list_tools()}
        self.assertEqual(
            tool_names,
            {
                "search_cisa_kev",
                "lookup_cve",
                "lookup_sec_insider_trades",
                "search_fda_recalls",
                "lookup_fda_recall",
                "search_federal_grants",
                "screen_ofac_sanctions",
            },
        )


if __name__ == "__main__":
    unittest.main()
