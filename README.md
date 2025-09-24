# CODTECH Cyber Security & Ethical Hacking — Internship Tasks

This repository contains four Python-based security tools developed as part of a 6‑week virtual internship in Cyber Security & Ethical Hacking.

## Repository Structure
```
.
├── tools/
│   ├── file_integrity_checker.py
│   ├── web_vuln_scanner.py
│   ├── pentest_toolkit.py
│   └── advanced_encryption_tool.py
├── examples/
│   ├── sample.txt
│   ├── sample_modified.txt
│   ├── urls_demo.txt
│   └── weak_login_form.html
├── docs/
│   ├── methodology.md
│   └── usage_guide.md
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Quick Start

> **Python 3.9+** recommended.

```bash
# Create and activate a virtual environment (recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 1) File Integrity Checker
Calculates/compares SHA‑256 hashes to detect unauthorized file changes.

```bash
python tools/file_integrity_checker.py --init examples/sample.txt --db hashes.json
python tools/file_integrity_checker.py --verify examples/sample.txt --db hashes.json
python tools/file_integrity_checker.py --verify examples/sample_modified.txt --db hashes.json
```

### 2) Web Vulnerability Scanner (basic POC)
Lightweight checks for **reflected XSS** and **basic SQLi indicators** on URLs and HTML forms.

```bash
python tools/web_vuln_scanner.py --urls examples/urls_demo.txt --out scan_report.json
```

> Run only against systems you **own** or have **explicit, written permission** to test.

### 3) Penetration Testing Toolkit (essentials)
Includes port scanning, simple banner grabbing, and wordlist-based TCP auth testing (for teaching/demo only).

```bash
# Scan common ports
python tools/pentest_toolkit.py scan --host 127.0.0.1 --ports 22,80,443

# Banner grab
python tools/pentest_toolkit.py banner --host example.com --port 80
```

### 4) Advanced Encryption Tool (AES‑256)
Encrypts/decrypts files using the `cryptography` package (Fernet with a 256‑bit key).

```bash
# Generate a key
python tools/advanced_encryption_tool.py genkey --keyfile secret.key

# Encrypt
python tools/advanced_encryption_tool.py enc --keyfile secret.key --infile examples/sample.txt --outfile examples/sample.txt.enc

# Decrypt
python tools/advanced_encryption_tool.py dec --keyfile secret.key --infile examples/sample.txt.enc --outfile examples/sample.txt.dec
```

## Ethics & Legal
Use responsibly. Offensive misuse is prohibited. Test only with permission.

## Acknowledgements
- OWASP Top 10
- MITRE CVE
- Python `hashlib`, `requests`, `bs4`, `socket`, and `cryptography` libraries.
