"""Command-line interface for Global Visions Agent Data, GEO Audit & EU Compliance tools."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from globalvisions_data import GlobalVisionsClient, POD_ENDPOINTS


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="gv-data",
        description="Global Visions CLI: free AI Agent Readiness (llms.txt) audits, EU AI Act / EU CRA CVE scans & 10 live data APIs (keys from €0.99).",
    )
    parser.add_argument("--api-key", default=os.environ.get("GLOBALVISIONS_API_KEY", ""), help="All-Access X-API-Key (optional for free previews & audits)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_audit = sub.add_parser("audit", help="Run a free 10-point GEO / AI Agent Readiness audit on any URL")
    p_audit.add_argument("url", help="Public https:// URL to inspect")

    p_eu = sub.add_parser("eu-ai-act", help="Classify an AI system under Regulation (EU) 2024/1689")
    p_eu.add_argument("name", help="Name of the AI product/system")
    p_eu.add_argument("--domain", default="customer_support_chatbot", help="Use-case domain")
    p_eu.add_argument("--role", default="provider", choices=["provider", "deployer"])

    p_sbom = sub.add_parser("sbom", help="Scan a local package.json or requirements.txt for live OSV CVEs")
    p_sbom.add_argument("path", help="Path to package.json or requirements.txt")

    p_pod = sub.add_parser("pod", help="Query one of the 10 live Global Visions data pods")
    p_pod.add_argument("name", choices=sorted(POD_ENDPOINTS.keys()))
    p_pod.add_argument("--preview", action="store_true", help="Force free zero-key preview")
    p_pod.add_argument("--limit", type=int, default=5)

    args = parser.parse_args(argv)
    client = GlobalVisionsClient(api_key=args.api_key)

    if args.cmd == "audit":
        res = client.audit_site(args.url)
        print(f"AI Agent Readiness: {res.get('audited_origin')} -> {res.get('score')}/100 (Grade {res.get('grade')})")
        for c in res.get("checks", []):
            print(f"  [{'PASS' if c.get('passed') else 'FAIL'}] {c.get('label')}: {c.get('detail')}")
        print(f"\nMint €0.99 Verified SVG Badge or €5 Fix Pack: https://globalvisions.it/apps/agent-readiness/?url={res.get('audited_origin')}")
        return 0

    if args.cmd == "eu-ai-act":
        res = client.classify_eu_ai_act(args.name, domain=args.domain, role=args.role)
        print(json.dumps(res, indent=2))
        print("\nMint €0.99 EU AI Act Trust Seal or €9 Compliance Pack: https://globalvisions.it/apps/eu-ai-act-checker/")
        return 0

    if args.cmd == "sbom":
        p = Path(args.path)
        res = client.scan_sbom(p.read_text(encoding="utf-8"), project_name=p.stem)
        print(json.dumps(res, indent=2))
        print("\nExport €5 EU CRA CycloneDX 1.5 SBOM + fix script: https://globalvisions.it/apps/sbom-cve-auditor/")
        return 0

    if args.cmd == "pod":
        res = client.fetch_pod(args.name, preview=args.preview, limit=args.limit)
        print(json.dumps(res, indent=2))
        if not args.api_key:
            print("\nUnlock full filtered feeds (All-Access keys from €0.99 / 15 calls): https://globalvisions.it/agent-data/")
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
