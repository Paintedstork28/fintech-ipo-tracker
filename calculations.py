"""Alert extraction, metrics computation, and data enrichment."""
import re


def extract_alerts(row):
    """Parse notes column for key alerts. Returns list of (label, icon) tuples."""
    notes = str(row.get("notes", "")).lower()
    profitable = str(row.get("profitable", "")).lower()
    alerts = []

    # IPO signals
    if "ipo completed" in notes or "ipo nov" in notes or "ipo sep" in notes or "now listed" in notes:
        alerts.append(("IPO Complete", "check_circle"))
    elif "ipo" in notes or "drhp" in notes or "filing" in notes:
        alerts.append(("IPO Planned", "rocket_launch"))

    # Down round
    if "down round" in notes or "marked down" in notes or "crash" in notes:
        alerts.append(("Down Round", "trending_down"))

    # Fundraise
    if re.search(r"series [a-g]", notes) or "raised" in notes or "tender" in notes:
        if "ipo" not in notes:
            alerts.append(("Fundraise", "payments"))

    # Acquisition
    if "acquired" in notes or "acquisition" in notes or "being acquired" in notes:
        alerts.append(("Acquired", "handshake"))

    # Profitability
    if profitable.startswith("yes") or "turned profitable" in notes:
        alerts.append(("Profitable", "trending_up"))
    elif profitable == "approaching" or "approaching" in notes or "ebitda positive" in notes:
        alerts.append(("Near Profitable", "schedule"))

    # Layoffs
    if "laid off" in notes or "layoff" in notes or "headcount down" in notes:
        alerts.append(("Layoffs", "warning"))

    return alerts


def compute_summary_metrics(latest_df):
    """Compute dashboard KPI metrics from latest snapshot."""
    total = len(latest_df)
    avg_val = latest_df["valuation_usd_bn"].mean()

    multiples = latest_df["multiple"].dropna()
    avg_multiple = multiples.mean() if len(multiples) > 0 else 0

    profitable_count = latest_df["profitable"].apply(
        lambda x: str(x).lower().startswith("yes")
        or "operationally" in str(x).lower()
    ).sum()

    ipo_count = latest_df["notes"].apply(
        lambda x: "ipo" in str(x).lower()
    ).sum()

    med_val = latest_df["valuation_usd_bn"].median()
    med_multiple = multiples.median() if len(multiples) > 0 else 0
    revenues = latest_df["revenue_usd_mn"].dropna()
    avg_revenue = revenues.mean() if len(revenues) > 0 else 0
    med_revenue = revenues.median() if len(revenues) > 0 else 0

    return {
        "total_companies": total,
        "avg_valuation": avg_val,
        "median_valuation": med_val,
        "avg_multiple": avg_multiple,
        "median_multiple": med_multiple,
        "avg_revenue": avg_revenue,
        "median_revenue": med_revenue,
        "profitable_count": int(profitable_count),
        "ipo_pipeline": int(ipo_count),
    }


def _is_valid(val):
    """Check if value is not None/NaN."""
    if val is None:
        return False
    try:
        import math
        return not math.isnan(val)
    except (TypeError, ValueError):
        return False


def format_valuation(val):
    """Format valuation as $X.XB or N/A."""
    if not _is_valid(val):
        return "N/A"
    return "$%.1fB" % val


def format_revenue(val, region="India"):
    """Format revenue as $XXM or N/A."""
    if not _is_valid(val):
        return "N/A"
    return "$%dM" % int(val)


def format_multiple(val):
    """Format multiple as X.Xx or N/A."""
    if not _is_valid(val):
        return "N/A"
    return "%.1fx" % val


def compute_trends(subset_df, all_years):
    """Compute trend metrics between earliest and latest year for a data subset.

    Returns dict with label, counts, averages, and % changes.
    """
    if subset_df.empty or len(all_years) < 2:
        return None

    earliest_year = all_years[0]
    latest_year = all_years[-1]

    early = subset_df[subset_df["year_int"] == earliest_year]
    late = subset_df[subset_df["year_int"] == latest_year]

    if late.empty:
        return None

    companies = late["company"].nunique()

    # Avg valuation
    avg_val_early = early["valuation_usd_bn"].dropna().mean() if not early["valuation_usd_bn"].dropna().empty else None
    avg_val_late = late["valuation_usd_bn"].dropna().mean() if not late["valuation_usd_bn"].dropna().empty else None
    val_change = _pct_change(avg_val_early, avg_val_late)

    # Avg revenue
    avg_rev_early = early["revenue_usd_mn"].dropna().mean() if not early["revenue_usd_mn"].dropna().empty else None
    avg_rev_late = late["revenue_usd_mn"].dropna().mean() if not late["revenue_usd_mn"].dropna().empty else None
    rev_change = _pct_change(avg_rev_early, avg_rev_late)

    # Avg multiple
    avg_mult_early = early["multiple"].dropna().mean() if not early["multiple"].dropna().empty else None
    avg_mult_late = late["multiple"].dropna().mean() if not late["multiple"].dropna().empty else None
    mult_change = _pct_change(avg_mult_early, avg_mult_late)

    # Profitable count
    def _count_profitable(frame):
        return int(frame["profitable"].apply(
            lambda x: str(x).lower().startswith("yes") or "operationally" in str(x).lower()
        ).sum())

    prof_early = _count_profitable(early) if not early.empty else 0
    prof_late = _count_profitable(late) if not late.empty else 0

    return {
        "companies": companies,
        "avg_val_latest": avg_val_late,
        "avg_val_change_pct": val_change,
        "avg_rev_latest": avg_rev_late,
        "avg_rev_change_pct": rev_change,
        "avg_mult_latest": avg_mult_late,
        "avg_mult_change_pct": mult_change,
        "profitable_latest": prof_late,
        "profitable_earliest": prof_early,
    }


def _pct_change(old, new):
    """Compute percentage change. Returns None if either value missing."""
    if old is None or new is None:
        return None
    import math
    if math.isnan(old) or math.isnan(new):
        return None
    if old == 0:
        return None
    return ((new - old) / abs(old)) * 100
