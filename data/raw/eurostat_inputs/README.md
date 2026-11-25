# Extra inputs for the "what moves democracy" matrix

Downloaded 25 November 2026 from the Eurostat statistics API (open data, no login), original JSON-stat responses. Base `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/`.

| File | Dataset and request |
|---|---|
| `gini.json` | `ilc_di12?age=TOTAL&statinfo=GINI_HND&sinceTimePeriod=2003`: Gini coefficient of equivalised disposable income, annual |
| `poverty_exclusion.json` | `ilc_peps01n?age=TOTAL&sex=T&unit=PC&sinceTimePeriod=2003`: people at risk of poverty or social exclusion, % of population |
| `asylum_applicants.json` | `migr_asyappctza?citizen=TOTAL&sex=T&age=TOTAL&unit=PER&sinceTimePeriod=2000`: asylum applicants (`applicant`: TOTAL, FRST first-time, SSEQ subsequent), annual |
| `population.json` | `demo_pjan?age=TOTAL&sex=T&unit=NR&sinceTimePeriod=2000`: population on 1 January (denominator for asylum per 1,000) |
| `hicp_food_monthly.json` | `prc_hicp_manr?coicop=CP01&unit=RCH_A&sinceTimePeriod=1997-01`: food and non-alcoholic beverages HICP, annual rate, to December 2025 |
| `hicp_food_ecoicop2.json` | `prc_hicp_minr?coicop18=CP01&unit=RCH_A&sinceTimePeriod=2025-01`: same under the 2026 classification (used from January 2026) |
| `employment_rate.json` | `lfsi_emp_a?age=Y20-64&sex=T&indic_em=EMP_LFS&unit=PC_POP&sinceTimePeriod=2000`: employment rate 20-64, % |

Other inputs come from `../eurostat_energy/` (energy and headline HICP), `../eurostat_s2/` (monthly and youth unemployment, bond yields, house prices, net lending) and `../eurostat_macro_annual/` (real GDP growth, government debt).
