"""Command-line interface for quick developer testing against PulseData APIs."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from pulsedata.client import PulseDataClient, PulseDataError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="pulsedata",
        description="Zero-key CLI for CISA KEV CVEs, SEC Form 4, FDA Recalls, Grants.gov & OFAC SDN.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_cve = sub.add_parser("cve", help="Lookup a CVE ID or search CISA KEV")
    p_cve.add_argument("target", help="CVE ID (e.g. CVE-2024-3094) or search keyword")

    p_sec = sub.add_parser("insider", help="Lookup SEC Form 4 insider trades by US ticker")
    p_sec.add_argument("ticker", help="US stock ticker (e.g. NVDA, AAPL)")

    p_fda = sub.add_parser("recall", help="Search FDA recalls or fetch a specific recall number")
    p_fda.add_argument("target", help="Recall # (e.g. H-0847-2026) or keyword (e.g. Salmonella)")

    p_gr = sub.add_parser("grants", help="Search US Federal Grants / NIH / SBIR")
    p_gr.add_argument("query", help="Research keyword (e.g. AI, biotech)")

    p_ofac = sub.add_parser("sanctions", help="Screen US Treasury OFAC SDN sanctions list")
    p_ofac.add_argument("query", help="Entity, vessel or country keyword")

    p_csv = sub.add_parser("sample", help="Print 10-row sample CSV to stdout")
    p_csv.add_argument("product", choices=["cisa", "sec", "fda"], default="cisa", nargs="?")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        with PulseDataClient() as client:
            if args.command == "cve":
                out = client.get_cve(args.target) if args.target.upper().startswith("CVE-") else client.search_cves(args.target)
            elif args.command == "insider":
                out = client.get_insider_trades(args.ticker)
            elif args.command == "recall":
                t = args.target.strip().upper()
                out = client.get_recall(t) if ("-" in t and any(ch.isdigit() for ch in t)) else client.search_recalls(args.target)
            elif args.command == "grants":
                out = client.search_grants(args.query)
            elif args.command == "sanctions":
                out = client.screen_sanctions(args.query)
            else:
                print(client.sample_csv(args.product))
                return 0
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0
    except (PulseDataError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
