#!/usr/bin/env python3
"""cost-diff: compare two cloud-cost CSVs (columns: service,cost) and rank increases. usage: cost_diff.py old.csv new.csv [--pct 20]"""
import csv, sys, io
def load(f):
    d = {}
    for r in csv.DictReader(f):
        d[r["service"].strip()] = d.get(r["service"].strip(), 0) + float(r["cost"])
    return d
def diff(old, new, pct=20.0):
    out = []
    for s in sorted(set(old) | set(new)):
        o, n = old.get(s, 0.0), new.get(s, 0.0)
        ch = None if o == 0 else (n - o) / o * 100
        out.append({"service": s, "old": o, "new": n, "delta": round(n - o, 2), "pct": None if ch is None else round(ch, 1), "flag": (o == 0 and n > 0) or (ch is not None and ch >= pct)})
    return sorted(out, key=lambda x: -x["delta"])
def main(a):
    if a[:1] == ["--selftest"]:
        r = diff(load(io.StringIO("service,cost\nec2,100\ns3,10\n")), load(io.StringIO("service,cost\nec2,150\ns3,10\nnew,5\n")))
        assert r[0]["service"] == "ec2" and r[0]["flag"] and any(x["service"] == "new" and x["flag"] for x in r) and not [x for x in r if x["service"] == "s3"][0]["flag"]
        print("selftest ok"); return 0
    pct = float(a[a.index("--pct") + 1]) if "--pct" in a else 20.0
    for x in diff(load(open(a[0])), load(open(a[1])), pct): print("%-30s %10.2f -> %10.2f  %+9.2f %s%s" % (x["service"], x["old"], x["new"], x["delta"], "" if x["pct"] is None else "(%+.1f%%)" % x["pct"], "  FLAG" if x["flag"] else ""))
    return 0
USAGE = "usage: python3 cost_diff.py OLD.csv NEW.csv [--pct 20]"
if __name__ == "__main__":
    if sys.argv[1:2] in (["-h"], ["--help"]): print(__doc__ + "\n\n" + USAGE); sys.exit(0)
    if len(sys.argv) < 2: print(USAGE, file=sys.stderr); sys.exit(2)
    sys.exit(main(sys.argv[1:]))
