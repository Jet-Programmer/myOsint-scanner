import argparse, json
from osint_scanner.core import cyber_intel_scan
from osint_scanner.config import CONFIG

def main():
    parser = argparse.ArgumentParser(description="Unified OSINT CLI Scanner")
    parser.add_argument("target", help="Email, username, phone, IP or domain")
    parser.add_argument("--report", action="store_true", help="Save report to JSON")
    args = parser.parse_args()

    results = cyber_intel_scan(args.target, CONFIG)

    if args.report:
        filename = f"report_{args.target.replace('@','_').replace('.','_')}.json"
        with open(filename, "w") as f:
            json.dump(results, f, indent=2)
        print(f"📁 Saved report to {filename}")
    else:
        print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()