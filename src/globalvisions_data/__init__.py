"""Zero-dependency Python SDK for Global Visions Agent Data APIs & Compliance Auditors."""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

DEFAULT_BASE_URL = "https://aoe-gv-engine.fly.dev"

POD_ENDPOINTS = {
    "eu-ted": ("/pods/eu-ted/v1/preview", "/pods/eu-ted/v1/tenders"),
    "sec-filings": ("/pods/sec-filings/v1/preview", "/pods/sec-filings/v1/filings"),
    "prediction-arb": ("/pods/prediction-arb/v1/preview", "/pods/prediction-arb/v1/opportunities"),
    "defi-yields": ("/pods/defi-intel/v1/preview", "/pods/defi-intel/v1/yields"),
    "defi-hacks": ("/pods/defi-intel/v1/preview", "/pods/defi-intel/v1/hacks"),
    "vuln-intel": ("/pods/vuln-intel/v1/preview", "/pods/vuln-intel/v1/advisories"),
    "fda-recalls": ("/pods/fda-recalls/v1/preview", "/pods/fda-recalls/v1/recalls"),
    "clinical-trials": ("/pods/clinical-trials/v1/preview", "/pods/clinical-trials/v1/trials"),
    "us-regulations": ("/pods/us-regulations/v1/preview", "/pods/us-regulations/v1/documents"),
    "catastrophe-triggers": ("/pods/catastrophe-triggers/v1/preview", "/pods/catastrophe-triggers/v1/earthquakes"),
    "macro-fx": ("/pods/macro-fx/v1/preview", "/pods/macro-fx/v1/fx"),
}


class GlobalVisionsClient:
    """Minimal zero-dependency client for Global Visions APIs, AI Readiness & EU AI Act tools."""

    def __init__(self, api_key: str = "", base_url: str = DEFAULT_BASE_URL, timeout: float = 25.0) -> None:
        self.api_key = api_key.strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _request(self, method: str, path: str, *, params: dict[str, Any] | None = None, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.base_url}{path}"
        if params:
            clean = {k: v for k, v in params.items() if v is not None and v != ""}
            if clean:
                url += "?" + urllib.parse.urlencode(clean)
        headers = {"Accept": "application/json", "User-Agent": "globalvisions-data/1.0.0"}
        if self.api_key:
            headers["X-API-Key"] = self.api_key
        data = None
        if payload is not None:
            data = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "replace")
            raise RuntimeError(f"HTTP {exc.code} on {path}: {body}") from exc

    def audit_site(self, url: str) -> dict[str, Any]:
        """Run a free 10-point GEO / AI Agent Readiness audit (llms.txt, robots.txt, agent-card.json, JSON-LD)."""
        return self._request("POST", "/tools/agent-readiness/v1/scan", payload={"url": url})

    def classify_eu_ai_act(self, system_name: str, domain: str = "customer_support_chatbot", role: str = "provider") -> dict[str, Any]:
        """Classify an AI system under Regulation (EU) 2024/1689."""
        return self._request("POST", "/tools/eu-ai-act/v1/classify", payload={"system_name": system_name, "domain": domain, "role": role})

    def scan_sbom(self, manifest_text: str, ecosystem: str = "auto", project_name: str = "project") -> dict[str, Any]:
        """Scan package.json or requirements.txt live against OSV.dev."""
        return self._request("POST", "/tools/sbom-cve/v1/scan", payload={"manifest": manifest_text, "ecosystem": ecosystem, "project_name": project_name})

    def fetch_pod(self, pod: str, *, preview: bool = False, **params: Any) -> dict[str, Any]:
        """Fetch live data from any of the 10 Global Visions API pods (preview=True requires no API key)."""
        if pod not in POD_ENDPOINTS:
            raise ValueError(f"Unknown pod '{pod}'. Valid: {', '.join(sorted(POD_ENDPOINTS))}")
        preview_path, paid_path = POD_ENDPOINTS[pod]
        path = preview_path if (preview or not self.api_key) else paid_path
        return self._request("GET", path, params=params)
