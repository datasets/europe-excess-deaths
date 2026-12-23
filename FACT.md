# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'EOF'
import csv
L=lambda n:list(csv.DictReader(open("data/"+n)))
C=L("countries.csv"); S={r["country"]:r for r in L("summary.csv")}; E=L("european-union.csv")
print(len(S),"countries,",C[0]["month"],"to",max(r["month"] for r in C))
t=sorted(((float(r["excess_pct"]),r["country"],r["month"],int(r["average_deaths_2016_2019"]),int(r["extra_deaths"])) for r in C),reverse=True); print("worst country-months",t[:7])
P=[r for r in E if "2020-03"<=r["month"]<="2023-04"]; print("EU March 2020 to April 2023: months",len(P),"extra deaths",sum(int(r["extra_deaths"]) for r in P))
print("EU worst months",sorted(((int(r["extra_deaths"]),r["excess_pct"],r["month"]) for r in E if r["extra_deaths"]),reverse=True)[:4])
U=[r for r in C if r["eu_member"]=="true"]; e=[r["month"] for r in E if r["extra_deaths"]][-12:]
for n,m in (("Mar 2020-Apr 2023",[r["month"] for r in P]),("latest 12 full months "+e[0]+" to "+e[-1],e)): print("EU excess %",n,round(100*sum(int(r["extra_deaths"]) for r in U if r["month"] in m)/sum(int(r["average_deaths_2016_2019"]) for r in U if r["month"] in m),1))
k="mar_2020_to_apr_2023_excess_pct"; s=sorted(((float(r[k]),c,int(r["mar_2020_to_apr_2023_extra_deaths"])) for c,r in S.items()),reverse=True); print("pandemic top",s[:6],"bottom",s[-4:]); print("largest numbers",sorted(((x[2],x[1]) for x in s),reverse=True)[:5])
n=sorted(((float(r["latest_12_months_excess_pct"]),c) for c,r in S.items()),reverse=True); print("latest 12 months top",n[:5],"bottom",n[-5:])
R={(r["country"],r["month"]):float(r["excess_pct"]) for r in C}
print("provisional country rows",sum("provisional" in r["status"] for r in C),"of",len(C),"since 2024",sum("provisional" in r["status"] and r["month"]>="2024" for r in C)); print("April 2020",{c:R[c,"2020-04"] for c in ("Spain","Belgium","Netherlands","Italy","Poland","Romania","Bulgaria","Hungary","Czechia","Germany")},"Italy March 2020",R["Italy","2020-03"])
print("EU figure that does not fit",[(r["month"],r["excess_pct"],r["excess_pct_eurostat"]) for r in E if r["excess_pct"] and abs(float(r["excess_pct"])-float(r["excess_pct_eurostat"]))>2])
print("Finland Dec 2022",R["Finland","2022-12"],"Italy Dec 2020",R["Italy","2020-12"])
EOF
```

Printed on 23 December 2026:

```
31 countries, 2020-01 to 2026-09
worst country-months [(117.8, 'Liechtenstein', '2020-12', 24, 28), (110.8, 'Romania', '2021-10', 22008, 24385), (97.0, 'Poland', '2020-11', 32625, 31646), (94.0, 'Bulgaria', '2020-11', 8984, 8444), (93.0, 'Slovenia', '2020-11', 1619, 1506), (88.5, 'Bulgaria', '2021-11', 8984, 7950), (80.8, 'Spain', '2020-04', 33832, 27336)]
EU March 2020 to April 2023: months 38 extra deaths 1797322
EU worst months [(151454, '40.1', '2020-11'), (123672, '29.8', '2020-12'), (101117, '26.8', '2021-11'), (99630, '24.0', '2021-12')]
EU excess % Mar 2020-Apr 2023 12.2
EU excess % latest 12 full months 2025-09 to 2026-08 3.6
pandemic top [(19.8, 'Cyprus', 3686), (18.9, 'Slovakia', 31955), (18.8, 'Bulgaria', 64536), (18.6, 'Poland', 238600), (18.1, 'Malta', 2049), (17.6, 'Czechia', 62152)] bottom [(7.9, 'Luxembourg', 1060), (6.6, 'Denmark', 11202), (5.4, 'Norway', 6959), (4.4, 'Sweden', 12790)]
largest numbers [(304894, 'Germany'), (243198, 'Italy'), (238600, 'Poland'), (206122, 'France'), (157231, 'Spain')]
latest 12 months top [(17.8, 'Malta'), (16.1, 'Netherlands'), (12.7, 'Iceland'), (11.4, 'Norway'), (10.4, 'Switzerland')] bottom [(-5.4, 'Lithuania'), (-5.9, 'Hungary'), (-9.9, 'Bulgaria'), (-10.1, 'Latvia'), (-10.7, 'Romania')]
provisional country rows 800 of 2510 since 2024 680
April 2020 {'Spain': 80.8, 'Belgium': 73.1, 'Netherlands': 53.8, 'Italy': 41.7, 'Poland': 3.5, 'Romania': 2.5, 'Bulgaria': -4.2, 'Hungary': 1.1, 'Czechia': 4.4, 'Germany': 9.0} Italy March 2020 49.6
EU figure that does not fit [('2020-01', '-5.7', '-3.5'), ('2021-12', '24.0', '37.7'), ('2022-12', '20.2', '36.6')]
Finland Dec 2022 5.4 Italy Dec 2020 27.4
```

Checked against Eurostat's count of deaths by month (demo_mmonth), which the percentages are not taken from:
- Romania, October 2021: 46,662 deaths against an average of 22,008 (+112%). Poland, November 2020: +97%. Spain, April 2020: +80%. Bulgaria, November 2020: +94%.
- EU, March 2020 to April 2023: 1,810,000 deaths above average by direct count, against 1,797,000 here.
- Of 2,139 country-months with both, 1,943 agree within 3 points. Apart from Liechtenstein, those more than 10 points too low: Italy, December 2020 to 2024 (13, 12, 11, 15, 16 points); Finland, December 2022 (23); Croatia, January 2025 (16); Lithuania, November 2025 (12); Switzerland, December 2020 (11).
- Extra deaths for July to September 2026 worked out this way, against Eurostat's article "Excess mortality statistics": Germany 14,523 (14,501), France 12,867 (12,831), Italy 9,379 (9,582), Bulgaria -1,771 (-1,767), Hungary -1,769 (-1,766).
- Population on 1 January 2026 against the 2016-2019 average (demo_gind): Malta +25%, Cyprus +14%, Netherlands +6%, EU +2%, Romania -3%, Latvia -5%, Bulgaria -6%.
