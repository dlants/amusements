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
import numpy as np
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


_JULY26_G = (350 / 36) ** (1 / 48) - 1
PROJECTED = [
    (datetime.date(2025, 12, 1), dec_from_annual(13, 0.10), "Dec 2025",
     "reversed from \\$13B 2025 target (10%/mo)", datetime.date(2025, 7, 1)),
    (datetime.date(2026, 12, 1), 70 / 12, "Dec 2026",
     "\\$70B+ ARR year-end expectation (Bloomberg)", datetime.date(2026, 10, 8)),
    (datetime.date(2028, 12, 1), 100 / 12, "Dec 2028", "\\$100B ARR target", datetime.date(2025, 7, 1)),
    (datetime.date(2030, 12, 1), 200 / 12, "Dec 2030", "\\$200B ARR target", datetime.date(2025, 7, 1)),
    # July 2026 plan (FT): $36B in 2026, $350B in 2030, full-year revenue.
    # Reversed at the plan's own implied growth (36 -> 350 over 4 years).
    (datetime.date(2026, 12, 1), dec_from_annual(36, _JULY26_G), "Dec 2026",
     "reversed from \\$36B 2026 plan (FT)", datetime.date(2026, 7, 1)),
    (datetime.date(2030, 12, 1), dec_from_annual(350, _JULY26_G), "Dec 2030",
     "reversed from \\$350B 2030 plan (FT)", datetime.date(2026, 7, 1)),
]

OPENAI_ANNUAL_ACTUAL = [(2024, 3.7), (2025, 13.07)]
# Latest committed full-year revenue plan: July 2026 presentation reported by
# the FT (Sep 18 2026). Intermediate years weren't reported (only ~$840B
# cumulative 2026-2030), so they aren't plotted.
OPENAI_ANNUAL_COMMITTED = [(2026, 36, "July 2026 plan (FT)"),
                           (2030, 350, "July 2026 plan (FT)")]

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
    targets: list[tuple[datetime.date, float, str, str, datetime.date]]
    # (year, full-year revenue $B, note): only years the company has
    # committed to with investors; no interpolated or extrapolated years.
    annual_committed: list[tuple[int, float, str]]
    annual_actual: list[tuple[int, float]]
    zoom_start: datetime.date
    zoom_end: datetime.date
    color: str
    basis_note: str = ""

    @property
    def prediction_curves(self):
        """One polyline per prediction: the observed run rate on the day it
        was made, then each of its targets in date order."""
        obs = sorted(self.observed)
        ox = [mdates.date2num(p[0]) for p in obs]
        oy = [p[1] for p in obs]
        curves = []
        for made in sorted({t[4] for t in self.targets}):
            start = float(np.interp(mdates.date2num(made), ox, oy))
            pts = sorted((t[0], t[1]) for t in self.targets if t[4] == made)
            curves.append([(made, start)] + pts)
        return curves



OPENAI = Company(
    name="OpenAI",
    observed=DATA,
    targets=PROJECTED,
    annual_committed=OPENAI_ANNUAL_COMMITTED,
    annual_actual=OPENAI_ANNUAL_ACTUAL,
    zoom_start=datetime.date(2024, 9, 1),
    color="#1f6feb",
    zoom_end=datetime.date(2026, 12, 1),
)

# Anthropic, gross basis (books AWS Bedrock / Google Vertex sales gross, while
# OpenAI books Azure net). Sources in anthropic.md "Observed Revenue".
ANTHROPIC_DATA = [
    # Unlabeled: before the zoom window; anchors the Dec 2023 prediction.
    (datetime.date(2023, 9, 1), 0.1 / 12, "", ""),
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
ANTHROPIC_PROJECTED = [
    (datetime.date(2024, 12, 1), 0.85 / 12, "Dec 2024", ">\\$850M run rate target (Dec 2023)", datetime.date(2023, 12, 1)),
    (datetime.date(2025, 12, 1), 9 / 12, "Dec 2025", "\\$9B run rate target (Oct 2025)", datetime.date(2025, 10, 1)),
    (datetime.date(2026, 12, 1), 26 / 12, "Dec 2026", "\\$26B best-case run rate (Oct 2025)", datetime.date(2025, 10, 1)),
    (datetime.date(2028, 12, 1), dec_from_annual(195, 0.040), "Dec 2028",
     "reversed from \\$190-200B 2028 target (4%/mo)", datetime.date(2026, 8, 17)),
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
    annual_committed=[(2028, 195, "\\$190-200B 2028 forecast (Reuters, Aug 2026)")],
    annual_actual=ANTHROPIC_ANNUAL_ACTUAL,
    zoom_start=datetime.date(2024, 11, 1),
    zoom_end=datetime.date(2026, 12, 1),
    color="#e8710a",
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
            marker="o", color=company.color, linewidth=2, markersize=7,
            label=f"{company.name}{company.basis_note} observed")
    for i, curve in enumerate(company.prediction_curves):
        ax.plot([p[0] for p in curve], [p[1] for p in curve],
                color=company.color, alpha=0.6, linewidth=2, linestyle="--",
                label=f"{company.name} committed targets" if i == 0 else None)
        ax.plot([p[0] for p in curve[1:]], [p[1] for p in curve[1:]],
                marker="s", color=company.color, alpha=0.6, markersize=7,
                linestyle="none")
    ax.set_xlabel("Date")
    ax.set_ylabel("Monthly revenue (\\$B)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left")


def densify(points, n=40):
    """Sample points along a polyline so adjustText can steer labels off it."""
    xs, ys = [], []
    nums = [(mdates.date2num(p[0]), p[1]) for p in points]
    for (x0, y0), (x1, y1) in zip(nums, nums[1:]):
        for k in range(n):
            t = k / n
            xs.append(x0 + (x1 - x0) * t)
            ys.append(y0 + (y1 - y0) * t)
    xs.append(nums[-1][0])
    ys.append(nums[-1][1])
    return xs, ys


def annotate(ax, points, fmt, avoid=(), colors=None):
    """`avoid` is a list of polylines (lists of (date, value, ...)) that labels
    should not cover; the labeled points themselves are always avoided."""
    texts, tx, ty = [], [], []
    for i, (d, v, label, note) in enumerate(points):
        if not label:
            continue
        x = mdates.date2num(d)
        texts.append(ax.text(x, v, fmt.format(label=label, v=v, note=note),
                             ha="center", fontsize=7,
                             color=colors[i] if colors else "black"))
        tx.append(x)
        ty.append(v)
    ax_, ay_ = list(tx), list(ty)
    for line in avoid:
        lx, ly = densify(line)
        ax_ += lx
        ay_ += ly
    adjust_text(texts, x=ax_, y=ay_, target_x=tx, target_y=ty, ax=ax,
                arrowprops=dict(arrowstyle="-", color="gray", lw=0.5),
                expand=(1.3, 1.6), force_static=(0.4, 0.8),
                force_explode=(0.3, 1.0))


def draw_observed(ax, company: Company):
    last_observed = max(p[0] for p in company.observed)
    draw_curves(ax, company)
    ax.set_title(f"{company.name}{company.basis_note}: observed monthly revenue (through {last_observed:%b %Y})")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=3))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    annotate(ax, company.observed, "{label}\n\\${v:.2f}B\n{note}",
             avoid=[company.observed, company.targets])


def draw_targets(ax, companies: list[Company]):
    for company in companies:
        draw_curves(ax, company)
    ax.set_title("Observed vs committed targets: OpenAI and Anthropic")
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    # One annotate call so adjustText sees both companies' labels at once.
    annotate(ax, [(d, v, f"{c.name} {label}", note)
                  for c in companies for d, v, label, note, _ in c.targets],
             "{label}\n\\${v:.1f}B/mo\n{note}",
             avoid=[c.observed for c in companies]
             + [curve for c in companies for curve in c.prediction_curves],
             colors=[c.color for c in companies for _ in c.targets])


def draw_annual(ax, companies: list[Company]):
    """Total annual revenue (not ARR) vs calendar year."""
    for name, series in COMPARABLES_ANNUAL.items():
        ax.plot([y for y, _ in series], [v for _, v in series], marker=".",
                markersize=6, linewidth=1.5, alpha=0.6,
                color=COMP_COLORS[name], label=name)
    for company in companies:
        ax.plot([y for y, _ in company.annual_actual],
                [v for _, v in company.annual_actual],
                marker="o", color=company.color, linewidth=2.5, markersize=8,
                label=f"{company.name}{company.basis_note} (actual/est.)")
        # Dashed from the latest actual/estimate to each committed year.
        curve = company.annual_actual[-1:] + [(y, v) for y, v, _ in company.annual_committed]
        ax.plot([y for y, _ in curve], [v for _, v in curve],
                color=company.color, alpha=0.6, linewidth=2.5, linestyle="--")
        ax.plot([y for y, _, _ in company.annual_committed],
                [v for _, v, _ in company.annual_committed],
                marker="s", color=company.color, alpha=0.6, markersize=8,
                linestyle="none", label=f"{company.name} committed annual revenue")
        for y, v, note in company.annual_committed:
            ax.annotate(f"\\${v:.0f}B\n{note}", (y, v), textcoords="offset points",
                        xytext=(-8, 0), ha="right", va="center", fontsize=8,
                        color=company.color)
    ax.set_title("Annual revenue: OpenAI and Anthropic vs comparable product segments")
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))
    ax.set_xlabel("Calendar year")
    ax.set_ylabel("Annual revenue (\\$B)")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="upper left", fontsize=9)


if __name__ == "__main__":
    companies = [OPENAI, ANTHROPIC]
    fig = plt.figure(figsize=(22, 20))
    gs = fig.add_gridspec(3, 2, height_ratios=(1, 1, 1.2))
    observed_axes = [fig.add_subplot(gs[0, 0])]
    observed_axes.append(fig.add_subplot(gs[0, 1], sharex=observed_axes[0],
                                         sharey=observed_axes[0]))
    target_ax = fig.add_subplot(gs[1, :])
    annual_ax = fig.add_subplot(gs[2, :])

    # Limits are set before drawing so adjustText places labels against the
    # final axes.
    observed_axes[0].set_xlim(min(c.zoom_start for c in companies),
                              max(c.zoom_end for c in companies))
    observed_axes[0].set_ylim(
        0, max(p[1] for c in companies for p in c.observed) * 1.4)
    target_ax.set_ylim(
        0, max(p[1] for c in companies for p in c.targets) * 1.2)
    target_ax.set_xlim(
        min([p[0] for c in companies for p in c.observed + c.targets]
            + [t[4] for c in companies for t in c.targets]),
        datetime.date(2031, 6, 1))

    for ax, company in zip(observed_axes, companies):
        draw_observed(ax, company)
    draw_targets(target_ax, companies)
    draw_annual(annual_ax, companies)

    fig.text(0.5, 0.005, "Anthropic books cloud-partner (AWS Bedrock, Google "
             "Vertex) sales gross; OpenAI books Azure net. Anthropic figures "
             "are likely ~8-27% higher than on OpenAI's basis.",
             ha="center", fontsize=9, style="italic")
    for ax in fig.axes:
        plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig("revenue_observed.png", dpi=150)
    print("Wrote revenue_observed.png")
