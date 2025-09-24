#!/usr/bin/env python3

import argparse, json, re
from pathlib import Path
from urllib.parse import urlparse, urlencode
import requests
from bs4 import BeautifulSoup

SQLI_PAYLOADS = ["'", "' OR '1'='1", "\" OR \"1\"=\"1", "1'--", "admin' --"]
XSS_PAYLOADS = ['<script>alert(1)</script>', '" onmouseover="alert(1)"']
TIMEOUT = 8

def load_urls(path: Path):
    with open(path, "r", encoding="utf-8") as f:
        return [u.strip() for u in f if u.strip()]

def test_reflected_xss(url: str) -> bool:
    payload = XSS_PAYLOADS[0]
    try:
        resp = requests.get(url, params={"q": payload}, timeout=TIMEOUT)
        return payload in resp.text
    except Exception:
        return False

def test_basic_sqli(url: str) -> bool:
    for p in SQLI_PAYLOADS:
        try:
            resp = requests.get(url, params={"id": p}, timeout=TIMEOUT)
            if any(err in resp.text.lower() for err in ["sql", "syntax", "mysql", "pgsql", "sqlite", "odbc"]):
                return True
        except Exception:
            continue
    return False

def scan_forms(url: str) -> list:
    findings = []
    try:
        r = requests.get(url, timeout=TIMEOUT)
        soup = BeautifulSoup(r.text, "html.parser")
        for form in soup.find_all("form"):
            inputs = [i.get("name") for i in form.find_all("input") if i.get("name")]
            if inputs:
                findings.append({"url": url, "form_inputs": inputs})
    except Exception:
        pass
    return findings

def main():
    ap = argparse.ArgumentParser(description="Basic Web Vulnerability Scanner (XSS/SQLi hints)")
    ap.add_argument("--urls", required=True, help="Path to file containing list of URLs to scan")
    ap.add_argument("--out", default="scan_report.json", help="Output JSON report path")
    args = ap.parse_args()

    urls = load_urls(Path(args.urls))
    report = {"targets": urls, "results": []}
    for u in urls:
        res = {
            "url": u,
            "reflected_xss_hint": test_reflected_xss(u),
            "basic_sqli_hint": test_basic_sqli(u),
            "forms": scan_forms(u)
        }
        report["results"].append(res)

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    print(f"[OK] Report saved to {args.out}")

if __name__ == "__main__":
    main()
