"""Plotly chart generation for all dashboard tabs."""
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from config.sector_mapping import SECTOR_COLORS


LAYOUT_DEFAULTS = dict(
    template="plotly_dark",
    paper_bgcolor="#0E1117",
    plot_bgcolor="#0E1117",
    font=dict(family="Inter, sans-serif", size=13, color="#FAFAFA"),
    hovermode="x unified",
    legend=dict(
        orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
        font=dict(size=11),
    ),
    margin=dict(l=60, r=30, t=50, b=50),
)


def _get_color(sector):
    return SECTOR_COLORS.get(sector, "#9E9E9E")


def build_valuation_chart(df, height=500):
    """Multi-line valuation trends across years."""
    fig = go.Figure()
    for company in sorted(df["company"].unique()):
        cdf = df[df["company"] == company].sort_values("year_int")
        vals = cdf["valuation_usd_bn"]
        if vals.dropna().empty:
            continue
        sector = cdf["sector"].iloc[0]
        fig.add_trace(go.Scatter(
            x=cdf["year_int"],
            y=vals,
            name=company,
            mode="lines+markers",
            line=dict(width=2.5, color=_get_color(sector)),
            marker=dict(size=7),
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Year: %{x}<br>"
                "Valuation: $%{y:.1f}B<br>"
                "Sector: %{customdata[1]}"
                "<extra></extra>"
            ),
            customdata=cdf[["company", "sector"]].values,
        ))
    fig.update_layout(
        title="Valuation Trends",
        xaxis_title="Year",
        yaxis_title="Valuation (USD Billion)",
        height=height,
        xaxis=dict(dtick=1),
        **LAYOUT_DEFAULTS,
    )
    return fig


def build_revenue_chart(df, height=500):
    """Multi-line revenue trends across years."""
    fig = go.Figure()
    for company in sorted(df["company"].unique()):
        cdf = df[df["company"] == company].sort_values("year_int")
        revs = cdf["revenue_usd_mn"]
        if revs.dropna().empty:
            continue
        sector = cdf["sector"].iloc[0]
        fig.add_trace(go.Scatter(
            x=cdf["year_int"],
            y=revs,
            name=company,
            mode="lines+markers",
            line=dict(width=2.5, color=_get_color(sector)),
            marker=dict(size=7),
            connectgaps=False,
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Year: %{x}<br>"
                "Revenue: $%{y:.0f}M<br>"
                "Basis: %{customdata[1]}"
                "<extra></extra>"
            ),
            customdata=cdf[["company", "revenue_basis"]].values,
        ))
    fig.update_layout(
        title="Revenue Trends",
        xaxis_title="Year",
        yaxis_title="Revenue (USD Million)",
        height=height,
        xaxis=dict(dtick=1),
        **LAYOUT_DEFAULTS,
    )
    return fig


def build_multiples_chart(df, height=500):
    """Multi-line revenue multiple compression chart."""
    fig = go.Figure()

    # Reference line at 15x
    fig.add_hline(
        y=15, line_dash="dash", line_color="#666",
        annotation_text="15x (fair market)",
        annotation_position="top right",
        annotation_font_color="#999",
    )

    for company in sorted(df["company"].unique()):
        cdf = df[df["company"] == company].sort_values("year_int")
        mults = cdf["multiple"]
        if mults.dropna().empty:
            continue
        # Skip extreme outliers (>100x) from main view
        if mults.dropna().max() > 100:
            continue
        sector = cdf["sector"].iloc[0]
        fig.add_trace(go.Scatter(
            x=cdf["year_int"],
            y=mults,
            name=company,
            mode="lines+markers",
            line=dict(width=2.5, color=_get_color(sector)),
            marker=dict(size=7),
            connectgaps=False,
            hovertemplate=(
                "<b>%{customdata[0]}</b><br>"
                "Year: %{x}<br>"
                "Multiple: %{y:.1f}x<br>"
                "Sector: %{customdata[1]}"
                "<extra></extra>"
            ),
            customdata=cdf[["company", "sector"]].values,
        ))
    fig.update_layout(
        title="Revenue Multiple Compression",
        xaxis_title="Year",
        yaxis_title="Revenue Multiple (Valuation / Revenue)",
        height=height,
        xaxis=dict(dtick=1),
        **LAYOUT_DEFAULTS,
    )
    return fig


def build_sector_chart(df, metric="valuation_usd_bn", height=700):
    """Faceted subplots by sector."""
    sectors = sorted(df["sector"].unique())
    n_sectors = len(sectors)
    rows = (n_sectors + 1) // 2
    cols = 2

    fig = make_subplots(
        rows=rows, cols=cols,
        subplot_titles=sectors,
        vertical_spacing=0.08,
        horizontal_spacing=0.08,
    )

    y_label = "Valuation ($B)" if metric == "valuation_usd_bn" else "Revenue ($M)"

    for idx, sector in enumerate(sectors):
        row = idx // 2 + 1
        col = idx % 2 + 1
        sector_df = df[df["sector"] == sector]
        color = _get_color(sector)

        for company in sorted(sector_df["company"].unique()):
            cdf = sector_df[sector_df["company"] == company].sort_values("year_int")
            vals = cdf[metric]
            if vals.dropna().empty:
                continue
            fig.add_trace(
                go.Scatter(
                    x=cdf["year_int"],
                    y=vals,
                    name=company,
                    mode="lines+markers",
                    line=dict(width=2, color=color),
                    marker=dict(size=5),
                    showlegend=(idx == 0),
                    hovertemplate="<b>%s</b><br>%s: %%{y:.1f}<extra></extra>" % (
                        company, y_label
                    ),
                ),
                row=row, col=col,
            )

    fig.update_layout(
        height=height,
        title_text="Performance by Sector",
        showlegend=False,
        **LAYOUT_DEFAULTS,
    )
    fig.update_xaxes(dtick=1)
    return fig
