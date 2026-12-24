"""Daily NAV for the app: AMFI NAVAll.txt + SIF file -> data/nav.json.  Runs on GitHub, standard library only.

    python tools/fetch_nav.py [previous nav.json address]

Only public NAVs of ALL schemes are collected - nobody can see from it which schemes the family holds.
"""
import json, os, sys, time, urllib.request
from datetime import date, datetime, timedelta, timezone

MF = ["https://portal.amfiindia.com/spages/NAVAll.txt", "https://www.amfiindia.com/spages/NAVAll.txt"]
SIF = ["https://portal.amfiindia.com/spages/SIF_NAVAll.txt"]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "nav.json")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) SatishSoft-FamilyMFWealth/2.3.6"}
MIN_SCHEMES = int(os.environ.get("MIN_SCHEMES", "5000"))


def get(urls, tries=3):
    err = None
    for k in range(tries):
        for u in urls:
            try:
                with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90) as r:
                    return r.read().decode("utf-8", "replace")
            except Exception as exc:
                err = exc
                print("retry:", u.split("?")[0], exc)
        time.sleep(5 * k)
    raise RuntimeError(err)


def pdate(s):
    for f in ("%d-%b-%Y", "%d-%m-%Y", "%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s.strip(), f).date().isoformat()
        except ValueError:
            pass
    return None


def parse(text):
    """{isin: (nav, date)} - columns are found by their header names (AMFI has two layouts)."""
    out, ix = {}, {"a": 1, "b": 2, "nav": 4, "date": 5}
    for raw in text.splitlines():
        line = raw.strip()
        if ";" not in line:
            continue
        f = [x.strip() for x in line.split(";")]
        if line.lower().startswith("scheme code"):
            h = [x.lower() for x in f]
            find = lambda k: next((i for i, x in enumerate(h) if x.startswith(k)), None)
            ix = {"a": find("isin div payout"), "b": find("isin div reinvest"), "nav": find("net asset value"), "date": find("date")}
            continue
        try:
            nav, d = float(f[ix["nav"]]), pdate(f[ix["date"]])
        except (ValueError, IndexError, TypeError):
            continue
        if nav <= 0 or not d:
            continue
        for k in ("a", "b"):
            isin = f[ix[k]] if ix[k] is not None and ix[k] < len(f) else ""
            if len(isin) == 12 and isin.startswith("IN") and (isin not in out or d > out[isin][1]):
                out[isin] = (nav, d)
    return out


def merge(new, prev, today):
    """Keeps the NAV before the newest one, so the app can show the day change."""
    old = {}
    if prev and prev.get("d") and prev.get("n"):
        dd = prev["d"]
        for i, e in prev["n"].items():
            old[i] = (e[0], dd[e[1]], e[2] if len(e) > 2 else None, dd[e[3]] if len(e) > 3 and e[3] is not None else None)
    limit = (today - timedelta(days=45)).isoformat()      # closed / matured schemes stay out
    top = (today + timedelta(days=1)).isoformat()
    dates, pos, n = [], {}, {}

    def at(d):
        if d not in pos:
            pos[d] = len(dates)
            dates.append(d)
        return pos[d]
    for i in sorted(set(new) | set(old)):
        nav, d = new.get(i, (None, None))
        o = old.get(i)
        if not d or (o and o[1] > d):
            nav, d, pn, pd = o
        elif o and o[1] < d:
            pn, pd = o[0], o[1]
        elif o:
            pn, pd = o[2], o[3]
        else:
            pn = pd = None
        if not limit <= d <= top:
            continue
        n[i] = [nav, at(d)] + ([pn, at(pd)] if pn and pd else [])
    return {"made": datetime.now(timezone.utc).isoformat(timespec="seconds"), "d": dates, "n": n}


def main():
    prev = None
    if len(sys.argv) > 1 and sys.argv[1]:
        try:
            prev = json.loads(get([sys.argv[1]], 2))
        except Exception as exc:
            print("no earlier NAV file:", exc)
    new, ok = {}, True
    try:
        new = parse(get(MF))
        if len(new) < MIN_SCHEMES:
            print(f"only {len(new)} schemes read - not used")
            new, ok = {}, False
        try:
            new.update(parse(get(SIF, 2)))
        except Exception as exc:
            print("SIF file not read:", exc)
    except Exception as exc:
        ok = False
        print("AMFI not reached:", exc)
    if not new and not prev:
        print("no NAV available - the app shows the NAV of the PC file")
        return 0
    r = merge(new, prev, date.today())
    if not ok and prev:
        r["made"] = prev.get("made", r["made"])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(r, fh, separators=(",", ":"))
    print(f"{len(r['n'])} schemes, newest NAV {max(r['d'])}, {os.path.getsize(OUT) // 1024} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
