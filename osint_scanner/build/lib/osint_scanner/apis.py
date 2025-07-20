import requests
from urllib.parse import quote

def virustotal_lookup(query, config):
    url = f"https://www.virustotal.com/api/v3/search?query={quote(query)}"
    headers = {"x-apikey": config["virustotal_api_key"]}
    response = requests.get(url, headers=headers)
    return response.json() if response.status_code == 200 else None

def whois_lookup(query, config):
    url = f"https://www.whoisxmlapi.com/whoisserver/WhoisService?apiKey={config['whois_api_key']}&domainName={quote(query)}&outputFormat=JSON"
    response = requests.get(url)
    return response.json() if response.status_code == 200 else None

def hunter_lookup(domain, config):
    url = f"https://api.hunter.io/v2/domain-search?domain={quote(domain)}&api_key={config['hunter_api_key']}"
    response = requests.get(url)
    return response.json() if response.status_code == 200 else None

def phone_lookup(phone, config):
    url = f"http://apilayer.net/api/validate?access_key={config['numverify_api_key']}&number={quote(phone)}"
    response = requests.get(url)
    return response.json() if response.status_code == 200 else None