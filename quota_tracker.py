#!/usr/bin/env python3
"""Track free-tier API quota usage across model providers."""
import argparse, datetime, json, os, sys
STORE = os.path.expanduser("~/.quota_tracker.json")
def load():
    return json.load(open(STORE)) if os.path.exists(STORE) else {}
def save(data):
    json.dump(data, open(STORE, "w"), indent=2)
def today():
    return datetime.date.today().isoformat()
def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("name"); a.add_argument("daily_limit", type=int)
    u = sub.add_parser("use"); u.add_argument("name"); u.add_argument("calls", type=int)
    sub.add_parser("status")
    args = p.parse_args()
    data = load()
    if args.cmd == "add":
        data[args.name] = {"daily_limit": args.daily_limit, "used": {}}
    elif args.cmd == "use":
        if args.name not in data:
            sys.exit(f"unknown provider: {args.name} (add it first)")
        d = data[args.name]["used"]
        d[today()] = d.get(today(), 0) + args.calls
    save(data)
    for name, info in sorted(data.items()):
        used = info["used"].get(today(), 0)
        print(f"{name}: used {used}/{info['daily_limit']} today, {info['daily_limit']-used} left")
if __name__ == "__main__":
    main()
