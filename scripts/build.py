"""Build data/*.csv from Eurostat's monthly excess deaths (demo_mexrt) and deaths by month (demo_mmonth).
    python3 scripts/build.py        (standard library only)

countries.csv        one row per country and month: deaths above or below the 2016-2019 average for that month
european-union.csv   the 27 EU countries by month: Eurostat's own figure, and one worked out here from the countries
summary.csv          one row per country: the worst month, March 2020 to April 2023 as a whole, the latest 12 months

extra_deaths = excess_pct x the average number of deaths in that calendar month in 2016-2019. Sums over several months
or countries add up extra deaths and divide by the average deaths, so a month with more deaths counts for more.

Stops if columns, units, flags or the list of countries change, a key repeats, a month is missing from the middle
of a series, or there are fewer figures than before.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FLAGS = {"b": "break in series", "e": "estimated", "p": "provisional"}
EU = "EU27_2020"
START = "2020-01"
PANDEMIC = ("2020-03", "2023-04")  # WHO called it a pandemic on 11 March 2020 and ended the emergency on 5 May 2023
BASE_YEARS = range(2016, 2020)
MIN_FIGURES = 2510


def stop(msg):
    raise SystemExit(f"build: {msg}")


def read(name, fixed, extra=()):
    with open(ROOT / "archive" / f"{name}.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        want = {"DATAFLOW", "LAST UPDATE", "geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"} | set(fixed) | set(extra)
        if set(reader.fieldnames) != want:
            stop(f"{name}: columns changed: {reader.fieldnames}")
        seen = set()
        for r in reader:
            if any(r[k] != v for k, v in fixed.items()):
                stop(f"{name}: unexpected row {r}")
            k = (r["geo"], r["TIME_PERIOD"], *(r[c] for c in extra))
            if k in seen:
                stop(f"{name}: {k} appears twice")
            seen.add(k)
            if r["OBS_VALUE"]:
                yield r


with open(ROOT / "scripts" / "countries.csv", newline="", encoding="utf-8") as f:
    countries = {r["eurostat_code"]: r for r in csv.DictReader(f)}

excess = {}
for r in read("excess", {"freq": "M", "unit": "PC"}):
    if set(r["OBS_FLAG"]) - set(FLAGS) or r["CONF_STATUS"]:
        stop(f"unknown flag {r}")
    v = float(r["OBS_VALUE"])
    if not -60 <= v <= 200:
        stop(f"impossible figure {r}")
    excess[r["geo"], r["TIME_PERIOD"]] = (v, "; ".join(FLAGS[x] for x in sorted(r["OBS_FLAG"])))
found = {g for g, _ in excess}
if found != set(countries) | {EU}:
    stop(f"list of countries changed: {sorted(found ^ (set(countries) | {EU}))}")
if sum(g in countries for g, _ in excess) < MIN_FIGURES:
    stop(f"only {sum(g in countries for g, _ in excess)} figures, expected at least {MIN_FIGURES}")

months = sorted({m for _, m in excess})
if months[0] != START or len(months) != (int(months[-1][:4]) - 2020) * 12 + int(months[-1][5:]):
    stop(f"months missing: {months}")
span = {g: [m for m in months if (g, m) in excess] for g in found}
for g, ms in span.items():
    if ms != months[:len(ms)] or len(ms) < len(months) - 3:
        stop(f"{g}: gap in the series, or it ends early: last month {ms[-1]}")

deaths = {}
for r in read("deaths-2016-2019", {"freq": "A", "unit": "NR"}, ("month",)):
    deaths[r["geo"], int(r["TIME_PERIOD"]), r["month"]] = float(r["OBS_VALUE"])
try:
    usual = {(g, m): sum(deaths[g, y, f"M{m:02d}"] for y in BASE_YEARS) / 4 for g in countries for m in range(1, 13)}
except KeyError as e:
    stop(f"deaths by month in 2016-2019 missing for {e}")


def add_up(keys):
    """(extra deaths, percent above average) over several country-months."""
    extra = sum(excess[g, m][0] / 100 * usual[g, int(m[5:])] for g, m in keys)
    return extra, 100 * extra / sum(usual[g, int(m[5:])] for g, m in keys)


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


WHO = ["country", "iso2", "iso3", "eu_member"]
who = lambda c: [c[k] for k in WHO]
write("countries.csv", WHO + ["month", "excess_pct", "average_deaths_2016_2019", "extra_deaths", "status"],
      [who(c) + [m, excess[g, m][0], round(usual[g, int(m[5:])]), round(add_up([(g, m)])[0]), excess[g, m][1]]
       for g, c in countries.items() for m in span[g]])

members = [g for g, c in countries.items() if c["eu_member"] == "true"]
rows = []
for m in span[EU]:
    if all((g, m) in excess for g in members):
        extra, pct = add_up([(g, m) for g in members])
        if abs(pct - excess[EU, m][0]) > 2:
            print(f"note: {m}: the 27 countries give {pct:.1f}%, Eurostat's EU figure is {excess[EU, m][0]}%")
        own = [f"{pct:.1f}", round(extra)]
    else:
        own = ["", ""]
    rows.append(["European Union (27 countries)", m, *own, excess[EU, m][0], excess[EU, m][1]])
write("european-union.csv", ["area", "month", "excess_pct", "extra_deaths", "excess_pct_eurostat", "eurostat_status"], rows)

rows = []
for g, c in countries.items():
    ms = span[g]
    extra, pct = add_up([(g, m) for m in ms if PANDEMIC[0] <= m <= PANDEMIC[1]])
    worst = max(ms, key=lambda m: excess[g, m][0])
    rows.append(who(c) + [worst, excess[g, worst][0], f"{pct:.1f}", round(extra), ms[-1], f"{add_up([(g, m) for m in ms[-12:]])[1]:.1f}"])
write("summary.csv", WHO + ["worst_month", "worst_month_excess_pct", "mar_2020_to_apr_2023_excess_pct", "mar_2020_to_apr_2023_extra_deaths",
                            "latest_month", "latest_12_months_excess_pct"], rows)
