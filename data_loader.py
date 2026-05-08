"""Load CSV data, normalize, and enrich with sector/region columns."""
import os
import pandas as pd
from config.sector_mapping import SECTOR_MAPPING, REVENUE_TYPE_OVERRIDES, STATUS_MAPPING
from config.source_urls import SOURCE_URLS

DATA_DIR = os.path.join(os.path.dirname(__file__), "snapshots")
INDIA_CSV = os.path.join(DATA_DIR, "india-private-fintechs-complete.csv")
GLOBAL_CSV = os.path.join(DATA_DIR, "global-private-fintechs-complete.csv")


def _normalize_year(year_str):
    """Extract integer year from 'FY22 (2022)' or plain '2022'."""
    s = str(year_str).strip()
    if "(" in s:
        return int(s.split("(")[1].rstrip(")"))
    try:
        return int(s)
    except ValueError:
        return None


def _safe_float(val):
    """Convert to float, returning None for Unavailable/missing."""
    if pd.isna(val):
        return None
    s = str(val).strip().replace("~", "").replace("*", "").replace(",", "")
    if s.lower() in ("unavailable", "", "—", "-"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def _parse_multiple(val):
    """Parse '23.9x' to float 23.9."""
    if pd.isna(val):
        return None
    s = str(val).strip().lower().replace("x", "").replace("~", "")
    if s in ("unavailable", "", "—", "-"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def _get_revenue_type(company, year):
    """Determine revenue basis: Net, Gross, Operating, or Not Specified."""
    key = (company, year)
    if key in REVENUE_TYPE_OVERRIDES:
        return REVENUE_TYPE_OVERRIDES[key]
    return "Not Specified"


def load_india():
    """Load and normalize India fintechs CSV."""
    df = pd.read_csv(INDIA_CSV)
    df["year_int"] = df["year"].apply(_normalize_year)
    df["region"] = "India"
    df["valuation_usd_bn"] = df["valuation_usd_bn"].apply(_safe_float)
    df["revenue_usd_mn"] = df["revenue_usd_mn"].apply(_safe_float)
    df["revenue_inr_cr"] = df["revenue_inr_cr"].apply(_safe_float)
    df["multiple"] = df["revenue_multiple"].apply(_parse_multiple)
    df["sector"] = df["company"].map(SECTOR_MAPPING).fillna("Other")
    df["revenue_basis"] = df.apply(
        lambda r: _get_revenue_type(r["company"], r["year_int"]), axis=1
    )
    df["status"] = df["company"].map(lambda c: STATUS_MAPPING.get(c, {}).get("status", "Private"))
    df["status_year"] = df["company"].map(lambda c: STATUS_MAPPING.get(c, {}).get("year"))
    df["acquirer"] = df["company"].map(lambda c: STATUS_MAPPING.get(c, {}).get("acquirer", ""))
    return df


def load_global():
    """Load and normalize Global fintechs CSV."""
    df = pd.read_csv(GLOBAL_CSV)
    df["year_int"] = df["year"].apply(_normalize_year)
    df["region"] = "Global"
    df["revenue_inr_cr"] = None
    df["valuation_usd_bn"] = df["valuation_usd_bn"].apply(_safe_float)
    df["revenue_usd_mn"] = df["revenue_usd_mn"].apply(_safe_float)
    df["multiple"] = df["revenue_multiple"].apply(_parse_multiple)
    df["sector"] = df["company"].map(SECTOR_MAPPING).fillna("Other")
    df["revenue_basis"] = df.apply(
        lambda r: _get_revenue_type(r["company"], r["year_int"]), axis=1
    )
    df["status"] = df["company"].map(lambda c: STATUS_MAPPING.get(c, {}).get("status", "Private"))
    df["status_year"] = df["company"].map(lambda c: STATUS_MAPPING.get(c, {}).get("year"))
    df["acquirer"] = df["company"].map(lambda c: STATUS_MAPPING.get(c, {}).get("acquirer", ""))
    return df


def load_all():
    """Load both CSVs and return a combined DataFrame."""
    india = load_india()
    glob = load_global()

    # Align columns before concat
    common_cols = [
        "company", "year", "year_int", "region", "sector",
        "valuation_usd_bn", "revenue_usd_mn", "revenue_inr_cr",
        "multiple", "revenue_basis", "profitable",
        "source_valuation", "source_revenue", "notes",
        "status", "status_year", "acquirer",
    ]
    for col in common_cols:
        if col not in india.columns:
            india[col] = None
        if col not in glob.columns:
            glob[col] = None

    df = pd.concat([india[common_cols], glob[common_cols]], ignore_index=True)
    # Ensure year is always string to avoid pyarrow mixed-type errors
    df["year"] = df["year"].astype(str)
    # Add source URLs from mapping
    df["url_valuation"] = df.apply(
        lambda r: SOURCE_URLS.get((r["company"], r["year_int"]), {}).get("valuation", ""),
        axis=1,
    )
    df["url_revenue"] = df.apply(
        lambda r: SOURCE_URLS.get((r["company"], r["year_int"]), {}).get("revenue", ""),
        axis=1,
    )
    df = df.sort_values(["company", "year_int"]).reset_index(drop=True)
    return df


def get_latest_snapshot(df):
    """Get the most recent year's data for each company."""
    idx = df.groupby("company")["year_int"].idxmax()
    latest = df.loc[idx].sort_values("valuation_usd_bn", ascending=False)
    latest = latest.reset_index(drop=True)
    latest.index = latest.index + 1  # 1-based rank
    return latest
