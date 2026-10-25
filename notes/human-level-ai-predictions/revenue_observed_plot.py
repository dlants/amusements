"""
Plot observed OpenAI and Anthropic monthly revenue over time.

Only realized monthly revenue data points (not ARR, not projections).
Each point is a reported/derived monthly run rate. Sources are in openai.md
under "Observed Revenue".

Output: revenue_observed.png
"""

import datetime
from dataclasses import dataclass
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker
from adjustText import adjust_text

# (date, monthly revenue in $B, label, source-note)
DATA = [
    (datetime.date(2024, 12, 1), 0.50, "Dec 2024", "from $6B ARR / 12"),
    (datetime.date(2025, 7, 1), 1.00, "Jul 2025", "first \\$1B month (The Information)"),
    (datetime.date(2025, 12, 1), 2.00, "Dec 2025", "OpenAI Mar 2026 announcement"),
    (datetime.date(2026, 2, 1), 1.90, "Q1 2026", "\\$5.7B/quarter (The Information)"),
    (datetime.date(2026, 3, 1), 2.00, "Mar 2026", "OpenAI \\$122B funding round"),
    (datetime.date(2026, 5, 1), 6.7 / 3, "Q2 2026", "\\$6.7B/quarter (WSJ)"),
    (datetime.date(2026, 8, 1), 40 / 12, "Aug 2026", "\\$40B ARR (Bloomberg)"),
    (datetime.date(2026, 9, 1), 50 / 12, "Sep 2026", "~\\$50B ARR (Bloomberg/FT)"),
]

# OpenAI's own committed/internal revenue targets.
# Full-year revenue goals are reversed into a December monthly run rate by
# assuming 10%/mo growth within the year (the 12 months sum to the annual goal):
#   annual = dec * sum(1.1^-j for j in 0..11)  =>  dec = annual / S
# ARR targets are already a monthly run rate x 12, so just divide by 12.
def dec_from_annual(annual, g):
    return annual / sum((1 + g) ** -j for j in range(12))


PROJECTED = [
    (datetime.date(2025, 12, 1), dec_from_annual(13, 0.10), "Dec 2025",
     "reversed from \\$13B 2025 target (10%/mo)"),
    (datetime.date(2026, 12, 1), 70 / 12, "Dec 2026",
     "\\$70B+ ARR year-end expectation (Bloomberg)"),
    (datetime.date(2028, 12, 1), 100 / 12, "Dec 2028", "\\$100B ARR target"),
    (datetime.date(2030, 12, 1), 200 / 12, "Dec 2030", "\\$200B ARR target"),
]

# Projected model from openai.md: (year, Dec monthly run rate $B, MoM growth).
# Annual revenue for a year = sum of that year's 12 monthly revenues, reversed
# from the December run rate using the per-year growth rate (not ARR, which is
# just Dec x 12).
PROJECTION_MODEL = [
    (2025, 1.6, 0.100),
    (2026, 3.8, 0.047),
    (2027, 5.8, 0.032),
    (2028, 8.3, 0.030),
    (2029, 11.8, 0.029),
    (2030, 16.7, 0.029),
]


def annual_from_dec(dec, g):
    return dec * sum((1 + g) ** -k for k in range(12))


OPENAI_ANNUAL_ACTUAL = [(2024, 3.7), (2025, 13.07)]

# Segment-level annual revenue ($B), more apt comparables for a single fast-
# scaling product line than whole-company totals. Google segments are from
# Alphabet 10-K/8-K disclosures (calendar year). Azure is a Microsoft fiscal
# year (ending June) and is ESTIMATED: Microsoft only disclosed a dollar figure
# for the first time in FY2025 ("Azure surpassed $75B, up 34%"); earlier years
# are back-calculated from disclosed Azure growth rates.
COMPARABLES_ANNUAL = {
    "Google Search": [(2017, 69.81), (2018, 85.30), (2019, 98.12), (2020, 104.06),
                      (2021, 148.95), (2022, 162.45), (2023, 175.04),
                      (2024, 198.08), (2025, 224.53)],
    "Google Cloud": [(2017, 4.06), (2018, 5.84), (2019, 8.92), (2020, 13.06),
                     (2021, 19.21), (2022, 26.28), (2023, 33.09), (2024, 43.23),
                     (2025, 58.71)],
    "YouTube ads": [(2017, 8.15), (2018, 11.16), (2019, 15.15), (2020, 19.77),
                    (2021, 28.85), (2022, 29.24), (2023, 31.51), (2024, 36.15),
                    (2025, 40.37)],
    "Azure (est.)": [(2018, 5.8), (2019, 9.9), (2020, 15.4), (2021, 23.1),
                     (2022, 33.5), (2023, 43.2), (2024, 56.2), (2025, 75.3)],
    "AWS": [(2013, 3.1), (2014, 4.6), (2015, 7.9), (2016, 12.2), (2017, 17.5),
            (2018, 25.7), (2019, 35.0), (2020, 45.4), (2021, 62.2), (2022, 80.1),
            (2023, 90.8), (2024, 107.6), (2025, 124.0)],
}


@dataclass
class Company:
    name: str
    observed: list[tuple[datetime.date, float, str, str]]
    targets: list[tuple[datetime.date, float, str, str]]
    projection_model: list[tuple[int, float, float]]
    annual_actual: list[tuple[int, float]]
    zoom_start: datetime.date
    zoom_end: datetime.date
    basis_note: str = ""

    @property
    def annual_target(self):
        return [(y, annual_from_dec(dec, g)) for y, dec, g in self.projection_model]


OPENAI = Company(
    name="OpenAI",
    observed=DATA,
    targets=PROJECTED,
    projection_model=PROJECTION_MODEL,
    annual_actual=OPENAI_ANNUAL_ACTUAL,
    zoom_start=datetime.date(2024, 9, 1),
    zoom_end=datetime.date(2026, 12, 1),
)

# Anthropic, gross basis (books AWS Bedrock / Google Vertex sales gross, while
# OpenAI books Azure net). Sources in anthropic.md "Observed Revenue".
ANTHROPIC_DATA = [
    (datetime.date(2025, 1, 1), 1 / 12, "Jan 2025", "~\\$1B run rate (Anthropic)"),
    (datetime.date(2025, 5, 1), 0.787 / 3, "Q2 2025", "\\$787M/quarter (Bloomberg)"),
    (datetime.date(2025, 8, 1), 5 / 12, "Aug 2025", ">\\$5B run rate (Anthropic)"),
    (datetime.date(2025, 10, 1), 7 / 12, "Oct 2025", "~\\$7B run rate (Reuters)"),
    (datetime.date(2025, 12, 1), 9 / 12, "Dec 2025", "~\\$9B run rate (Anthropic)"),
    (datetime.date(2026, 2, 1), 4.73 / 3, "Q1 2026", "\\$4.73B/quarter (Bloomberg)"),
    (datetime.date(2026, 2, 12), 14 / 12, "", ""),
    (datetime.date(2026, 2, 28), 19 / 12, "end Feb 2026", "\\$19B run rate (Amodei)"),
    (datetime.date(2026, 4, 1), 30 / 12, "Apr 2026", ">\\$30B run rate (Anthropic)"),
    (datetime.date(2026, 5, 1), 11.6 / 3, "Q2 2026", "\\$11.6B/quarter"),
    (datetime.date(2026, 5, 7), 47 / 12, "May 2026", ">\\$47B run rate (Anthropic)"),
    (datetime.date(2026, 7, 31), 65 / 12, "Jul 2026", ">\\$65B run rate (Bloomberg/CNBC)"),
    (datetime.date(2026, 8, 15), 16.8 / 3, "Q3 2026", "\\$16.8B/quarter"),
]
ANTHROPIC_PROJECTION_MODEL = [
    (2026, 6.4, 0.033),
    (2027, 12.5, 0.057),
    (2028, 20.0, 0.040),
    (2029, 27.9, 0.028),
    (2030, 35.2, 0.020),
]
ANTHROPIC_PROJECTED = [
    (datetime.date(2024, 12, 1), 0.85 / 12, "Dec 2024", ">\\$850M run rate target (Dec 2023)"),
    (datetime.date(2025, 12, 1), 9 / 12, "Dec 2025", "\\$9B run rate target (Oct 2025)"),
    (datetime.date(2026, 12, 1), 26 / 12, "Dec 2026", "\\$26B best-case run rate (Oct 2025)"),
    (datetime.date(2028, 12, 1), dec_from_annual(195, 0.040), "Dec 2028",
     "reversed from \\$190-200B 2028 target (4%/mo)"),
]
# 2026 = actual Q1-Q3 plus Q4 extrapolated from the Q3 fit (3.3%/mo from the
# \$65B end-July run rate); see anthropic.md "Growth fit".
_jul26 = 65 / 12
ANTHROPIC_ANNUAL_ACTUAL = [
    (2024, 0.4), (2025, 4.6),
    (2026, 4.73 + 11.6 + 16.8 + sum(_jul26 * 1.033 ** k for k in (3, 4, 5))),
]
ANTHROPIC = Company(
    name="Anthropic",
    observed=ANTHROPIC_DATA,
    targets=ANTHROPIC_PROJECTED,
    projection_model=ANTHROPIC_PROJECTION_MODEL,
    annual_actual=ANTHROPIC_ANNUAL_ACTUAL,
    zoom_start=datetime.date(2024, 11, 1),
    zoom_end=datetime.date(2026, 12, 1),
    basis_note=" (gross basis)",
)
COMP_COLORS = {
    "Google Search": "#8250df",
    "Google Cloud": "#2da44e",
    "YouTube ads": "#cf222e",
    "Azure (est.)": "#0a7f84",
    "AWS": "#6e4b2a",
}


def draw_curves(ax, company: Company):
    ax.plot([p[0] for p in company.observed], [p[1] for p in company.observed],
            marker="o", color="#1f6feb", linewidth=2, markersize=7,
            label="observed")
    ax.plot([p[0] for p in company.targets], [p[1] for p in company.targets],
            marker="s", color="#d29922", linewidth=2, markersize=7,
            linestyle="--", label=f"{company.name} committed targets")
    ax.set_xlabel("Date")
    ax.set_ylabel("Monthly revenue (\\$B)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")


def annotate(ax, points, fmt):
    texts = []
    for d, v, label, note in points:
        if not label:
            continue
        texts.append(ax.text(mdates.date2num(d), v,
                             fmt.format(label=label, v=v, note=note),
                             ha="center", fontsize=7))
    adjust_text(texts, ax=ax,
                arrowprops=dict(arrowstyle="-", color="gray", lw=0.5),
                expand=(1.3, 1.6))


def draw_row(axes, company: Company, other: Company | None = None):
    ax1, ax2, ax3 = axes
    last_observed = max(p[0] for p in company.observed)

    draw_curves(ax1, company)
    ax1.set_title(f"{company.name}{company.basis_note}: observed monthly revenue (through {last_observed:%b %Y})")
    ax1.set_xlim(company.zoom_start, company.zoom_end)
    ax1.set_ylim(0, max(p[1] for p in company.observed) * 1.4)
    ax1.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax1.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    annotate(ax1, company.observed, "{label}\n\\${v:.2f}B\n{note}")

    draw_curves(ax2, company)
    ax2.set_title(f"{company.name}{company.basis_note}: observed vs {company.name}'s committed targets")
    ax2.set_ylim(0, max(p[1] for p in company.targets) * 1.2)
    ax2.xaxis.set_major_locator(mdates.YearLocator())
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    annotate(ax2, company.targets, "{label}\n\\${v:.1f}B/mo\n{note}")

    # Total annual revenue (not ARR) vs calendar year.
    ax3.plot([y for y, _ in company.annual_actual],
             [v for _, v in company.annual_actual],
             marker="o", color="#1f6feb", linewidth=2.5, markersize=8,
             label=f"{company.name} (actual/est.)")
    ax3.plot([y for y, _ in company.annual_target],
             [v for _, v in company.annual_target],
             marker="s", color="#d29922", linewidth=2.5, markersize=8,
             linestyle="--", label=f"{company.name} (annual targets)")
    if other is not None:
        ax3.plot([y for y, _ in other.annual_actual],
                 [v for _, v in other.annual_actual],
                 marker="o", color="gray", linewidth=1.5, alpha=0.4,
                 label=f"{other.name}{other.basis_note} (actual/est.)")
    for name, series in COMPARABLES_ANNUAL.items():
        ax3.plot([y for y, _ in series], [v for _, v in series], marker=".",
                 markersize=6, linewidth=1.5, alpha=0.85,
                 color=COMP_COLORS[name], label=name)
    ax3.set_title(f"Annual revenue: {company.name}{company.basis_note} vs comparable product segments")
    ax3.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax3.set_xlabel("Calendar year")
    ax3.set_ylabel("Annual revenue (\\$B)")
    ax3.grid(True, alpha=0.3)
    ax3.legend(loc="upper left", fontsize=8)


if __name__ == "__main__":
    fig, axes = plt.subplots(2, 3, figsize=(22, 12))
    draw_row(axes[0], OPENAI, ANTHROPIC)
    draw_row(axes[1], ANTHROPIC, OPENAI)
    annual_max = max(ax.get_ylim()[1] for ax in axes[:, 2])
    for ax in axes[:, 2]:
        ax.set_ylim(0, annual_max)
    fig.text(0.5, 0.005, "Anthropic books cloud-partner (AWS Bedrock, Google "
             "Vertex) sales gross; OpenAI books Azure net. Anthropic figures "
             "are likely ~8-27% higher than on OpenAI's basis.",
             ha="center", fontsize=9, style="italic")
    for ax in axes.flat:
        plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig("revenue_observed.png", dpi=150)
    print("Wrote revenue_observed.png")
