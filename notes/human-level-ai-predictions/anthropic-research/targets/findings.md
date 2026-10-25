# Anthropic targets and projections (findings)

All figures are company targets/projections as reported by outlets viewing investor materials, unless labeled otherwise. "Made" = when the forecast was given to investors; "reported" = publication date. Calculations done in python.

## Revenue forecasts (annual realized revenue)

- TGT-1, **reported Feb 12–13 2025, The Information** (primary: two people who viewed company figures; Reuters rewrite): 2025 revenue base case $2.2B, up to $3.7B optimistic. [The Information](https://www.theinformation.com/articles/anthropic-projects-soaring-growth-to-34-5-billion-in-2027-revenue), [Reuters via Yahoo](https://finance.yahoo.com/news/anthropic-projects-soaring-growth-34-002016708.html)
- TGT-2, same report: 2027 revenue base case $12B, optimistic $34.5B. [Reuters via Yahoo](https://finance.yahoo.com/news/anthropic-projects-soaring-growth-34-002016708.html)
- TGT-3, **"summer 2025" forecast** (referenced in TGT-5): 2026 revenue ≈ $15B implied (TGT-5's $18B is "about 20% more"). Derived, no direct report found. [The Information](https://www.theinformation.com/briefings/anthropic-increases-2026-revenue-forecast-20-18-billion)
- TGT-4, **reported Nov 4–5 2025, The Information** (person familiar with financials): 2028 revenue up to $70B (optimistic); forecasts raised 13–28% over next three years; 2025 API revenue expected $3.8B; gross margin 50% in 2025 rising to 77% in 2028 (from −94% in 2024). [TechCrunch](https://techcrunch.com/2025/11/04/anthropic-expects-b2b-demand-to-boost-revenue-to-70b-in-2028-report/), [Seeking Alpha](https://seekingalpha.com/news/4514348-anthropic-forecasts-70b-in-revenue-in-2028)
- TGT-5, **made Dec 2025, reported Jan 27 2026, The Information**: 2026 revenue up to $18B, 2027 ~$55B, 2029 up to $148B (optimistic; ~$3B above OpenAI's 2029 projection); optimistic 2025–2028 path raised ~40% (per Wall St Engine summary). [The Information](https://www.theinformation.com/articles/anthropic-hikes-2026-revenue-forecast-20-delays-will-go-cash-flow-positive), [briefing](https://www.theinformation.com/briefings/anthropic-increases-2026-revenue-forecast-20-18-billion), [Investing.com](https://www.investing.com/news/stock-market-news/anthropic-ups-2026-revenue-forecast-delays-cashpositive-target--the-information-4469111), [Wall St Engine](https://x.com/wallstengine/status/2016321683498664322)
- TGT-6, **reported ~May 20 2026, WSJ** (investor communications; via secondary): Q2 2026 revenue projected $10.9B, first quarterly operating profit ~$559M. Reuters repeated "at least $10.9B" Aug 2026. [Axis Intelligence citing WSJ](https://axis-intelligence.com/anthropic-statistics/), [Reuters via Euronext](https://live.euronext.com/en/financial-news/anthropic-ipo-valuation-hinges-190-200-billion-2028-revenue-forecast-sources-say)
- TGT-7, **reported Aug 17 2026, Reuters exclusive** (two people familiar): 2028 revenue $190–200B; IPO valuation (up to ~$2T) pegged to it. Not confirmed by Anthropic. [Reuters via Euronext](https://live.euronext.com/en/financial-news/anthropic-ipo-valuation-hinges-190-200-billion-2028-revenue-forecast-sources-say), [Storyboard18](https://www.storyboard18.com/amp/digital/anthropic-ipo-200-billion-2028-revenue-forecast-puts-future-growth-at-centre-of-valuation-107883.htm)

## Run-rate (ARR) targets

- TGT-8, **~Dec 2023, The Information**: >$850M annualized by end-2024. (Same as REV-10.) [source](https://www.tipranks.com/news/the-fly/anthropic-sees-850m-in-annualized-revenue-by-2024-end-the-information-says)
- TGT-9, **reported Oct 2025, Reuters** (people familiar): $9B run rate by end-2025; 2026 run rate base case $20B, best case $26B. [The Information briefing citing Reuters](https://www.theinformation.com/briefings/anthropic-said-target-26-billion-annualized-revenue-2026), [Stocktwits](https://stocktwits.com/news-articles/markets/equity/anthropic-annualized-revenue-26-billion-2026/ch6F2pqR3N6)

## Cash burn and break-even

- TGT-10, **Feb 2025, The Information**: 2024 cash burn $5.6B (reported actual); 2025 burn projected ~$3B; stop burning cash in 2027. [Reuters via Yahoo](https://finance.yahoo.com/news/anthropic-projects-soaring-growth-34-002016708.html)
- TGT-11, **Nov 2025, The Information**: cash-flow positive as soon as 2027; up to $17B cash flow in 2028. [The Information on X](https://x.com/theinformation/status/1986067248327340337)
- TGT-12, **Dec 2025 forecast, reported Jan 27 2026, The Information**: cash-flow positive pushed to 2028; 2026 spend ~$12B training and ~$7B inference. [Yahoo Finance](https://finance.yahoo.com/news/anthropic-quietly-raises-ceiling-121501064.html), [Investing.com](https://www.investing.com/news/stock-market-news/anthropic-ups-2026-revenue-forecast-delays-cashpositive-target--the-information-4469111). Unverified secondary detail (X post summarising The Information): 2026–27 combined FCF −$11B; gross margin 40% in 2025, guided 63% 2026, 70% 2027. [source](https://x.com/BillSun_AI/status/2017897937817510304). Conflicts with TGT-4's 50% 2025 gross margin.

## Targets checked against actuals (REV IDs from revenue/findings.md)

- TGT-8 (>$850M ARR end-2024) vs REV-12 (~$1B start of 2025): hit.
- TGT-1 (2025 revenue $2.2B base / $3.7B bull) vs REV-1 ($4.6B): beat base by 2.1x, bull by 1.24x.
- TGT-9 ($9B ARR end-2025) vs REV-16 (~$9B): hit, roughly exactly.
- TGT-9 (2026 ARR $20–26B) vs REV-19/21 (>$30B Apr, >$65B end-July 2026): beaten by Apr 2026; July is 2.5x the best case.
- TGT-5 (2026 revenue up to $18B) vs REV-5/6/7 (Q1–Q3 2026 = $33.1B): already 1.84x the optimistic full-year figure with a quarter left.
- TGT-6 (Q2 2026 $10.9B) vs REV-6 (~$11.6B final): beat by ~6%.
- TGT-10 (2025 burn ~$3B): no 2025 cash-burn actual found. Prospectus 2025 operating loss $8.06B (REV-1) is an accounting figure, not cash. Open.
- Not yet due: TGT-2, TGT-5 2027/2029, TGT-4, TGT-7, TGT-11/12 break-even. Note that the 2027 targets (base $12B, bull $34.5B, Dec 2025 $55B) are already below the 2026 Q1–Q3 run of $33.1B or the Q3 annualized $67B.

## Pattern

Each successive forecast was raised and still undershot: 2028 optimistic went $70B (Nov 2025) to $190–200B (Aug 2026), 2.7–2.9x. Break-even moved later (2027 → 2028) even as revenue forecasts rose, because compute spending rose faster.

## Gaps / open questions

- No primary text of the "summer 2025" forecast (TGT-3) or of any prospectus forward guidance.
- No reported base case paired with TGT-5 or TGT-7 (only optimistic/headline figures).
- No statements found from Dario Amodei or CFO Krishna Rao giving specific numeric targets.
- 2025 actual cash burn and 2026 burn projection after the Q2 profit not found.
- Whether forecasts are gross-basis (ACC findings say Anthropic books gross) is assumed but not stated in the reports.
