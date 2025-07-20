# 🕵🏾‍♂️ OSINT Scanner – Unified CLI Intelligence Toolkit

**Author:** Sanctification Yeboah (`SAY-B`)  
**Version:** 1.0  
**Purpose:** Threat Intelligence · Cybercrime Detection · SOC Enrichment

---

## 📌 Overview

**OSINT Scanner** is a modular, command-line driven Open Source Intelligence (OSINT) toolkit designed for cybersecurity analysts, SOC operators, and threat researchers. It integrates passive reconnaissance tools and external intelligence APIs into one deployable CLI utility for real-time investigations and report generation.

With a single command, you can uncover:

- Breached account data via HaveIBeenPwned
- Phone number metadata (geolocation, carrier info)
- Google Dorking (Pastebin, GitHub, LinkedIn)
- Shodan IoT exposure summaries
- Domain/IP/Email intel from VirusTotal & WhoisXML
- Email discovery using Hunter.io
- Full intelligence reports in JSON

---

## 💻 Features

| Module              | Description                                      |
|---------------------|--------------------------------------------------|
| 🔐 HIBP Lookup       | Checks breached accounts associated with emails |
| 🌐 Google Dorks      | Passive URL intel via focused search queries    |
| 📱 NumVerify API     | Phone geolocation & validation info             |
| 📡 Shodan API        | IP exposure + open port & OS fingerprinting     |
| 🦠 VirusTotal API    | IP/URL/domain reputation & threat scores        |
| 🌍 WhoisXML API      | Domain/IP ownership history + country info      |
| 📬 Hunter.io API     | Email pattern discovery from domain/company     |
| 📁 Export Reports    | Save JSON reports with `--report` flag          |

---

## 🚀 Installation

Clone the repo and install locally:

```bash
git clone https://github.com/your-username/osint_scanner.git
cd osint_scanner
pip install .


## Edit Configuration
osint_scanner/config.py
"CONFIG = {
    "shodan_api_key": "...",
    "virustotal_api_key": "...",
    "whois_api_key": "...",
    "hunter_api_key": "...",
    "numverify_api_key": "...",
    "headers": {"User-Agent": "CyberIntelScanner"}
}"

## Use it anywhere
osint-scan target@example.com --report

## Supported Targets:
Emails (e.g. john@company.com)
Domains (e.g. example.com)
IP addresses (e.g. 8.8.8.8)
Phone numbers (e.g. +[CountryCode] xxxxxxxxx)
Usernames (e.g. admin_root)

## Example Usage:
osint-scan info@company.com --report
osint-scan 192.168.0.1
osint-scan github_user123

## OutPut
-- Terminal output of scan results
-- JSON report if --report is specified

#NB: 📁 Saved report to report_info@company_com.json

⚠️ Disclaimer
This tool is for authorized investigative and research purposes only. Always ensure you have proper consent or legal justification to perform recon or investigate a target. Misuse may lead to legal consequences.

🧬 Credits
Crafted with care by Sanctification Yeboah (SAY-B) 💻
Designed to empower analysts across red and blue teams.
Be ethical. Be curious. Be vigilant.

---
Want help turning this into a GitHub repo structure with badges and pre-commit hooks next? Let’s turn this into a flagship toolkit 🛡️


