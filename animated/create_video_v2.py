"""
Fintech Valuation Tracker v2 — 15s LinkedIn MP4
Sections: Revenue → Valuation → Revenue Multiple → Trends → Sector Table
Uses real logos where available, colored placeholders for rest
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from matplotlib.animation import FuncAnimation, FFMpegWriter
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import os

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(BASE), '..', 'assets')
ASSETS = '/Users/ambikapande/Desktop/claude-projects/assets'
LOGO_DIR = os.path.join(BASE, 'logos')
os.makedirs(LOGO_DIR, exist_ok=True)

# ── Colors ────────────────────────────────────────────────────────────────────
BG = '#0D1117'
TEXT = '#E6EDF3'
GRID = '#21262D'
SUBTLE = '#8B949E'
ACCENT = '#58A6FF'

SECTOR_COLORS = {
    "Payments": "#2196F3",
    "Lending": "#F44336",
    "Wealthtech": "#4CAF50",
    "Infrastructure": "#FF9800",
    "Neobanking": "#00897B",
    "Corp Finance": "#795548",
}

# ── Generate placeholder logos ────────────────────────────────────────────────
def make_placeholder(name, color, size=64):
    """Create a colored circle with initials."""
    path = os.path.join(LOGO_DIR, f'{name}.png')
    if os.path.exists(path):
        return path
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r, g, b = int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)
    draw.ellipse([2, 2, size - 3, size - 3], fill=(r, g, b, 230))
    initials = name[0]
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", size // 2)
    except Exception:
        font = ImageFont.load_default()
    bbox = draw.textbbox((0, 0), initials, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((size - tw) / 2, (size - th) / 2 - 4), initials, fill='white', font=font)
    img.save(path)
    return path

# ── Logo paths ────────────────────────────────────────────────────────────────
LOGO_MAP = {
    'PhonePe': os.path.join(ASSETS, 'Phonepe.png'),
    'Razorpay': os.path.join(ASSETS, 'razorpay.png'),
    'Stripe': os.path.join(ASSETS, 'Stripe.png'),
    'Zerodha': os.path.join(ASSETS, 'Zerodha.png'),
}

PLACEHOLDER_COMPANIES = {
    'CRED': '#F44336', 'Pine Labs': '#42A5F5', 'BharatPe': '#EF5350',
    'Perfios': '#FF9800', 'Zeta': '#FFA726', 'Juspay': '#64B5F6',
    'Revolut': '#00897B', 'Klarna': '#C62828', 'Checkout.com': '#7B1FA2',
    'Plaid': '#E65100', 'Brex': '#795548',
}

for name, color in PLACEHOLDER_COMPANIES.items():
    LOGO_MAP[name] = make_placeholder(name, color)

def load_logo(name):
    path = LOGO_MAP.get(name)
    if path and os.path.exists(path):
        try:
            img = Image.open(path).convert('RGBA')
            img = img.resize((28, 28), Image.LANCZOS)
            return np.array(img)
        except Exception:
            pass
    return None

# Preload all logos
LOGOS = {name: load_logo(name) for name in LOGO_MAP}

# ── Company Data ──────────────────────────────────────────────────────────────
# (name, sector, [(year_label, valuation_bn, revenue_mn, multiple)])
COMPANIES = [
    ("PhonePe", "Payments", [
        ("2022", 5.5, 219, 25.1), ("2023", 12.0, 355, 33.8),
        ("2024", 14.5, 610, 23.8), ("2025", 14.5, 847, 17.1)]),
    ("Razorpay", "Payments", [
        ("2022", 7.5, 192, 39.1), ("2023", 7.5, 227, 33.0),
        ("2024", 7.5, 372, 20.2), ("2025", 9.2, 483, 19.0)]),
    ("CRED", "Lending", [
        ("2022", 6.4, 53, 120.8), ("2023", 6.4, 171, 37.4),
        ("2024", 6.4, 298, 21.5), ("2025", 3.5, 326, 10.7)]),
    ("Zerodha", "Wealthtech", [
        ("2022", 10.5, 561, 18.7), ("2023", 10.5, 823, 12.8),
        ("2024", 10.5, 997, 10.5), ("2025", 10.5, 997, 10.5)]),
    ("Pine Labs", "Payments", [
        ("2022", 5.0, 136, 36.8), ("2023", 3.0, 195, 15.4),
        ("2024", 3.5, 213, 16.4), ("2025", 5.5, 271, 20.3)]),
    ("BharatPe", "Lending", [
        ("2022", 2.85, 61, 46.7), ("2023", 2.85, 126, 22.6),
        ("2024", 2.85, 172, 16.6), ("2025", 2.85, 198, 14.4)]),
    ("Perfios", "Infrastructure", [
        ("2022", 0.8, 18, 44.4), ("2023", 0.9, 50, 18.0),
        ("2024", 1.0, 67, 14.9), ("2025", 1.0, 67, 14.9)]),
    ("Zeta", "Infrastructure", [
        ("2022", 1.5, 82, 18.3), ("2023", 1.5, 100, 15.0),
        ("2024", 1.5, 108, 13.9), ("2025", 2.0, 108, 18.5)]),
    ("Juspay", "Payments", [
        ("2022", 0.5, 20, 25.0), ("2023", 0.5, 30, 16.7),
        ("2024", 0.5, 38, 13.2), ("2025", 1.0, 62, 16.1)]),
    ("Stripe", "Payments", [
        ("2022", 50.0, 2800, 17.9), ("2023", 50.0, 3800, 13.2),
        ("2024", 70.0, 5100, 13.7), ("2025", 91.5, 5100, 17.9)]),
    ("Revolut", "Neobanking", [
        ("2022", 33.0, 1100, 30.0), ("2023", 33.0, 2200, 15.0),
        ("2024", 45.0, 4000, 11.3), ("2025", 75.0, 4000, 18.8)]),
    ("Klarna", "Lending", [
        ("2022", 6.7, 1850, 3.6), ("2023", 7.8, 2270, 3.4),
        ("2024", 14.6, 2810, 5.2), ("2025", 15.0, 2810, 5.3)]),
    ("Checkout.com", "Payments", [
        ("2022", 11.0, 206, 53.4), ("2023", 9.4, 376, 25.0),
        ("2024", 9.4, 488, 19.3), ("2025", 12.0, 488, 24.6)]),
    ("Plaid", "Infrastructure", [
        ("2022", 13.4, 275, 48.7), ("2023", 13.4, 308, 43.5),
        ("2024", 13.4, 390, 34.4), ("2025", 6.1, 430, 14.2)]),
    ("Brex", "Corp Finance", [
        ("2022", 12.3, 215, 57.2), ("2023", 12.3, 319, 38.6),
        ("2024", 12.3, 500, 24.6), ("2025", 5.15, 700, 7.4)]),
]

YEAR_LABELS = ["2022", "2023", "2024", "2025"]

# ── Video Config ──────────────────────────────────────────────────────────────
FPS = 24
DURATION = 15  # seconds
TOTAL_FRAMES = FPS * DURATION  # 360

# Section timing (in seconds)
SECTIONS = [
    ("intro", 0, 1.5),
    ("revenue", 1.5, 5.0),
    ("valuation", 5.0, 8.5),
    ("multiple", 8.5, 11.5),
    ("trends", 11.5, 13.5),
    ("sector_table", 13.5, 15.0),
]

# ── Figure ────────────────────────────────────────────────────────────────────
fig = plt.figure(figsize=(19.2, 10.8), facecolor=BG)

def clear_fig():
    fig.clear()
    fig.set_facecolor(BG)

def get_section(t):
    for name, start, end in SECTIONS:
        if start <= t < end:
            progress = (t - start) / (end - start)
            return name, progress
    return "sector_table", 1.0

def get_year_data(year_idx, metric_idx):
    """metric_idx: 1=valuation, 2=revenue, 3=multiple"""
    items = []
    for name, sector, data in COMPANIES:
        val = data[year_idx][metric_idx]
        color = SECTOR_COLORS.get(sector, '#888')
        items.append((name, val, color, sector))
    items.sort(key=lambda x: x[1], reverse=True)
    return items[:12]

def interpolate_lists(l1, l2, t):
    d1 = {x[0]: x for x in l1}
    d2 = {x[0]: x for x in l2}
    names = list(dict.fromkeys([x[0] for x in l1] + [x[0] for x in l2]))
    result = []
    for n in names:
        if n in d1 and n in d2:
            v = d1[n][1] * (1 - t) + d2[n][1] * t
            result.append((n, v, d1[n][2], d1[n][3]))
        elif n in d2:
            result.append((n, d2[n][1] * t, d2[n][2], d2[n][3]))
        elif n in d1:
            result.append((n, d1[n][1] * (1 - t), d1[n][2], d1[n][3]))
    result.sort(key=lambda x: x[1], reverse=True)
    return result[:12]

def draw_bars(ax, data, title, fmt_func, year_label, max_v, section_label):
    """Draw horizontal bars with logos."""
    names = [d[0] for d in reversed(data)]
    values = [d[1] for d in reversed(data)]
    colors = [d[2] for d in reversed(data)]

    y_pos = np.arange(len(names))
    bars = ax.barh(y_pos, values, height=0.7, color=colors, alpha=0.88,
                   edgecolor='none', zorder=3)

    # Add logos
    for i, (name, val) in enumerate(zip(names, values)):
        logo = LOGOS.get(name)
        if logo is not None:
            im = OffsetImage(logo, zoom=0.85)
            ab = AnnotationBbox(im, (-max_v * 0.05, i), frameon=False,
                               box_alignment=(1.0, 0.5), xycoords='data')
            ax.add_artist(ab)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(names, fontsize=10, color=TEXT, fontweight='bold')
    ax.set_xlim(0, max_v * 1.3)
    ax.set_title(title, fontsize=20, fontweight='bold', color=TEXT, pad=15, loc='left')

    # Year in top right
    ax.text(0.98, 0.97, year_label, transform=ax.transAxes, fontsize=48,
            fontweight='bold', color=ACCENT, alpha=0.3, ha='right', va='top')

    # Section label
    ax.text(0.98, 0.03, section_label, transform=ax.transAxes, fontsize=10,
            color=SUBTLE, ha='right', va='bottom', style='italic')

    for bar, val in zip(bars, values):
        label = fmt_func(val)
        ax.text(bar.get_width() + max_v * 0.015, bar.get_y() + bar.get_height() / 2,
                label, va='center', ha='left', fontsize=10, color=TEXT, fontweight='bold')

    ax.set_facecolor(BG)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(GRID)
    ax.spines['bottom'].set_color(GRID)
    ax.tick_params(colors=TEXT, labelsize=10)
    ax.grid(axis='x', color=GRID, linewidth=0.4, alpha=0.4)

def fmt_val(v):
    return f'${v:.1f}B' if v >= 1 else f'${v * 1000:.0f}M'

def fmt_rev(v):
    return f'${v / 1000:.1f}B' if v >= 1000 else f'${v:.0f}M'

def fmt_mul(v):
    return f'{v:.1f}x'

# Precompute maxes
max_val = max(d[1] for _, _, data in COMPANIES for d in data) * 1.0
max_rev = max(d[2] for _, _, data in COMPANIES for d in data) * 1.0
max_mul = 65.0  # cap for readability

# ── Trends data ───────────────────────────────────────────────────────────────
TRENDS = [
    ("1", "Universal multiple compression", "60x avg → 20x (67% drop)"),
    ("2", "Profitability is table stakes", "Profitable = valuation up; Unprofitable = marked down"),
    ("3", "Payments safest, lending riskiest", "No payment co had a down round"),
    ("4", "Licenses create valuation moats", "Full PA trifecta = strongest position"),
    ("5", "India multiples = Global multiples", "Emerging market premium disappeared"),
    ("6", "Infra = best risk-adjusted bet", "13-15x, profitable, recurring, sticky"),
    ("7", "Neobank shakeout underway", "Revolut won; Open & Jupiter struggling"),
]

SECTOR_TABLE = [
    ("Payments", "15-20x", "$0.5B – $91.5B", "Most consistent premium"),
    ("Infrastructure", "13-15x", "$1.0B – $6.1B", "Stable, B2B SaaS-like"),
    ("Wealthtech", "10-11x", "$7.1B – $10.5B", "Cyclical but profitable"),
    ("Lending", "2-11x", "$0.18B – $6.4B", "Highest risk & volatility"),
    ("Neobanking", "11-33x", "$0.6B – $75B", "Bimodal: winner or bust"),
    ("Corp Finance", "7x", "$5.15B", "Being consolidated"),
]

# ── Animation ─────────────────────────────────────────────────────────────────
def animate(frame):
    t = frame / FPS  # current time in seconds
    section, progress = get_section(t)
    clear_fig()

    if section == "intro":
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_facecolor(BG)
        ax.axis('off')
        alpha = min(1.0, progress * 3)
        ax.text(0.5, 0.55, 'Fintech Valuations  2022 → 2025', fontsize=38,
                fontweight='bold', color=TEXT, ha='center', va='center',
                transform=ax.transAxes, alpha=alpha)
        ax.text(0.5, 0.42, '15 India + Global Fintechs  ·  Revenue · Valuation · Multiples',
                fontsize=16, color=SUBTLE, ha='center', va='center',
                transform=ax.transAxes, alpha=alpha)
        # Sector legend at bottom
        for i, (sector, color) in enumerate(SECTOR_COLORS.items()):
            ax.text(0.12 + i * 0.14, 0.28, f'● {sector}', fontsize=11,
                    color=color, fontweight='bold', ha='left', transform=ax.transAxes, alpha=alpha)
        return

    if section in ("revenue", "valuation", "multiple"):
        ax = fig.add_axes([0.08, 0.08, 0.88, 0.82])

        metric_map = {"revenue": (2, "Annual Revenue (USD)", fmt_rev, max_rev, "REVENUE"),
                      "valuation": (1, "Valuation (USD)", fmt_val, max_val, "VALUATION"),
                      "multiple": (3, "Revenue Multiple (Valuation ÷ Revenue)", fmt_mul, max_mul, "MULTIPLE")}
        m_idx, title, fmt_fn, m_max, label = metric_map[section]

        # Progress through 4 years with transitions
        year_progress = progress * 3.0  # 0 to 3 (covering 4 years with 3 transitions)
        year_idx = min(int(year_progress), 2)
        frac = year_progress - year_idx  # 0 to 1 within transition

        if frac < 0.3:
            # Hold current year
            data = get_year_data(year_idx, m_idx)
            year_label = YEAR_LABELS[year_idx]
        elif frac > 0.7:
            # Hold next year
            data = get_year_data(year_idx + 1, m_idx)
            year_label = YEAR_LABELS[year_idx + 1]
        else:
            # Transition
            t_frac = (frac - 0.3) / 0.4
            d1 = get_year_data(year_idx, m_idx)
            d2 = get_year_data(year_idx + 1, m_idx)
            data = interpolate_lists(d1, d2, t_frac)
            year_label = f'{YEAR_LABELS[year_idx]} → {YEAR_LABELS[year_idx + 1]}'

        draw_bars(ax, data, title, fmt_fn, year_label, m_max, label)

        # Source line
        fig.text(0.5, 0.02, 'Sources: MCA filings · Entrackr · Inc42 · Sacra · Bloomberg · Crunchbase',
                 fontsize=8, color=SUBTLE, ha='center', style='italic')
        return

    if section == "trends":
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_facecolor(BG)
        ax.axis('off')

        ax.text(0.5, 0.93, '7 Observable Trends', fontsize=28, fontweight='bold',
                color=TEXT, ha='center', va='top', transform=ax.transAxes)

        # Reveal trends progressively
        visible = min(7, int(progress * 9) + 1)
        for i, (num, title, detail) in enumerate(TRENDS[:visible]):
            y = 0.82 - i * 0.105
            alpha = 1.0 if i < visible - 1 else min(1.0, (progress * 9 - i) * 2)
            ax.text(0.08, y, num, fontsize=22, fontweight='bold', color=ACCENT,
                    ha='center', va='center', transform=ax.transAxes, alpha=alpha)
            ax.text(0.12, y + 0.01, title, fontsize=14, fontweight='bold', color=TEXT,
                    ha='left', va='center', transform=ax.transAxes, alpha=alpha)
            ax.text(0.12, y - 0.03, detail, fontsize=10, color=SUBTLE,
                    ha='left', va='center', transform=ax.transAxes, alpha=alpha)
        return

    if section == "sector_table":
        ax = fig.add_axes([0, 0, 1, 1])
        ax.set_facecolor(BG)
        ax.axis('off')

        ax.text(0.5, 0.93, 'Sector Valuation Multiples', fontsize=26, fontweight='bold',
                color=TEXT, ha='center', va='top', transform=ax.transAxes)

        # Table header
        headers = ['Sector', 'Multiple Range', 'Valuation Range', 'Observation']
        hx = [0.08, 0.30, 0.50, 0.72]
        for j, (h, x) in enumerate(zip(headers, hx)):
            ax.text(x, 0.82, h, fontsize=12, fontweight='bold', color=ACCENT,
                    ha='left', va='center', transform=ax.transAxes)

        # Divider
        ax.plot([0.06, 0.94], [0.79, 0.79], color=GRID, linewidth=1,
                transform=ax.transAxes, clip_on=False)

        for i, (sector, mult, val_range, obs) in enumerate(SECTOR_TABLE):
            y = 0.73 - i * 0.085
            sc = SECTOR_COLORS.get(sector, SUBTLE)
            ax.text(hx[0], y, f'● {sector}', fontsize=12, color=sc,
                    fontweight='bold', ha='left', va='center', transform=ax.transAxes)
            ax.text(hx[1], y, mult, fontsize=13, color=TEXT, fontweight='bold',
                    ha='left', va='center', transform=ax.transAxes)
            ax.text(hx[2], y, val_range, fontsize=11, color=TEXT,
                    ha='left', va='center', transform=ax.transAxes)
            ax.text(hx[3], y, obs, fontsize=10, color=SUBTLE,
                    ha='left', va='center', transform=ax.transAxes)

        # Bottom takeaway
        ax.text(0.5, 0.16, 'Multiples compressed 60-70% across all sectors (2022 → 2025)',
                fontsize=14, fontweight='bold', color=ACCENT, ha='center',
                va='center', transform=ax.transAxes)
        ax.text(0.5, 0.10, 'Build payments or infrastructure · Invest in lending at the bottom',
                fontsize=12, color=SUBTLE, ha='center', va='center', transform=ax.transAxes)

        ax.text(0.5, 0.03, 'Data as of Feb 2026  ·  @ambikapande',
                fontsize=9, color=SUBTLE, ha='center', style='italic', transform=ax.transAxes)
        return


# ── Render ────────────────────────────────────────────────────────────────────
print(f"Rendering {TOTAL_FRAMES} frames at {FPS}fps ({DURATION}s)...")
anim = FuncAnimation(fig, animate, frames=TOTAL_FRAMES, interval=1000 / FPS, repeat=False)

output_path = os.path.join(BASE, 'fintech-tracker-2026-v2.mp4')
writer = FFMpegWriter(fps=FPS, metadata={'title': 'Fintech Valuation Tracker 2022-2025'},
                      bitrate=5000, codec='libx264',
                      extra_args=['-pix_fmt', 'yuv420p', '-preset', 'medium'])
anim.save(output_path, writer=writer, dpi=100)
print(f"Saved to: {output_path}")
plt.close()
