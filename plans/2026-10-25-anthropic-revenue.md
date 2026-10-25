# Objective and Context

"Ok... I now want to do a similar analysis for anthropic. Can you write up a plan? I want to expand the graph with 3 more graphs across the bottom, for 6 total, showing the same zoomed-in, zoomed out and predictive/comparison graph."

Key entities in `revenue_observed_plot.py` (currently OpenAI-only, all module-level globals):

- `DATA`: list of `(date, monthly_revenue_$B, label, note)` observed points
- `PROJECTED`: same shape, company's own targets (ARR ÷ 12, or full-year goals reversed via `dec_from_annual`)
- `PROJECTION_MODEL`: `(year, dec_run_rate_$B, mom_growth)` fitted curve
- `OPENAI_ANNUAL_ACTUAL`, `OPENAI_ANNUAL_TARGET`: `(year, annual_$B)`
- `COMPARABLES_ANNUAL`: segment revenue for Google Search/Cloud, YouTube ads, Azure, AWS
- `draw_curves(ax)`, `annotate(ax, points, fmt)`: read the OpenAI globals directly

Relevant files:

- `notes/human-level-ai-predictions/revenue_observed_plot.py`: generates `revenue_observed.png`
- `notes/human-level-ai-predictions/openai.md`: OpenAI research note (template for the Anthropic note)
- `notes/human-level-ai-predictions/anthropic.md` (new): Anthropic research note
- `posts/openai-numbers.md`: draft post explaining each plotted data point; gets an Anthropic section (or a sibling post)

# Design

Two parts: research, then plotting.

## Research (anthropic.md)

Mirror the structure of `openai.md`: Source Timeline (date, reporter, primary/secondary, claims), Observed Revenue (actuals separated from ARR snapshots), Funding & Valuation, Expenses & Losses, Commitments, Projections, 2026 check-ins. Every claim gets an inline URL per `context.md`.

Data to collect (search, trace each number to the originating outlet):

- Exit ARR for 2023, 2024, 2025 and monthly/quarterly ARR milestones through Oct 2026 (Anthropic announcements, The Information, Reuters, Bloomberg, CNBC)
- Realized quarterly/annual revenue where known (e.g., Q1 2026 ≈ $4.7B implied by The Information's "$1B behind OpenAI"; Q2 2026 > $11.5B per WSJ/Fortune), plus full-year 2024 and 2025 actuals
- Accounting basis: Anthropic reportedly books cloud-partner (AWS Bedrock, Google Vertex) revenue gross while OpenAI books Azure net. This is the key comparability caveat (it's why Axios's ~$70B OpenAI figure was wrong). Find sources quantifying the gap, and if possible a net-basis estimate so the two companies can be compared like-for-like
- Company targets/projections (e.g., internal base/bull cases for 2025–2028 reported by The Information/Reuters), cash burn and break-even year
- Funding rounds and valuations (Series E/F/G, Amazon and Google investments), compute commitments (AWS Rainier, Google TPUs, Microsoft/Nvidia)

## Fitting

Reuse the OpenAI approach: solve for a monthly growth rate consistent with known anchors (e.g., exit-2024 ARR plus 2025 annual revenue), cross-check against independent milestones. Fit a `PROJECTION_MODEL` curve through Anthropic's own targets with the same decaying-growth form. Use a Python script for all math.

## Plotting

Refactor the script so each company is a data bundle and the drawing functions take it as an argument, then lay out a 2×3 grid: row 0 OpenAI, row 1 Anthropic. Columns: zoomed observed, observed vs targets, annual vs comparables. Comparables in column 3 are shared; each row's column 3 also shows the other company's annual actuals as a faint line so the race is visible.

## Research procedure

Used by every research stage. Within a topic:

1. **Lead generation (main agent):** a handful of broad web searches, written to `<topic>/leads.md`. A lead is one specific claim or report worth chasing, e.g. "Reuters, ~Mar 2026: Anthropic ARR passed $X" or "The Information: internal 2027 bull-case forecast". Each lead records the claimed figure, the outlet and approximate date, and the URL where it was spotted. Dedupe leads that point to the same original report. Leads don't need to be verified at this point.
2. **Lead follow-up (subagents):** one `subagent` per lead (or per small cluster of closely related leads), all in a single `spawn_subagents` call. Each writes only its own file `<topic>/lead-<n>.md`, so they don't conflict. A subagent follows its lead to the original report, pins down the exact figure, its type and period, and notes related figures it comes across. New leads it finds go in a "new leads" section of its file rather than being chased.
3. **Second pass:** the main agent reads the "new leads" sections and the stage's gaps, and runs another round of follow-up subagents if anything important is still missing. Stop after two rounds, or earlier once new leads stop turning up figures.
4. **Consolidate (main agent):** merge the `lead-<n>.md` files into `<topic>/findings.md`, the stage's only output. Dedupe figures that appear in several lead files, and give each figure a stable ID (`REV-1`, `ACC-1`, `TGT-1`, `FUND-1`) so later stages can refer to it. The lead files stay as a working record but nothing downstream reads them.

Data flow between stages:

- Research stages write `<topic>/findings.md`. Each one reads earlier topics' `leads.md` and `findings.md` only to avoid duplicating work.
- Verification reads all `findings.md` files and writes a single `anthropic-research/verification.md`, one entry per figure ID: status (confirmed / conflicting / single source / unverified), the second source if any, and corrections to the period or type label. It never edits `findings.md`, so it's always clear what was found versus what was checked.
- Synthesis reads all `findings.md` files plus `verification.md` and writes `anthropic.md`. Where verification corrects a figure, the correction wins.
- The growth-fit and plotting stages read only `anthropic.md`.

Shared prompt for every follow-up subagent (pass `context.md` as a context file):

- It is October 2026. You're given one lead. Do targeted searches to find the original report and any later updates or corrections to it (short queries, try variants like "Anthropic annualized revenue <month> 2026").
- Trace every number to the outlet that originated it (e.g., "The Information, viewing investor documents" beats "Yahoo Finance reported"). Note who originated it, the publication date, and the period it covers.
- Label each figure as one of: realized revenue, ARR/run rate, company target/projection, or third-party estimate. Never call ARR revenue.
- When sources disagree, record both with sources. Flag anything that has no source.
- Output format: a bulleted list ordered by report date, each bullet `**<report date> — <outlet>** (primary/secondary): <claim>, covering <period>. [source](url)`, then a short "gaps/open questions" list and a "new leads" list.
- Don't do arithmetic in your head; use python via bash.

## Interfaces

```python
@dataclass
class Company:
    name: str
    observed: list[tuple[date, float, str, str]]
    targets: list[tuple[date, float, str, str]]
    projection_model: list[tuple[int, float, float]]
    annual_actual: list[tuple[int, float]]
    zoom_start: date
    zoom_end: date

def draw_curves(ax, company: Company) -> None
def annotate(ax, points, fmt) -> None  # unchanged
def draw_row(axes, company: Company, other: Company) -> None
```

`annual_target` is derived from `projection_model` via `annual_from_dec`, as today. `dec_from_annual` takes the growth rate as a parameter since Anthropic's intra-year growth differs from OpenAI's 10%.

## Invariants

- The OpenAI row renders identically to the current figure (same points, limits, annotations)
- Only realized revenue or run-rate figures go in `observed`; targets never mix in
- Every Anthropic number in the plot has a matching sourced bullet in `anthropic.md` and in the post
- Gross vs net accounting is stated on the Anthropic panels (title or footnote), and any net-adjusted series is labeled as an estimate
- Shared y-axis scale between the two rows' annual panels so heights are comparable

# Stages

Each of the four research stages below follows the research procedure in the Design section, with its own scratch directory `notes/human-level-ai-predictions/anthropic-research/<topic>/`. Run them in order; later topics can reuse leads already found by earlier ones (check earlier topics' `leads.md` before searching).

## Research: revenue and ARR history ✅

- Done: `anthropic-research/revenue/findings.md` (REV-1..REV-34). Deviation: no subagent tool was available, so the main agent followed up leads inline in one round. Key conflicts recorded: CNBC's "~$10B 2025 revenue" vs prospectus ~$4.6B (prospectus wins); Q2 2026 $11.5B prelim vs $11.6B final. Gaps: no primary 2023 realized revenue, no Oct 2026 run-rate snapshot.

- Goal: `anthropic-research/revenue/` covers exit ARR for 2023, 2024, 2025, monthly/quarterly ARR milestones through Oct 2026, realized quarterly and annual revenue, and revenue mix.
- Seed leads: Q1 2026 ≈ $1B below OpenAI's $5.7B (The Information); Q2 2026 > $11.5B (WSJ); Anthropic's own funding announcements stating run rate; revenue mix (API vs Claude subscriptions vs Claude Code; top customers like Cursor and GitHub Copilot).
- Tests: every year 2023 to 2026 has at least one dated figure; each quarter of 2026 has either realized revenue or an ARR snapshot; every bullet has a URL, report date, and type label.

## Research: accounting basis ✅

- Done: `anthropic-research/accounting/findings.md` (ACC-1..ACC-12). Anthropic gross, OpenAI net, gap disputed (OpenAI claims ~$8B of $30B run rate in Apr 2026; Reuters: ~16% take on partner sales, ~half of 2025 revenue via partners). Deviation: no subagent tool, single inline round, no leads.md. Conflict: BofA $1.9B 2025 rev share vs Reuters $351M fees (Reuters preferred).

- Goal: `anthropic-research/accounting/` explains how Anthropic books AWS Bedrock and Google Vertex revenue (gross vs net), how OpenAI books Azure revenue, how big the gap is, and any reported net-basis or like-for-like estimates.
- Seed leads: the Bloomberg/FT reporting that the Axios ~$70B OpenAI figure used Anthropic's gross basis; any reporting on Anthropic's revenue share with Amazon and Google.
- Tests: the scratch file states a clear answer (or an explicit "unknown") for each of: Anthropic's basis, OpenAI's basis, and the estimated size of the gap; every claim is sourced.

## Research: targets and projections ✅

- Done: `anthropic-research/targets/findings.md` (TGT-1..TGT-12), with each past-due target checked against REV IDs. Every dated target so far was hit or beaten; break-even slipped 2027 to 2028. Deviation: no subagent tool, single inline round, no leads.md. Gaps: no base case for the Dec 2025 or Aug 2026 forecasts, no 2025 cash-burn actual.

- Goal: `anthropic-research/targets/` covers internal base/bull revenue forecasts for 2025 to 2028+, ARR targets, break-even year, cash burn projections, and whether earlier targets were hit or missed.
- Seed leads: The Information and Reuters reporting on Anthropic investor forecasts; statements by Dario Amodei or CFO Krishna Rao on targets.
- Tests: each target records when it was made and the year it refers to; any target whose date has passed is checked against the actuals from the revenue stage.

## Research: funding, costs, and compute ✅

- Done: `anthropic-research/funding/findings.md` (FUND-1..FUND-28): rounds Series A to H ($965B post-money May 2026), Amazon/Alphabet/Zoom SEC stake disclosures, margins and losses (labeled GAAP/accounting vs cash), compute commitments (≥$518B total per Reuters on the prospectus). Deviation: no subagent tool and the search budget was capped at five searches, so one inline round with no leads.md. Early rounds (FUND-1) weren't re-verified. Open conflict: whether Amazon bought Series G preferred (FUND-7).

- Goal: `anthropic-research/funding/` covers each funding round (amount, valuation, lead), Amazon and Google stakes, gross margin and operating losses, inference/training cost figures, and compute commitments (AWS Rainier, Google TPUs, Microsoft/Nvidia, others).
- Seed leads: Anthropic's own funding announcements; Amazon and Alphabet SEC filings (they mark their Anthropic stakes, which can reveal valuation and losses, similar to Microsoft's equity-method disclosure for OpenAI).
- Tests: rounds are listed chronologically with valuations; cost figures say whether they're cash or accounting; every bullet has a URL.

## Research: verification ✅

- Done: `anthropic-research/verification.md`. Most plotted figures confirmed; REV-6 uses $11.6B final; REV-4 is a Bloomberg figure; REV-18 is ~end Feb per Amodei; REV-3, REV-11, TGT-3 marked don't-plot; a plot/don't-plot summary sits at the end. Deviation: no subagent tool and a five-search cap, so it was one inline pass. Figures not searched again were rated on the sources already in the findings files.

- Goal: the key figures are confirmed independently before anything is plotted.
- Process: the main agent picks out every figure ID from the `findings.md` files that's intended for the plot (observed points, targets, annual actuals) and spawns one `subagent` per small batch (~5 figures). Each subagent tries to confirm its figures from a second source, checks the period and type label, and returns a result for each ID. The main agent writes the results to `verification.md`.
- Tests: every plotted figure is marked confirmed, or kept with an explicit "single source" or "disputed" note.

## Research: synthesis into anthropic.md ✅

- Done: `anthropic.md` written from the findings and verification files (verification corrections applied: Q2 2026 $11.6B, $19B dated ~end Feb, don't-plot items flagged inline). It adds an "Accounting basis" section, and the 2026 check-in compares against OpenAI's Q1/Q2 figures already in `openai.md`. Scratch directory deleted. The ~$110B end-2026 investor estimate is filed under Projections and labeled third-party.

- Goal: `anthropic.md` written in the same structure as `openai.md` (Source Timeline, Observed Revenue split into actuals and ARR snapshots, Funding & Valuation, Expenses & Losses, Commitments, Projections, Accounting basis, 2026 check-in comparing with OpenAI).
- Process: the main agent writes this itself from the `findings.md` files and `verification.md` (no subagent, so the voice and structure stay consistent). Unconfirmed figures that are kept get their "single source" or "disputed" note inline. Delete the scratch directory once everything is carried over.
- Tests: every bullet has an inline URL; the gross/net caveat appears wherever Anthropic and OpenAI figures are compared; nothing in the note is missing from the scratch files (no new unsourced claims).

## Growth fit ✅

- Done: `notes/human-level-ai-predictions/anthropic_growth_fit.py` prints residuals; write-up in `anthropic.md` "Growth fit". 2025 g=0.155 (annual exact; Jan run rate back-projects to $1.85B vs $1B, so growth was back-loaded). Deviation: a single 2026 exponential fits poorly (Q residuals −17/−25/+14%), so the projection starts from a Q3-only fit (3.3%/mo, Dec 2026 ~$77B run rate) and decays growth 0.7x/yr with 2027 growth solved to hit the $195B 2028 target. Plotting should use actual 2026 quarters for the 2026 annual point, not the model's 2026 row.

- Goal: a fitted intra-year growth rate and a `PROJECTION_MODEL` for Anthropic, documented in `anthropic.md`.
- Tests: the fitted curve reproduces the anchor points (annual totals within a few %, milestone months matching); the script prints residuals.

## Refactor plotting ✅

- Done: `Company` dataclass (`annual_target` is a derived property), `OPENAI` bundle, `draw_curves(ax, company)`, `dec_from_annual(annual, g)`, `draw_row(axes, company, other=None)` (`other` unused until the overlay stage), and the figure code sits under `__main__`. The zoom panel title is built from the last observed date. Regenerated PNG matches the old one visually. Pixel diffs are just adjustText jitter, which also shows up between two runs of the same script.

- Goal: `Company` bundle plus parameterized drawing functions; output still a 1×3 OpenAI figure.
- Tests: diff the regenerated PNG against the current one visually (save the old one first); should be identical.

## Add Anthropic row ✅

- Done: `ANTHROPIC` bundle (observed run rates ÷12 and quarters ÷3; targets: end-2024 $850M, end-2025 $9B, end-2026 $26B best case, 2028 $195B reversed at 4%/mo; annual actuals 2024 $0.4B, 2025 $4.6B, 2026 = Q1–Q3 actual + Q4 from the Q3 fit ≈ $51B). `Company.basis_note` adds "(gross basis)" to Anthropic titles/legends; a figure footnote states the gross/net gap (~8–27%). Annual panels share a y-limit; each shows the other company's actuals as a faint gray line. Annual x-axis uses integer year ticks. The $14B Feb 12 point is plotted unlabeled to avoid collision with the end-Feb $19B label. Checked visually: no overlapping labels, zoom windows contain all points.

- Goal: 2×3 figure with the Anthropic row.
- Tests: run the script; check annotations don't collide (adjustText), zoom windows cover all observed points, the y-limits make sense, and the cross-company overlay is legible.

## Post update ✅

- Done: sibling post `posts/anthropic-numbers.md` (draft) with a gross/net section up front, one sourced bullet per `ANTHROPIC_DATA` and `ANTHROPIC_PROJECTED` point, plus the projection model and annual actuals. Superseded targets and unsourced run rates are listed as not plotted. Build passes. `tsc` has an existing error in `src/render/page.tsx:121` that this stage didn't cause and didn't touch; there's no test or lint script.

- Goal: `posts/openai-numbers.md` (or a sibling `anthropic-numbers.md`) explains each Anthropic data point and the gross/net caveat.
- Tests: every point in the Anthropic `observed`/`targets` lists has a matching bullet with a source.
