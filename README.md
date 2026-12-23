About 1.8 million more people than usual died in the EU between March 2020 and April 2023, from the declaration of the Covid pandemic to the end of the emergency: 12% above the 2016–2019 average. This dataset shows how many more (or fewer) people than usual died in 31 European countries, month by month since January 2020, from all causes.

Updated quarterly. The newest month is September 2026.

## What stands out

- **The worst month in any sizeable country was Romania's October 2021.** More than twice the usual number of people died: more than 46,000, against 22,000 in a normal October.
- **The first wave hit the west and missed the east.** In April 2020 deaths were 81% above average in Spain and 73% in Belgium, but under 4% in Poland and Romania. That November, Poland was at 97% and Bulgaria at 94%.
- **Over the whole period, March 2020 to April 2023, most of the highest totals were in the east.** Slovakia, Bulgaria and Poland each had about 19% more deaths than usual, behind only Cyprus at 20%. Sweden had the smallest rise, 4%, followed by Norway and Denmark.
- **Deaths in the EU are still about 4% above the old average.** That is not surprising: there are more people than in 2016–2019, and they are older.
- **Countries now differ widely.** In the latest twelve months deaths were 16% above the old average in the Netherlands, about 10% below it in Bulgaria and Latvia, and about 11% below in Romania. The Netherlands has more people than it did then; the other three have fewer.

## Data

- `data/countries.csv`: one row per country and month, with the percentage above or below average, the average number of deaths for that month in 2016–2019, and the extra deaths.
- `data/summary.csv`: one row per country, with its worst month, the total for March 2020 to April 2023, and the latest twelve months. Start here.
- `data/european-union.csv`: the 27 EU countries together, by month.

"Usual" means the average number of deaths in the same calendar month of 2016 to 2019. The percentages are Eurostat's. We worked out the numbers of extra deaths and the totals over several months from them and Eurostat's count of deaths by month.

## Caveats

- **These are not Covid deaths.** They cover every cause, including heatwaves, flu and care that was delayed. They also catch Covid deaths that were never diagnosed.
- **The average is not adjusted for population.** Eurostat makes no allowance for more people or older people. That pushes the figures up in fast-growing places such as Cyprus and Malta, and down where the population is shrinking. It matters more each year, so recent figures say little about whether people are healthier.
- **Eurostat's EU figure looks wrong for two months.** It gives 38% for December 2021 and 37% for December 2022, but its own country figures add up to 24% and 20%. January 2020 differs too, by less: 3.5% below average from Eurostat, 5.7% below from the countries. We use the countries' total and keep Eurostat's figure in its own column.
- **A few country figures look too low.** For Italy every December from 2020 to 2024, for Finland in December 2022 and in three other cases, Eurostat's percentage is more than 10 points below what its own count of deaths implies. We left them as published.
- **Small countries jump around.** Liechtenstein has the highest month of all, 118% in December 2020, but that means 52 deaths instead of the usual 24.
- **About a third of the country figures are provisional, mostly those since 2024.** Romania has no figure yet for September 2026. The UK is not included.

## Source and licence

Source: Eurostat, [Excess mortality by month](https://ec.europa.eu/eurostat/databrowser/view/demo_mexrt/default/table) (demo_mexrt), last updated by Eurostat on 16 December 2026, and [Deaths by month](https://ec.europa.eu/eurostat/databrowser/view/demo_mmonth/default/table) (demo_mmonth), 23 September 2026. Accessed on 23 December 2026. Eurostat's [notes on methods](https://ec.europa.eu/eurostat/cache/metadata/en/demo_mexrt_esms.htm) explain how the percentages are made. Our totals run from the month the [World Health Organization](https://www.who.int/europe/emergencies/situations/covid-19) declared a pandemic, on 11 March 2020, to the last full month before it ended the emergency, on 5 May 2023. The emergency itself began earlier, on 30 January 2020.

Licence: CC BY 4.0. Eurostat's [copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." Extra deaths, totals and the EU figures in `excess_pct` worked out by DataHub. Eurostat is not responsible for this version.

## Upkeep

Living, updated quarterly: a [GitHub Actions workflow](https://github.com/datasets/europe-excess-deaths/blob/main/.github/workflows/update.yml) checks Eurostat after its updates in March, June, September and December, and again a month later. The build stops if the columns, flags or list of countries change, a month is missing, or figures disappear. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
