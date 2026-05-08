"""Fintech IPO Tracker — Interactive Dashboard."""
import streamlit as st
from data_loader import load_all, get_latest_snapshot
from calculations import extract_alerts, compute_summary_metrics, compute_trends, format_valuation, format_revenue, format_multiple
from news_fetcher import fetch_india_news, fetch_global_news
from chart_builder import build_valuation_chart, build_revenue_chart, build_multiples_chart
from config.sector_mapping import SECTOR_COLORS
import pandas as pd
import math


def _is_valid_num(v):
    """Check if value is a valid number (not None/NaN)."""
    if v is None:
        return False
    try:
        return not math.isnan(v)
    except (TypeError, ValueError):
        return False

st.set_page_config(
    page_title="Fintech IPO Tracker",
    page_icon=":material/monitoring:",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""<style>
    .block-container {padding-top: 1.5rem; padding-bottom: 1rem;}
    [data-testid="stMetric"] {background: #FFFFFF; border-radius: 8px; padding: 12px 16px; border: 1px solid #e0e0e0;}
    [data-testid="stMetric"] label {font-size: 0.85rem !important; color: #555 !important;}
    [data-testid="stMetric"] [data-testid="stMetricValue"] {font-size: 1.6rem !important; color: #1a1a1a !important;}
    .stTabs [data-baseweb="tab-list"] {gap: 8px;}
    .stTabs [data-baseweb="tab"] {padding: 8px 20px; font-weight: 600;}
    div[data-testid="stDataFrame"] {border: 1px solid #2a2d38; border-radius: 8px;}
    .alert-pill {display: inline-block; padding: 2px 10px; border-radius: 12px; font-size: 0.75rem; margin: 1px 2px; font-weight: 500;}
    .alert-ipo {background: #1a237e; color: #90caf9;}
    .alert-down {background: #3d2800; color: #ffb74d;}
    .alert-profit {background: #1b3a1b; color: #a5d6a7;}
    .alert-acquire {background: #3e2723; color: #bcaaa4;}
    .alert-layoff {background: #4a3000; color: #ffe082;}
    .source-link {font-size: 0.7rem; color: #666;}
    [data-testid="stRadio"] label span[data-baseweb="radio"] div {border-color: #2196F3 !important;}
    [data-testid="stRadio"] label[data-selected="true"] span[data-baseweb="radio"] div {background-color: #2196F3 !important;}
    [data-baseweb="tag"] {background-color: #1565C0 !important;}
    div[data-baseweb="select"] [data-baseweb="tag"] span {color: #fff !important;}
    .stMultiSelect [data-baseweb="select"] > div {border-color: #2196F3 !important;}
    [data-testid="stCheckbox"] label span[data-testid="stCheckbox"] {accent-color: #2196F3 !important;}
    :root {--primary-color: #2196F3;}
</style>""", unsafe_allow_html=True)

def _ensure_all_years(pivot_df, all_years):
    """Add missing year columns to pivot so every year appears."""
    for y in all_years:
        col = str(y)
        if col not in pivot_df.columns:
            pivot_df[col] = None
    return pivot_df


def _ensure_all_companies(pivot_df, source_df, index_cols):
    """Ensure all companies from source_df appear in pivot, even if all values are NaN."""
    existing = set(pivot_df["company"].unique()) if "company" in pivot_df.columns else set()
    all_companies = source_df.drop_duplicates("company")[index_cols].copy()
    missing = all_companies[~all_companies["company"].isin(existing)]
    if not missing.empty:
        pivot_df = pd.concat([pivot_df, missing], ignore_index=True)
    return pivot_df


# ── Load data ──
df = load_all()
all_years = sorted(df["year_int"].dropna().unique())
latest = get_latest_snapshot(df)
metrics = compute_summary_metrics(latest)

# ── Header ──
st.markdown("## :material/monitoring: Fintech IPO Tracker")
import os, datetime
_csv_path = os.path.join(os.path.dirname(__file__), "snapshots", "india-private-fintechs-complete.csv")
_last_mod = datetime.datetime.fromtimestamp(os.path.getmtime(_csv_path))
st.caption(
    "%d companies tracked across India & Global | Data as of %s"
    % (metrics["total_companies"], _last_mod.strftime("%B %d, %Y"))
)

# ── Filters (visible above all tabs) ──
filter_col1, filter_col2, filter_col3 = st.columns([1, 2, 1])
with filter_col1:
    region_filter = st.radio("Region", ["All", "India", "Global"], horizontal=True)
with filter_col2:
    sectors = sorted(df["sector"].unique())
    sector_filter = st.multiselect("Filter by Segment", sectors, default=sectors)
with filter_col3:
    status_options = sorted(df["status"].unique())
    status_filter = st.multiselect("Filter by Status", status_options, default=status_options)

# Apply filters
df_filtered = df.copy()
if region_filter != "All":
    df_filtered = df_filtered[df_filtered["region"] == region_filter]
if sector_filter:
    df_filtered = df_filtered[df_filtered["sector"].isin(sector_filter)]
if status_filter:
    df_filtered = df_filtered[df_filtered["status"].isin(status_filter)]
latest_filtered = get_latest_snapshot(df_filtered)

# ── Tabs ──
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    ":material/table_chart: Current Snapshot",
    ":material/show_chart: Valuations",
    ":material/bar_chart: Revenues",
    ":material/analytics: Multiples",
    ":material/category: Sector View",
    ":material/summarize: Summary",
    ":material/newspaper: Updates",
])

# ═══════════════════════════════════════════════════════════════
# TAB 1: CURRENT SNAPSHOT
# ═══════════════════════════════════════════════════════════════
with tab1:
    tab1_seg = st.selectbox("Segment", ["All"] + sectors, key="tab1_segment")
    tab1_data = latest_filtered.copy()
    if tab1_seg != "All":
        tab1_data = tab1_data[tab1_data["sector"] == tab1_seg]

    m = compute_summary_metrics(tab1_data)
    c1, c2, c3 = st.columns(3)
    c1.metric("Companies", m["total_companies"])
    c2.metric("Profitable", m["profitable_count"])
    c3.metric("IPO Pipeline", m["ipo_pipeline"])

    v1, v2 = st.columns(2)
    v1.metric("Avg Valuation", format_valuation(m["avg_valuation"]))
    v2.metric("Med Valuation", format_valuation(m["median_valuation"]))

    r1, r2 = st.columns(2)
    r1.metric("Avg Revenue", format_revenue(m["avg_revenue"]))
    r2.metric("Med Revenue", format_revenue(m["median_revenue"]))

    m1, m2 = st.columns(2)
    m1.metric("Avg Multiple", format_multiple(m["avg_multiple"]))
    m2.metric("Med Multiple", format_multiple(m["median_multiple"]))

    st.markdown("---")

    # ── Sector breakdown table ──
    st.markdown("##### By Segment")
    segment_rows = []
    for sector in sorted(tab1_data["sector"].unique()):
        sdf = tab1_data[tab1_data["sector"] == sector]
        sm = compute_summary_metrics(sdf)
        segment_rows.append({
            "Sector": sector,
            "Companies": sm["total_companies"],
            "Avg Valuation": format_valuation(sm["avg_valuation"]),
            "Med Valuation": format_valuation(sm["median_valuation"]),
            "Avg Revenue": format_revenue(sm["avg_revenue"]),
            "Med Revenue": format_revenue(sm["median_revenue"]),
            "Avg Multiple": format_multiple(sm["avg_multiple"]),
            "Med Multiple": format_multiple(sm["median_multiple"]),
            "Profitable": sm["profitable_count"],
            "IPO Pipeline": sm["ipo_pipeline"],
        })
    if segment_rows:
        st.dataframe(pd.DataFrame(segment_rows), width="stretch", hide_index=True)

    st.markdown("---")

    # Build display table
    rows = []
    for _, row in tab1_data.iterrows():
        alerts = extract_alerts(row)
        alert_html = ""
        for label, icon in alerts:
            css_class = "alert-ipo"
            if "Down" in label:
                css_class = "alert-down"
            elif "Profit" in label:
                css_class = "alert-profit"
            elif "Acquired" in label:
                css_class = "alert-acquire"
            elif "Layoff" in label:
                css_class = "alert-layoff"
            alert_html += '<span class="alert-pill %s">:%s: %s</span> ' % (css_class, icon, label)

        url_val = str(row.get("url_valuation", ""))
        url_rev = str(row.get("url_revenue", ""))
        # Format status with listing/acquisition year
        status_display = row["status"]
        acquirer = row.get("acquirer", "")
        status_yr = row.get("status_year")
        if status_display == "Acquired" and acquirer:
            if _is_valid_num(status_yr):
                status_display = "Acquired (by %s) - %d" % (acquirer, int(status_yr))
            else:
                status_display = "Acquired (by %s)" % acquirer
        elif status_display == "Public" and _is_valid_num(status_yr):
            status_display = "Public - %d" % int(status_yr)
        # Data dates: latest year with actual valuation & revenue
        comp = row["company"]
        comp_df = df[df["company"] == comp]
        val_years = comp_df.dropna(subset=["valuation_usd_bn"])
        rev_years = comp_df.dropna(subset=["revenue_usd_mn"])
        latest_val_yr = int(val_years["year_int"].max()) if not val_years.empty else None
        latest_rev_yr = int(rev_years["year_int"].max()) if not rev_years.empty else None
        if latest_val_yr and latest_rev_yr:
            if latest_val_yr == latest_rev_yr:
                data_dates = "Val & Rev: %d" % latest_val_yr
            else:
                data_dates = "Val: %d, Rev: %d" % (latest_val_yr, latest_rev_yr)
        elif latest_val_yr:
            data_dates = "Val: %d" % latest_val_yr
        elif latest_rev_yr:
            data_dates = "Rev: %d" % latest_rev_yr
        else:
            data_dates = "—"
        rows.append({
            "Company": row["company"],
            "Region": row["region"],
            "Sector": row["sector"],
            "Status": status_display,
            "Data Dates": data_dates,
            "Valuation": format_valuation(row["valuation_usd_bn"]),
            "Revenue": format_revenue(row["revenue_usd_mn"]),
            "Multiple": format_multiple(row["multiple"]),
            "Rev Basis": row["revenue_basis"],
            "Profitable": str(row["profitable"]),
            "Val Source": url_val if url_val else str(row.get("source_valuation", "")),
            "Rev Source": url_rev if url_rev else str(row.get("source_revenue", "")),
            "Key Notes": str(row.get("notes", "")),
        })

    display_df = pd.DataFrame(rows)
    display_df.index = range(1, len(display_df) + 1)
    st.dataframe(
        display_df,
        width="stretch",
        height=600,
        column_config={
            "Company": st.column_config.TextColumn(width="medium"),
            "Val Source": st.column_config.LinkColumn(display_text="Source", width="small"),
            "Rev Source": st.column_config.LinkColumn(display_text="Source", width="small"),
            "Key Notes": st.column_config.TextColumn(width="large"),
        },
    )

# ═══════════════════════════════════════════════════════════════
# TAB 2: VALUATIONS
# ═══════════════════════════════════════════════════════════════
with tab2:
    st.markdown("#### Valuations Across Years ($B)")
    tab2_seg = st.selectbox("Segment", ["All"] + sectors, key="tab2_segment")
    tab2_df = df_filtered.copy()
    if tab2_seg != "All":
        tab2_df = tab2_df[tab2_df["sector"] == tab2_seg]
    # Pivot: company as rows, years as columns
    val_pivot = tab2_df.pivot_table(
        index=["company", "sector", "region", "status"],
        columns="year_int",
        values="valuation_usd_bn",
        aggfunc="first",
        dropna=True,
    ).reset_index()
    val_pivot.columns = [str(c) if isinstance(c, int) else c for c in val_pivot.columns]
    val_pivot = _ensure_all_companies(val_pivot, tab2_df, ["company", "sector", "region", "status"])
    val_pivot = _ensure_all_years(val_pivot, all_years)
    year_cols = sorted([c for c in val_pivot.columns if c.isdigit()])
    for yc in year_cols:
        val_pivot[yc] = val_pivot[yc].apply(
            lambda v: "$%.1fB" % v if _is_valid_num(v) else "—"
        )
    val_pivot = val_pivot.rename(columns={"company": "Company", "sector": "Sector", "region": "Region", "status": "Status"})
    val_pivot = val_pivot[["Company", "Sector", "Region", "Status"] + sorted(year_cols)]
    val_pivot = val_pivot.sort_values("Company")
    st.dataframe(val_pivot, width="stretch", hide_index=True, height=700)

    with st.expander("Source details"):
        src_df = tab2_df[["company", "year", "valuation_usd_bn", "source_valuation", "url_valuation"]].dropna(subset=["valuation_usd_bn"]).copy()
        src_df = src_df.rename(columns={"url_valuation": "Source Link"})
        st.dataframe(src_df, width="stretch", hide_index=True, column_config={
            "Source Link": st.column_config.LinkColumn(display_text="Open"),
        })

# ═══════════════════════════════════════════════════════════════
# TAB 3: REVENUES
# ═══════════════════════════════════════════════════════════════
with tab3:
    st.markdown("#### Revenues Across Years ($M)")
    st.caption("Revenue basis (Net/Gross) noted where known")
    tab3_seg = st.selectbox("Segment", ["All"] + sectors, key="tab3_segment")
    tab3_df = df_filtered.copy()
    if tab3_seg != "All":
        tab3_df = tab3_df[tab3_df["sector"] == tab3_seg]
    rev_pivot = tab3_df.pivot_table(
        index=["company", "sector", "region", "status"],
        columns="year_int",
        values="revenue_usd_mn",
        aggfunc="first",
        dropna=True,
    ).reset_index()
    rev_pivot.columns = [str(c) if isinstance(c, int) else c for c in rev_pivot.columns]
    rev_pivot = _ensure_all_companies(rev_pivot, tab3_df, ["company", "sector", "region", "status"])
    rev_pivot = _ensure_all_years(rev_pivot, all_years)
    year_cols = sorted([c for c in rev_pivot.columns if c.isdigit()])
    for yc in year_cols:
        rev_pivot[yc] = rev_pivot[yc].apply(
            lambda v: "$%dM" % int(v) if _is_valid_num(v) else "—"
        )
    # Add revenue basis from latest year
    basis_map = tab3_df.groupby("company")["revenue_basis"].last()
    rev_pivot["Basis"] = rev_pivot["company"].map(basis_map)
    rev_pivot = rev_pivot.rename(columns={"company": "Company", "sector": "Sector", "region": "Region", "status": "Status"})
    rev_pivot = rev_pivot[["Company", "Sector", "Region", "Status"] + sorted(year_cols) + ["Basis"]]
    rev_pivot = rev_pivot.sort_values("Company")
    st.dataframe(rev_pivot, width="stretch", hide_index=True, height=700)

    with st.expander("Source details"):
        src_df = tab3_df[["company", "year", "revenue_usd_mn", "revenue_basis", "source_revenue", "url_revenue"]].dropna(subset=["revenue_usd_mn"]).copy()
        src_df = src_df.rename(columns={"url_revenue": "Source Link"})
        st.dataframe(src_df, width="stretch", hide_index=True, column_config={
            "Source Link": st.column_config.LinkColumn(display_text="Open"),
        })

# ═══════════════════════════════════════════════════════════════
# TAB 4: MULTIPLES
# ═══════════════════════════════════════════════════════════════
with tab4:
    st.markdown("#### Revenue Multiples Across Years (Valuation / Revenue)")
    tab4_seg = st.selectbox("Segment", ["All"] + sectors, key="tab4_segment")
    tab4_df = df_filtered.copy()
    if tab4_seg != "All":
        tab4_df = tab4_df[tab4_df["sector"] == tab4_seg]
    mult_pivot = tab4_df.pivot_table(
        index=["company", "sector", "region", "status"],
        columns="year_int",
        values="multiple",
        aggfunc="first",
        dropna=True,
    ).reset_index()
    mult_pivot.columns = [str(c) if isinstance(c, int) else c for c in mult_pivot.columns]
    mult_pivot = _ensure_all_companies(mult_pivot, tab4_df, ["company", "sector", "region", "status"])
    mult_pivot = _ensure_all_years(mult_pivot, all_years)
    year_cols = sorted([c for c in mult_pivot.columns if c.isdigit()])
    for yc in year_cols:
        mult_pivot[yc] = mult_pivot[yc].apply(
            lambda v: "%.1fx" % v if _is_valid_num(v) else "—"
        )
    mult_pivot = mult_pivot.rename(columns={"company": "Company", "sector": "Sector", "region": "Region", "status": "Status"})
    mult_pivot = mult_pivot[["Company", "Sector", "Region", "Status"] + sorted(year_cols)]
    mult_pivot = mult_pivot.sort_values("Company")
    st.dataframe(mult_pivot, width="stretch", hide_index=True, height=700)

# ═══════════════════════════════════════════════════════════════
# TAB 5: SECTOR VIEW
# ═══════════════════════════════════════════════════════════════
with tab5:
    st.markdown("#### Performance by Sector")

    # Per-sector data tables
    for sector in sorted(df["sector"].unique()):
        sector_df = df[df["sector"] == sector]
        st.markdown("##### %s" % sector)

        # Valuation pivot
        val_piv = sector_df.pivot_table(
            index=["company", "region"],
            columns="year_int",
            values="valuation_usd_bn",
            aggfunc="first",
            dropna=True,
        ).reset_index()
        val_piv.columns = [str(c) if isinstance(c, int) else c for c in val_piv.columns]
        val_piv = _ensure_all_companies(val_piv, sector_df, ["company", "region"])
        val_piv = _ensure_all_years(val_piv, all_years)
        yr_cols = sorted([c for c in val_piv.columns if c.isdigit()])
        for yc in yr_cols:
            val_piv[yc] = val_piv[yc].apply(
                lambda v: "$%.1fB" % v if _is_valid_num(v) else "—"
            )
        val_piv = val_piv.rename(columns={"company": "Company", "region": "Region"})
        val_piv = val_piv[["Company", "Region"] + yr_cols]
        val_piv = val_piv.sort_values("Company")
        st.caption("Valuation ($B)")
        st.dataframe(val_piv, width="stretch", hide_index=True)

        # Revenue pivot
        rev_piv = sector_df.pivot_table(
            index=["company", "region"],
            columns="year_int",
            values="revenue_usd_mn",
            aggfunc="first",
            dropna=True,
        ).reset_index()
        rev_piv.columns = [str(c) if isinstance(c, int) else c for c in rev_piv.columns]
        rev_piv = _ensure_all_companies(rev_piv, sector_df, ["company", "region"])
        rev_piv = _ensure_all_years(rev_piv, all_years)
        yr_cols_r = sorted([c for c in rev_piv.columns if c.isdigit()])
        for yc in yr_cols_r:
            rev_piv[yc] = rev_piv[yc].apply(
                lambda v: "$%dM" % int(v) if _is_valid_num(v) else "—"
            )
        rev_piv = rev_piv.rename(columns={"company": "Company", "region": "Region"})
        rev_piv = rev_piv[["Company", "Region"] + yr_cols_r]
        rev_piv = rev_piv.sort_values("Company")
        st.caption("Revenue ($M)")
        st.dataframe(rev_piv, width="stretch", hide_index=True)

        st.markdown("---")

    # Sector summary table
    st.markdown("##### Sector Summary (Latest Year)")
    sector_summary = []
    for sector in sorted(latest["sector"].unique()):
        sdf = latest[latest["sector"] == sector]
        sector_summary.append({
            "Sector": sector,
            "Companies": len(sdf),
            "Avg Valuation": format_valuation(sdf["valuation_usd_bn"].mean()),
            "Avg Multiple": format_multiple(sdf["multiple"].dropna().mean() if not sdf["multiple"].dropna().empty else None),
            "Profitable": int(sdf["profitable"].apply(lambda x: str(x).lower().startswith("yes")).sum()),
            "Companies List": ", ".join(sorted(sdf["company"].tolist())),
        })
    st.dataframe(pd.DataFrame(sector_summary), width="stretch", hide_index=True)

# ═══════════════════════════════════════════════════════════════
# TAB 6: SUMMARY (TREND ANALYSIS)
# ═══════════════════════════════════════════════════════════════


def _fmt_trend(val, fmt_fn):
    """Format a value with trend arrow. val is % change, fmt_fn formats the base value."""
    if val is None:
        return "—"
    arrow = "↑" if val >= 0 else "↓"
    return "%s %d%%" % (arrow, abs(int(val)))


def _build_trend_row(label, trend):
    """Build a dict row for the trend summary table."""
    if trend is None:
        return {
            "Segment": label, "Companies": 0,
            "Avg Val (Latest)": "—", "Val Trend": "—",
            "Avg Rev (Latest)": "—", "Rev Trend": "—",
            "Avg Multiple (Latest)": "—", "Mult Trend": "—",
            "Profitable": "—",
        }
    return {
        "Segment": label,
        "Companies": trend["companies"],
        "Avg Val (Latest)": format_valuation(trend["avg_val_latest"]),
        "Val Trend": _fmt_trend(trend["avg_val_change_pct"], format_valuation),
        "Avg Rev (Latest)": format_revenue(trend["avg_rev_latest"]),
        "Rev Trend": _fmt_trend(trend["avg_rev_change_pct"], format_revenue),
        "Avg Multiple (Latest)": format_multiple(trend["avg_mult_latest"]),
        "Mult Trend": _fmt_trend(trend["avg_mult_change_pct"], format_multiple),
        "Profitable": "%d → %d" % (trend["profitable_earliest"], trend["profitable_latest"]),
    }


with tab6:
    st.markdown("#### Trend Analysis")
    summary_years = [y for y in all_years if 2022 <= y <= 2025]
    summary_df = df_filtered[df_filtered["year_int"].isin(summary_years)]
    st.caption("Comparing %d vs %d (use filters above to slice by region, status, segment)" % (summary_years[0], summary_years[-1]))

    if summary_df.empty:
        st.warning("No data matches the selected filters.")
    else:
        # ── KPI Cards ──
        st.markdown("##### Overall Trends")
        overall_trend = compute_trends(summary_df, summary_years)
        if overall_trend:
            oc1, oc2, oc3, oc4 = st.columns(4)
            oc1.metric("Avg Valuation", format_valuation(overall_trend["avg_val_latest"]),
                        delta="%d%%" % int(overall_trend["avg_val_change_pct"]) if overall_trend["avg_val_change_pct"] is not None else None)
            oc2.metric("Avg Revenue", format_revenue(overall_trend["avg_rev_latest"]),
                        delta="%d%%" % int(overall_trend["avg_rev_change_pct"]) if overall_trend["avg_rev_change_pct"] is not None else None)
            oc3.metric("Avg Multiple", format_multiple(overall_trend["avg_mult_latest"]),
                        delta="%d%%" % int(overall_trend["avg_mult_change_pct"]) if overall_trend["avg_mult_change_pct"] is not None else None)
            oc4.metric("Profitable", "%d → %d" % (overall_trend["profitable_earliest"], overall_trend["profitable_latest"]))
        else:
            st.info("Not enough data for trend calculation.")

        st.markdown("---")

        # ── By Region (only if "All" selected) ──
        regions_in_data = sorted(summary_df["region"].unique())
        if len(regions_in_data) > 1:
            st.markdown("##### By Region")
            region_rows = []
            for region in regions_in_data:
                rdf = summary_df[summary_df["region"] == region]
                t = compute_trends(rdf, summary_years)
                region_rows.append(_build_trend_row(region, t))
            st.dataframe(pd.DataFrame(region_rows), width="stretch", hide_index=True)
            st.markdown("---")

        # ── By Segment ──
        segments_in_data = sorted(summary_df["sector"].unique())
        if segments_in_data:
            st.markdown("##### By Segment")
            seg_rows = []
            for sector in segments_in_data:
                sdf = summary_df[summary_df["sector"] == sector]
                t = compute_trends(sdf, summary_years)
                seg_rows.append(_build_trend_row(sector, t))
            st.dataframe(pd.DataFrame(seg_rows), width="stretch", hide_index=True)

# ═══════════════════════════════════════════════════════════════
# TAB 7: UPDATES (FINTECH NEWS)
# ═══════════════════════════════════════════════════════════════


def _render_news_section(date_grouped):
    """Render news articles grouped by date (top 5 per day)."""
    if not date_grouped:
        st.info("No articles found. Try refreshing.")
        return
    total = sum(len(v) for v in date_grouped.values())
    st.caption("Showing top 5 per day | %d articles across %d days (cached 1 hour)" % (total, len(date_grouped)))
    for date_str, items in date_grouped.items():
        st.markdown("##### %s" % date_str)
        for i, item in enumerate(items, 1):
            cat_badge = item["category"]
            st.markdown(
                "%d. **[%s](%s)**  `%s`" % (i, item["title"], item["url"], cat_badge)
            )
            st.caption("%s" % item["source"])
        st.markdown("---")


with tab7:
    st.markdown("#### Fintech News & Updates")
    st.caption("Top 5 updates per day — via Google News (free, no API key)")

    if st.button("Refresh News"):
        fetch_india_news.clear()
        fetch_global_news.clear()

    india_col, global_col = st.columns(2)

    with india_col:
        st.markdown("### India Updates")
        india_news = fetch_india_news()
        _render_news_section(india_news)

    with global_col:
        st.markdown("### Global Updates")
        global_news = fetch_global_news()
        _render_news_section(global_news)
