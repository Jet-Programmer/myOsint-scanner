from googlesearch import search
from shodan import Shodan
import requests
from osint_scanner.apis import *

def cyber_intel_scan(target, config):
    results = {"target": target, "intelligence": {}}

    # Google Dorking
    results["intelligence"]["google_dorks"] = []
    for dork in [f'"{target}" site:pastebin.com', f'"{target}" site:github.com']:
        try:
            urls = [url for url in search(dork, num=3, stop=3, pause=1.5)]
            results["intelligence"]["google_dorks"].extend(urls)
        except:
            continue

    # HIBP
    if "@" in target:
        response = requests.get(f"https://haveibeenpwned.com/api/v3/breachedaccount/{target}", headers=config["headers"])
        if response.status_code == 200:
            results["intelligence"]["hibp_breaches"] = response.json()

    # Shodan
    if "." in target:
        try:
            s = Shodan(config["shodan_api_key"])
            host = s.host(target)
            results["intelligence"]["shodan"] = {
                "ip": host["ip_str"],
                "org": host.get("org"),
                "os": host.get("os"),
                "ports": host.get("ports")
            }
        except:
            pass

    # API Integrations
    if "." in target or "@" in target:
        results["intelligence"]["virustotal"] = virustotal_lookup(target, config)
        results["intelligence"]["whois"] = whois_lookup(target, config)

    if "@" in target:
        domain = target.split("@")[-1]
        results["intelligence"]["hunter_io"] = hunter_lookup(domain, config)

    if target.isdigit() and len(target) >= 10:
        results["intelligence"]["phone_data"] = phone_lookup(target, config)

    return results