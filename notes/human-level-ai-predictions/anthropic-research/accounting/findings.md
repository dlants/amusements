# Accounting basis findings

Stage 2 output. Deviation: no subagent tool available; the main agent ran the searches and followed leads inline in one round, so there is no separate leads.md / lead-n.md.

## Answers

- Anthropic's basis: **gross**. Cloud-partner sales (AWS Bedrock, Google Vertex, later Microsoft Foundry) are booked at the full customer price; the partner's share is booked as an expense. Anthropic says it is the "principal" in the transaction (ACC-1, ACC-2, ACC-5).
- OpenAI's basis: **net**. For Azure OpenAI sales, OpenAI books only its share after Microsoft's cut (ACC-3, ACC-4).
- Size of the gap: **disputed, roughly $8B of run rate in April 2026 per OpenAI; ~16% of partner-channel sales per Reuters' analysis of 2025 figures**. No authoritative net-basis series for Anthropic exists. A fixed-percentage haircut is an approximation only, since terms differ by partner (ACC-6..ACC-10).

## Figures

- ACC-1, **Mar 25 2026, Forbes** (secondary): Anthropic reports AWS and Google Cloud partnership revenue gross, including the hyperscaler's share in the top line. [source](https://www.forbes.com/sites/josipamajic/2026/03/25/openai-and-anthropic-count-revenue-differently-and-investors-are-looking-into-it/)
- ACC-2, **Apr 2026, Bloomberg via remio summary** (secondary): Anthropic records the entire customer payment from certain partner channels as revenue and the provider's share as an expense. [source](https://www.remio.ai/post/anthropic-openai-revenue-looks-comparable-until-cloud-accounting-changes-the-sco)
- ACC-3, **Apr 16 2026, BigGo Finance** (secondary): OpenAI uses a net basis with Microsoft, recognizing only revenue retained after the partner's share. [source](https://finance.biggo.com/news/202604162350_OpenAI-Anthropic-Accounting-Dispute-Revenue)
- ACC-4, **Oct 2026, Pebblous / FT** (secondary): OpenAI records only the portion that comes back to it; investors restated OpenAI on Anthropic's gross basis to get the ~$70B figure. [source](https://blog.pebblous.ai/blog/openai-anthropic-annualized-revenue-definition/en/)
- ACC-5, **Jun 2026, Reuters (via Calcalist, Sep 2026)** (secondary, Reuters primary): Anthropic told Reuters it follows established practice and recognizes gross because it is the principal. Calcalist/Reuters say channel partner fees sit in the "sales, marketing, and partnerships" opex line (not cost of revenue). [source](https://www.calcalistech.com/ctechnews/article/r8sh14ux4)
- ACC-6, **Apr 13 2026, OpenAI CRO Denise Dresser internal memo** (reported by Forbes/BigGo; claim by a competitor): Anthropic's ~$30B run rate (REV-19) overstated by ~$8B; netted ~$22B vs OpenAI ~$25B. Type: competitor estimate, ARR. [source](https://www.beri.net/article/openai-anthropic-revenue-war-accounting), [source](https://valueaddvc.com/blog/openai-vs-anthropic-revenue-accounting-dispute-74b-gross-vs-41b-net-arr-explained)
- ACC-7, **Sep 2026, Reuters analysis (via Calcalist)**: sales via Amazon and Google were 11% of revenue in 2023, 32% in 2024, nearly half in 2025; Anthropic paid ~$351M in distribution fees, ~16 cents per dollar of those sales. Implied partner sales ≈ $2.2B (python: 351/0.16), consistent with ~half of ~$4.6B 2025 revenue (REV prospectus figure). Period assumed 2025; not stated explicitly in the summary. [source](https://www.calcalistech.com/ctechnews/article/r8sh14ux4)
- ACC-8, **Mar 2026, Bank of America estimate (via Forbes)**: Anthropic could pay hyperscalers up to $6.4B in 2026 revenue share, up from $1.9B in 2025. Third-party estimate. Conflicts with ACC-7 ($351M fees for 2025): BofA's figure likely includes more than distribution fees or uses a higher take rate; Reuters' figure is from company documents, so prefer it. [source](https://www.forbes.com/sites/josipamajic/2026/03/25/openai-and-anthropic-count-revenue-differently-and-investors-are-looking-into-it/)
- ACC-9, **Q2 2026, SemiAnalysis (via Epistrophy)**: indirect channels (Bedrock, Foundry, Vertex) crossed 40% of Anthropic ARR during Q2 2026. Third-party estimate. [source](https://epistrophy.beehiiv.com/p/anthropic-s-accounting-boost)
- ACC-10, **Oct 2026, First Page Sage** (third-party estimate, unclear sourcing): cloud partner API $2.68B of Q2 2026 revenue (23.1%) at 34% gross margin. Conflicts with ACC-9's >40%; low confidence. [source](https://firstpagesage.com/seo-blog/anthropic-profitability-analysis-statistics/)
- ACC-11, **Oct 8 2026, FT** (secondary): OpenAI's annualized net revenue close to $50B, ~$20B below the ~$70B Axios figure, which was on a gross-equivalent basis. Bloomberg later said OpenAI still expects $70B annualized by year-end on a net basis. [source](https://deepquarry.substack.com/p/reality-check-what-can-and-cant-be), [source](https://valueaddvc.com/pulse/openai-anthropic-arr-accounting-gap-2026)
- ACC-12, **May 2026, SemiAnalysis**: Bedrock deal includes a flat IaaS fee, revenue share, and performance hurdles; Bedrock ~$5.5B run rate with 80-90%+ of customers on Anthropic models. Third-party estimate. [source](https://newsletter.semianalysis.com/p/anthropic-growth-and-bedrock-mix)

## Net-basis estimate for plotting

- Suggested approach: net ≈ gross × (1 − partner_share × take_rate). With ~50% partner share and 16% take (ACC-7) the haircut is ~8% for 2025; OpenAI's April 2026 claim implies ~27% (8/30). Label any net series an estimate and show the range.

## Gaps

- No prospectus text seen directly; Reuters' 16% may cover only distribution fees, not the full partner economics.
- OpenAI's own Azure revenue-share percentage not captured here.
