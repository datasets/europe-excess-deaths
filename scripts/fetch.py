"""Download monthly excess deaths, and deaths by month in 2016 to 2019, from Eurostat's API into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes two CSV files as downloaded and archive/sources.json (URL, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
FILES = {"excess.csv": "DEMO_MEXRT/M.PC.?format=SDMX-CSV",
         "deaths-2016-2019.csv": "DEMO_MMONTH/A.NR..?format=SDMX-CSV&startPeriod=2016&endPeriod=2019"}

ARCHIVE.mkdir(exist_ok=True)
got = []
for name, query in FILES.items():
    url = API + query
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                body = r.read()
            if not body.startswith(b"DATAFLOW,") or not body.endswith(b"\n"):
                raise ValueError(f"not a complete CSV: {body[:200]!r}")
            break
        except Exception as e:  # noqa: BLE001 - retry, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)
    (ARCHIVE / name).write_bytes(body)
    print(f"{url}: {len(body)} bytes")
    got.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": got}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
