"""Fit Anthropic's intra-year monthly growth and a decaying-growth projection.

Anchors (anthropic.md): 2025 revenue ~$4.6B, run rate ~$1B start-2025 and ~$9B
end-2025, 2026 quarters $4.73B / $11.6B / $16.8B, 2028 target $190-200B
(Aug 2026). All figures are Anthropic's gross basis.
"""
from scipy.optimize import brentq, minimize_scalar


def annual_from_dec(dec, g):
    return dec * sum((1 + g) ** -k for k in range(12))


# 2025: Dec monthly run rate = $9B / 12; solve g so the 12 months sum to $4.6B.
dec25 = 9 / 12
g25 = brentq(lambda g: annual_from_dec(dec25, g) - 4.6, 0.0, 1.0)
jan25_arr = dec25 / (1 + g25) ** 11 * 12
print(f"2025: g={g25:.3f}/mo  annual={annual_from_dec(dec25, g25):.2f} (4.6)"
      f"  Jan run rate={jan25_arr:.2f} (~1.0)")

# 2026: monthly revenue m_k = dec25*(1+g)^k, k=1..12; least-squares on Q1-Q3.
Q = [4.73, 11.6, 16.8]


def quarters(g):
    m = [dec25 * (1 + g) ** k for k in range(1, 13)]
    return [sum(m[3 * i:3 * i + 3]) for i in range(4)], m


g26 = minimize_scalar(lambda g: sum((a - b) ** 2 / b ** 2 for a, b in
                                    zip(quarters(g)[0], Q)),
                      bounds=(0, 1), method="bounded").x
q26, m26 = quarters(g26)
print(f"2026: g={g26:.3f}/mo")
for i, (fit, obs) in enumerate(zip(q26, Q)):
    print(f"  Q{i+1}: fit {fit:.2f} obs {obs:.2f} resid {100*(fit/obs-1):+.1f}%")
print(f"  Q4 fit {q26[3]:.2f}; 2026 annual {sum(q26):.1f}")
for label, k, obs in [("Feb 12", 2, 14), ("end Feb", 2, 19), ("Apr 1", 3, 30),
                      ("May 7", 5, 47), ("end Jul", 7, 65)]:
    print(f"  run rate {label}: fit {12*m26[k-1]:.1f} obs {obs}")
dec26 = m26[-1]
print(f"  Dec 2026 run rate {12*dec26:.0f} (investor est. ~110)")


# The single-exponential 2026 fit misses the shape: growth decelerated within
# the year. Re-fit Q3 alone: July monthly = $65B/12 (end-July run rate) and the
# quarter sums to $16.8B, giving the late-2026 growth rate.
jul = 65 / 12
g_q3 = brentq(lambda g: jul * (1 + (1 + g) + (1 + g) ** 2) - 16.8, -0.5, 0.5)
dec26 = jul * (1 + g_q3) ** 5
print(f"\nQ3 2026 fit: g={g_q3:.3f}/mo, Dec 2026 run rate {12*dec26:.0f}"
      f" (investor est. ~110)")

# Projection: growth decays yearly by R (OpenAI's model decays ~0.7x/yr);
# solve 2027 growth so 2028 revenue hits the $195B target midpoint.
R = 0.7


def path(g27):
    dec, g, rows = dec26, g27, [(2026, dec26, g_q3)]
    for y in range(2027, 2031):
        dec *= (1 + g) ** 12
        rows.append((y, dec, g))
        g *= R
    return rows


g27 = brentq(lambda g: annual_from_dec(*path(g)[2][1:]) - 195, 0.0, 0.5)
print(f"PROJECTION_MODEL (decay R={R}):")
targets = {2027: 55, 2028: 195, 2029: 148}
for y, dec, g in path(g27):
    ann = annual_from_dec(dec, g)
    t = targets.get(y)
    tt = f" target {t} resid {100*(ann/t-1):+.0f}%" if t else ""
    print(f"    ({y}, {dec:.1f}, {g:.3f}),  # annual {ann:.0f},"
          f" exit run rate {12*dec:.0f}{tt}")
