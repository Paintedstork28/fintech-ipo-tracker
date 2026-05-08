"""
Fintech Valuation Tracker — Animated MP4 for LinkedIn
Shows valuation, revenue, and revenue multiples across 2022-2025
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.animation import FuncAnimation, FFMpegWriter
import numpy as np
import os

# ── Data ──────────────────────────────────────────────────────────────────────
# (company, sector, color, [(year, valuation_bn, revenue_mn, multiple)])
# Revenue in USD millions, Valuation in USD billions

INDIA = [
    ("PhonePe", "Payments", "#2196F3", [
        ("FY22", 5.5, 219, 25.1), ("FY23", 12.0, 355, 33.8),
        ("FY24", 14.5, 610, 23.8), ("FY25", 14.5, 847, 17.1)]),
    ("Razorpay", "Payments", "#1976D2", [
        ("FY22", 7.5, 192, 39.1), ("FY23", 7.5, 227, 33.0),
        ("FY24", 7.5, 372, 20.2), ("FY25", 9.2, 483, 19.0)]),
    ("CRED", "Lending", "#F44336", [
        ("FY22", 6.4, 53, 120.8), ("FY23", 6.4, 171, 37.4),
        ("FY24", 6.4, 298, 21.5), ("FY25", 3.5, 326, 10.7)]),
    ("Zerodha", "Wealthtech", "#4CAF50", [
        ("FY22", 10.5, 561, 18.7), ("FY23", 10.5, 823, 12.8),
        ("FY24", 10.5, 997, 10.5), ("FY25", 10.5, 997, 10.5)]),
    ("Pine Labs", "Payments", "#42A5F5", [
        ("FY22", 5.0, 136, 36.8), ("FY23", 3.0, 195, 15.4),
        ("FY24", 3.5, 213, 16.4), ("FY25", 5.5, 271, 20.3)]),
    ("BharatPe", "Lending", "#EF5350", [
        ("FY22", 2.85, 61, 46.7), ("FY23", 2.85, 126, 22.6),
        ("FY24", 2.85, 172, 16.6), ("FY25", 2.85, 198, 14.4)]),
    ("Perfios", "Infrastructure", "#FF9800", [
        ("FY22", 0.8, 18, 44.4), ("FY23", 0.9, 50, 18.0),
        ("FY24", 1.0, 67, 14.9), ("FY25", 1.0, 67, 14.9)]),
    ("Zeta", "Infrastructure", "#FFA726", [
        ("FY22", 1.5, 82, 18.3), ("FY23", 1.5, 100, 15.0),
        ("FY24", 1.5, 108, 13.9), ("FY25", 2.0, 108, 18.5)]),
    ("Juspay", "Payments", "#64B5F6", [
        ("FY22", 0.5, 20, 25.0), ("FY23", 0.5, 30, 16.7),
        ("FY24", 0.5, 38, 13.2), ("FY25", 1.0, 62, 16.1)]),
]

GLOBAL = [
    ("Stripe", "Payments", "#6A1B9A", [
        ("2022", 50.0, 2800, 17.9), ("2023", 50.0, 3800, 13.2),
        ("2024", 70.0, 5100, 13.7), ("2025", 91.5, 5100, 17.9)]),
    ("Revolut", "Neobanking", "#00897B", [
        ("2022", 33.0, 1100, 30.0), ("2023", 33.0, 2200, 15.0),
        ("2024", 45.0, 4000, 11.3), ("2025", 75.0, 4000, 18.8)]),
    ("Klarna", "Lending", "#C62828", [
        ("2022", 6.7, 1850, 3.6), ("2023", 7.8, 2270, 3.4),
        ("2024", 14.6, 2810, 5.2), ("2025", 15.0, 2810, 5.3)]),
    ("Checkout.com", "Payments", "#7B1FA2", [
        ("2022", 11.0, 206, 53.4), ("2023", 9.4, 376, 25.0),
        ("2024", 9.4, 488, 19.3), ("2025", 12.0, 488, 24.6)]),
    ("Plaid", "Infrastructure", "#E65100", [
        ("2022", 13.4, 275, 48.7), ("2023", 13.4, 308, 43.5),
        ("2024", 13.4, 390, 34.4), ("2025", 6.1, 430, 14.2)]),
    ("Brex", "Corp Finance", "#5D4037", [
        ("2022", 12.3, 215, 57.2), ("2023", 12.3, 319, 38.6),
        ("2024", 12.3, 500, 24.6), ("2025", 5.15, 700, 7.4)]),
]

ALL = INDIA + GLOBAL
YEARS = ["FY22 / 2022", "FY23 / 2023", "FY24 / 2024", "FY25 / 2025"]
YEAR_IDX = [0, 1, 2, 3]

SECTOR_COLORS = {
    "Payments": "#2196F3",
    "Lending": "#F44336",
    "Wealthtech": "#4CAF50",
    "Infrastructure": "#FF9800",
    "Neobanking": "#00897B",
    "Corp Finance": "#795548",
}

# ── Figure Setup ──────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(19.2, 10.8), facecolor='#0D1117')
fig.subplots_adjust(left=0.06, right=0.97, top=0.88, bottom=0.08, wspace=0.3, hspace=0.35)

ax_val = fig.add_subplot(131)
ax_rev = fig.add_subplot(132)
ax_mul = fig.add_subplot(133)

AXES = [ax_val, ax_rev, ax_mul]
BG = '#0D1117'
TEXT = '#E6EDF3'
GRID = '#21262D'
SUBTLE = '#8B949E'

for ax in AXES:
    ax.set_facecolor(BG)
    ax.tick_params(colors=TEXT, labelsize=9)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(GRID)
    ax.spines['bottom'].set_color(GRID)
    ax.grid(axis='x', color=GRID, linewidth=0.5, alpha=0.5)

# Title
title_text = fig.suptitle('', fontsize=24, fontweight='bold', color=TEXT, y=0.96)
subtitle = fig.text(0.5, 0.92, '', ha='center', fontsize=13, color=SUBTLE)

# Legend
legend_x = 0.06
for i, (sector, color) in enumerate(SECTOR_COLORS.items()):
    fig.text(legend_x + i * 0.14, 0.035, f'● {sector}', fontsize=10,
             color=color, fontweight='bold', ha='left')

source_text = fig.text(0.97, 0.015, 'Sources: MCA filings, Entrackr, Inc42, Sacra, Crunchbase, TechCrunch, Bloomberg',
                       fontsize=7, color=SUBTLE, ha='right', style='italic')

# ── Animation Frames ──────────────────────────────────────────────────────────
# Frame structure:
#   - 30 frames intro (title card)
#   - 60 frames per year (4 years = 240 frames) with transitions
#   - 30 frames outro
# Total: ~300 frames at 10fps = 30 seconds

INTRO_FRAMES = 25
YEAR_FRAMES = 50
TRANSITION_FRAMES = 15
OUTRO_FRAMES = 25
TOTAL_FRAMES = INTRO_FRAMES + 4 * YEAR_FRAMES + 3 * TRANSITION_FRAMES + OUTRO_FRAMES


def get_year_data(year_idx):
    """Get sorted data for a given year index."""
    vals, revs, muls = [], [], []
    for name, sector, color, data in ALL:
        d = data[year_idx]
        sc = SECTOR_COLORS.get(sector, '#888')
        vals.append((name, d[1], sc))
        revs.append((name, d[2], sc))
        muls.append((name, d[3], sc))
    vals.sort(key=lambda x: x[1], reverse=True)
    revs.sort(key=lambda x: x[1], reverse=True)
    muls.sort(key=lambda x: x[1], reverse=True)
    return vals[:12], revs[:12], muls[:12]


def interpolate_data(y1, y2, t):
    """Interpolate between two year datasets. t in [0,1]."""
    d1 = {item[0]: item for item in y1}
    d2 = {item[0]: item for item in y2}
    all_names = list(dict.fromkeys([x[0] for x in y1] + [x[0] for x in y2]))
    result = []
    for name in all_names:
        if name in d1 and name in d2:
            v = d1[name][1] * (1 - t) + d2[name][1] * t
            result.append((name, v, d1[name][2]))
        elif name in d2:
            result.append((name, d2[name][1] * t, d2[name][2]))
        elif name in d1:
            result.append((name, d1[name][1] * (1 - t), d1[name][2]))
    result.sort(key=lambda x: x[1], reverse=True)
    return result[:12]


def draw_horizontal_bars(ax, data, title, fmt, max_val=None):
    """Draw horizontal bar chart."""
    ax.clear()
    ax.set_facecolor(BG)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(GRID)
    ax.spines['bottom'].set_color(GRID)
    ax.tick_params(colors=TEXT, labelsize=9)
    ax.grid(axis='x', color=GRID, linewidth=0.5, alpha=0.5)

    if not data:
        return

    names = [d[0] for d in reversed(data)]
    values = [d[1] for d in reversed(data)]
    colors = [d[2] for d in reversed(data)]

    y_pos = np.arange(len(names))
    bars = ax.barh(y_pos, values, height=0.65, color=colors, alpha=0.85,
                   edgecolor='none', zorder=3)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(names, fontsize=9, color=TEXT, fontweight='bold')
    ax.set_title(title, fontsize=14, fontweight='bold', color=TEXT, pad=12)

    if max_val:
        ax.set_xlim(0, max_val * 1.25)

    for bar, val in zip(bars, values):
        label = fmt(val)
        ax.text(bar.get_width() + ax.get_xlim()[1] * 0.02, bar.get_y() + bar.get_height() / 2,
                label, va='center', ha='left', fontsize=8, color=TEXT, fontweight='bold')


def fmt_val(v):
    if v >= 1:
        return f'${v:.1f}B'
    return f'${v * 1000:.0f}M'

def fmt_rev(v):
    if v >= 1000:
        return f'${v / 1000:.1f}B'
    return f'${v:.0f}M'

def fmt_mul(v):
    return f'{v:.1f}x'


# Precompute max values for consistent axes
max_val_all = max(d[1] for _, _, _, data in ALL for d in data)
max_rev_all = max(d[2] for _, _, _, data in ALL for d in data)
max_mul_all = min(max(d[3] for _, _, _, data in ALL for d in data), 60)


def animate(frame):
    """Main animation function."""
    # Intro frames — title card
    if frame < INTRO_FRAMES:
        for ax in AXES:
            ax.clear()
            ax.set_facecolor(BG)
            ax.axis('off')
        if frame == 0:
            ax_rev.text(0.5, 0.6, 'Fintech Valuations\n2022 → 2025', transform=ax_rev.transAxes,
                       fontsize=32, fontweight='bold', color=TEXT, ha='center', va='center')
            ax_rev.text(0.5, 0.35, '15 India + Global Fintechs\nValuation · Revenue · Revenue Multiple',
                       transform=ax_rev.transAxes, fontsize=16, color=SUBTLE, ha='center', va='center')
        title_text.set_text('')
        subtitle.set_text('')
        return

    # Outro frames
    adjusted = frame - INTRO_FRAMES
    total_chart = 4 * YEAR_FRAMES + 3 * TRANSITION_FRAMES
    if adjusted >= total_chart:
        for ax in AXES:
            ax.clear()
            ax.set_facecolor(BG)
            ax.axis('off')
        ax_rev.text(0.5, 0.6, 'Key Takeaway', transform=ax_rev.transAxes,
                   fontsize=28, fontweight='bold', color=TEXT, ha='center', va='center')
        ax_rev.text(0.5, 0.38,
                   'Multiples compressed 60-70%\nacross all sectors globally\n\n'
                   'Payments: 15-20x  ·  Infra: 13-15x\n'
                   'Wealthtech: 10x  ·  Lending: 2-11x',
                   transform=ax_rev.transAxes, fontsize=15, color=SUBTLE,
                   ha='center', va='center', linespacing=1.6)
        title_text.set_text('')
        subtitle.set_text('Data as of Feb 2026 · @ambikapande')
        return

    # Determine current year and transition state
    pos = adjusted
    year_idx = 0
    t = 0  # transition progress (0 = at year, >0 = transitioning to next)
    in_transition = False

    for i in range(4):
        block = YEAR_FRAMES + (TRANSITION_FRAMES if i < 3 else 0)
        if pos < block:
            year_idx = i
            if pos >= YEAR_FRAMES and i < 3:
                in_transition = True
                t = (pos - YEAR_FRAMES) / TRANSITION_FRAMES
            break
        pos -= block

    year_labels = ["2022", "2023", "2024", "2025"]

    if in_transition:
        v1, r1, m1 = get_year_data(year_idx)
        v2, r2, m2 = get_year_data(year_idx + 1)
        vals = interpolate_data(v1, v2, t)
        revs = interpolate_data(r1, r2, t)
        muls = interpolate_data(m1, m2, t)
        title_text.set_text(f'{year_labels[year_idx]} → {year_labels[year_idx + 1]}')
        subtitle.set_text('Transitioning...')
    else:
        vals, revs, muls = get_year_data(year_idx)
        title_text.set_text(f'Fintech Tracker — {year_labels[year_idx]}')
        subtitle.set_text(YEARS[year_idx])

    draw_horizontal_bars(ax_val, vals, 'Valuation', fmt_val, max_val_all)
    draw_horizontal_bars(ax_rev, revs, 'Annual Revenue', fmt_rev, max_rev_all)
    draw_horizontal_bars(ax_mul, muls, 'Revenue Multiple', fmt_mul, max_mul_all)


# ── Render ────────────────────────────────────────────────────────────────────
print(f"Rendering {TOTAL_FRAMES} frames...")
anim = FuncAnimation(fig, animate, frames=TOTAL_FRAMES, interval=100, repeat=False)

output_dir = os.path.dirname(os.path.abspath(__file__))
output_path = os.path.join(output_dir, 'fintech-tracker-2026.mp4')

writer = FFMpegWriter(fps=10, metadata={'title': 'Fintech Valuation Tracker 2022-2025'},
                      bitrate=3000)
anim.save(output_path, writer=writer, dpi=100)
print(f"Saved to: {output_path}")
plt.close()
