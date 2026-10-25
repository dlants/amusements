---
title: Anthropic by the Numbers
publishDate: "2026-10-25"
shortUrl: anthropic-numbers
draft: true
---
This post walks through every Anthropic data point in the revenue plot (the bottom row), where it came from, and how it was derived. It's the companion to [[OpenAI by the Numbers]].

## Gross vs net: read this first

Anthropic and OpenAI don't count revenue the same way, so the two rows of the plot aren't strictly comparable.

- **Anthropic books cloud-partner sales gross.** When a customer buys Claude through AWS Bedrock, Google Vertex or Microsoft Foundry, Anthropic records the full customer price as revenue and the partner's cut as an expense. [source](https://www.forbes.com/sites/josipamajic/2026/03/25/openai-and-anthropic-count-revenue-differently-and-investors-are-looking-into-it/)
- **OpenAI books Azure sales net.** It records only its share after Microsoft's cut. [source](https://finance.biggo.com/news/202604162350_OpenAI-Anthropic-Accounting-Dispute-Revenue)
- **How big is the gap?** Disputed. Reuters, working from company documents, found partner channels were about half of 2025 revenue with fees of about 16% of those sales (~\$351M), which works out to a haircut of roughly 8%. [source](https://www.calcalistech.com/ctechnews/article/r8sh14ux4) OpenAI's own memo claimed ~\$8B of Anthropic's \$30B April 2026 run rate (~27%) came from gross booking, but that's a competitor's claim. [source](https://valueaddvc.com/blog/openai-vs-anthropic-revenue-accounting-dispute-74b-gross-vs-41b-net-arr-explained)
- It cuts both ways: the ~\$70B OpenAI run rate Axios reported in September 2026 was OpenAI restated on Anthropic's gross basis; OpenAI's net figure was ~\$50B. [source](https://finance.yahoo.com/technology/ai/articles/openai-expects-70-billion-annualized-014338719.html)

The plot uses Anthropic's figures as reported (gross) and doesn't plot a net-adjusted series. The footnote on the figure gives the 8% to 27% range.

## Observed monthly revenue (`ANTHROPIC_DATA`)

Run-rate snapshots are divided by 12 and realized quarterly revenue is divided by 3, each plotted near the middle of its period. Anthropic's run rate is reportedly the last 28 days of usage revenue × 13 plus monthly subscriptions × 12. [source](https://www.usecarly.com/blog/claude-statistics/)

- **Jan 2025: \$0.08B/mo.** ~\$1B run rate at the start of 2025, stated in Anthropic's Series F announcement. [source](https://www.getpanto.ai/blog/anthropic-ai-statistics)
- **Q2 2025: \$0.26B/mo.** Realized revenue of \$787M for the quarter (Bloomberg, viewing documents) ÷ 3. [source](https://finance.yahoo.com/technology/ai/articles/anthropic-revenue-run-rate-passed-202529445.html)
- **Aug 2025: \$0.42B/mo.** Run rate above \$5B, from the Series F announcement. [source](https://www.getpanto.ai/blog/anthropic-ai-statistics)
- **Oct 2025: \$0.58B/mo.** ~\$7B run rate per Reuters (people familiar; single source). [source](https://smartasset.com/investing/anthropic-ipo)
- **Dec 2025: \$0.75B/mo.** ~\$9B run rate at the end of 2025, from Anthropic's April 2026 chart. [source](https://simonwillison.net/2026/May/29/anthropic/)
- **Q1 2026: \$1.58B/mo.** Realized revenue of \$4.73B (Bloomberg; CNBC and Reuters say \$4.7B) ÷ 3. [source](https://www.axios.com/2026/08/17/anthropic-revenue-run-rate-ipo-openai)
- **Feb 12 2026: \$1.17B/mo** (plotted without a label). \$14B run rate, from the Series G announcement. [source](https://www.anthropic.com/news/anthropic-raises-30-billion-series-g-funding-380-billion-post-money-valuation)
- **End Feb 2026: \$1.58B/mo.** \$19B run rate, per Dario Amodei (single source). [source](https://mlq.ai/news/anthropic-hits-30-billion-annual-run-rate-with-enterprise-surge/)
- **Apr 2026: \$2.50B/mo.** Run rate above \$30B, dated Apr 1 on Anthropic's chart. This is the figure OpenAI disputed as inflated by gross booking. [source](https://simonwillison.net/2026/May/29/anthropic/)
- **Q2 2026: \$3.87B/mo.** Realized revenue of ~\$11.6B (final; the preliminary August figure was \$11.5B) ÷ 3. Q2 was also Anthropic's first operating profit, \$559M. [source](https://www.calcalistech.com/ctechnews/article/tgb6eqw4z)
- **May 2026: \$3.92B/mo.** Run rate above \$47B, dated May 7 on Anthropic's Series H chart. [source](https://simonwillison.net/2026/May/29/anthropic/)
- **Jul 2026: \$5.42B/mo.** Run rate above \$65B at end of July (Bloomberg, CNBC). [source](https://www.cnbc.com/2026/08/17/anthropic-says-annualized-revenue-climbed-to-65-billion-in-july.html)
- **Q3 2026: \$5.60B/mo.** Realized revenue of \$16.8B, up ~45% on Q2, disclosed at a pre-IPO investor meeting ÷ 3. [source](https://money.usnews.com/investing/news/articles/2026-10-14/anthropics-q3-revenue-surges-45-to-nearly-17-billion)

Left out: ~\$2B and ~\$3B run rates for March and May 2025 that circulate in roundups without an originating outlet, and a ~\$100M 2023 figure with no source. [source](https://explodingtopics.com/blog/anthropic-revenue)

## Anthropic's committed targets (`ANTHROPIC_PROJECTED`)

Each target is labeled with when it was made. Every dated target so far was hit or beaten.

- **Dec 2024: \$0.07B/mo.** Anthropic told investors in late 2023 it expected more than \$850M annualized by end-2024 (The Information). It ended 2024 at ~\$1B. [source](https://www.tipranks.com/news/the-fly/anthropic-sees-850m-in-annualized-revenue-by-2024-end-the-information-says)
- **Dec 2025: \$0.75B/mo.** \$9B end-2025 run-rate target, reported by Reuters in October 2025. Hit. [source](https://www.theinformation.com/briefings/anthropic-said-target-26-billion-annualized-revenue-2026)
- **Dec 2026: \$2.17B/mo.** \$26B best-case 2026 run rate (base case \$20B), from the same October 2025 report. Beaten by April 2026. [source](https://www.theinformation.com/briefings/anthropic-said-target-26-billion-annualized-revenue-2026)
- **Dec 2028: \$20.0B/mo.** Reversed from the \$190B to \$200B 2028 revenue forecast reported by Reuters in August 2026, using the \$195B midpoint and 4%/mo growth within the year. [source](https://live.euronext.com/en/financial-news/anthropic-ipo-valuation-hinges-190-200-billion-2028-revenue-forecast-sources-say)

Not plotted because they've been superseded: the February 2025 forecast (2025 revenue \$2.2B base / \$3.7B optimistic, beaten at \$4.6B) [source](https://finance.yahoo.com/news/anthropic-projects-soaring-growth-34-002016708.html), the November 2025 forecast of up to \$70B in 2028 [source](https://techcrunch.com/2025/11/04/anthropic-expects-b2b-demand-to-boost-revenue-to-70b-in-2028-report/), and the December 2025 forecast of up to \$18B in 2026, already exceeded in the first three quarters. [source](https://www.theinformation.com/articles/anthropic-hikes-2026-revenue-forecast-20-delays-will-go-cash-flow-positive) The ~\$110B end-2026 run rate is an investor estimate, not a company target, so it isn't plotted either. [source](https://www.cnbc.com/2026/10/15/anthropics-third-quarter-revenue-hits-16point8-billion-ipo.html)

## Projected growth model (`ANTHROPIC_PROJECTION_MODEL`)

No single growth rate fits 2026: a constant rate from December 2025 misses the quarters by 14% to 25% because growth slowed through the year. So the curve starts from the third quarter alone. The end-July \$65B run rate and \$16.8B Q3 revenue imply about 3.3%/mo, giving a December 2026 run rate of ~\$77B. From there growth decays 0.7x per year (as in the OpenAI model), with 2027 growth solved so 2028 revenue lands on the \$195B target.

- 2026: \$6.4B/mo, 3.3%
- 2027: \$12.5B/mo, 5.7% (annual ~\$112B)
- 2028: \$20.0B/mo, 4.0% (annual \$195B)
- 2029: \$27.9B/mo, 2.8% (annual ~\$289B)
- 2030: \$35.2B/mo, 2.0% (annual ~\$380B)

## Anthropic annual revenue (`ANTHROPIC_ANNUAL_ACTUAL`)

- **2024: ~\$0.4B actual.** From the IPO prospectus, per Reuters. [source](https://finance.yahoo.com/technology/ai/articles/anthropic-prospectus-shows-giant-loss-124558335.html)
- **2025: ~\$4.6B actual.** From the prospectus, per Reuters, about 12x 2024. CNBC's "~\$10B for 2025" was the year-end run rate, not revenue. [source](https://finance.yahoo.com/technology/ai/articles/exclusive-anthropics-ipo-prospectus-shows-231722972.html)
- **2026: ~\$51.6B estimate.** Actual Q1 to Q3 (\$4.73B + \$11.6B + \$16.8B = \$33.1B) plus ~\$18.5B for Q4, extrapolated from the end-July run rate at 3.3%/mo. Sources are the quarterly bullets above.

The 2024 and 2025 figures put Anthropic well behind OpenAI (\$3.7B and \$13.1B), but on a quarterly basis it passed OpenAI in Q2 2026 (\$11.6B vs \$6.7B), a lead that survives even the 27% gross-booking haircut. [source](https://aiweekly.co/alerts/wsj-openai-q2-revenue-grew-18-qoq-to-67b-as-operating-margin-sank-further)
