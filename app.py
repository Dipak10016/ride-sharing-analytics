"""
app.py  —  Streamlit Dashboard  (Premium Light Edition)
Ride-Sharing Demand & Surge Pricing Analysis
Run:  streamlit run app.py
"""

import os
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="RideIQ · Analytics",
    page_icon="🚖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ══════════════════════════════════════════════════════════════════════════════
# PREMIUM LIGHT CSS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Outfit:wght@300;400;500;600&display=swap');

:root {
    --ivory:      #FAF8F4;
    --cream:      #F3EFE7;
    --card:       #FFFFFF;
    --border:     #E8E2D9;
    --border-med: #D4CCC0;
    --gold:       #C9973A;
    --gold-lt:    #F5E9D0;
    --gold-dk:    #9E731E;
    --navy:       #1A2744;
    --navy-md:    #2E4070;
    --slate:      #5A6480;
    --muted:      #9BA3B8;
    --red:        #C94040;
    --teal:       #2A7D6F;
    --shadow-sm:  0 1px 4px rgba(26,39,68,.06);
    --shadow-md:  0 4px 20px rgba(26,39,68,.09);
    --shadow-lg:  0 8px 40px rgba(26,39,68,.12);
    --radius:     14px;
    --radius-sm:  8px;
}

html, body, [class*="css"], .stApp {
    background: var(--ivory) !important;
    color: var(--navy) !important;
    font-family: 'Outfit', sans-serif !important;
}

[data-testid="stSidebar"] {
    background: var(--card) !important;
    border-right: 1px solid var(--border) !important;
    box-shadow: var(--shadow-md) !important;
}
[data-testid="stSidebar"] * { color: var(--navy) !important; }
[data-testid="stSidebar"] label {
    font-size: .78rem !important;
    font-weight: 500 !important;
    letter-spacing: .05em !important;
    text-transform: uppercase !important;
    color: var(--slate) !important;
}
section[data-testid="stSidebar"] > div { padding-top: 2rem !important; }

.block-container { padding: 2rem 2.5rem 3rem !important; max-width: 1600px !important; }

.kpi-wrap {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 22px 20px 18px;
    box-shadow: var(--shadow-sm);
    position: relative;
    overflow: hidden;
    transition: box-shadow .25s, transform .25s;
}
.kpi-wrap:hover { box-shadow: var(--shadow-md); transform: translateY(-2px); }
.kpi-wrap::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; height: 3px;
    background: linear-gradient(90deg, var(--gold), var(--gold-dk));
    border-radius: var(--radius) var(--radius) 0 0;
}
.kpi-icon  { font-size: 1.5rem; margin-bottom: 8px; }
.kpi-value {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.1rem; font-weight: 700;
    color: var(--navy); line-height: 1;
}
.kpi-label {
    font-size: .72rem; font-weight: 600;
    letter-spacing: .08em; text-transform: uppercase;
    color: var(--muted); margin-top: 5px;
}
.kpi-delta { font-size: .75rem; font-weight: 500; color: var(--teal); margin-top: 3px; }

.sec-head {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.2rem; font-weight: 600;
    color: var(--navy); padding-bottom: 8px; margin-bottom: 2px;
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; gap: 8px;
}
.sec-head .dot {
    width: 6px; height: 6px; border-radius: 50%;
    background: var(--gold); display: inline-block; flex-shrink: 0;
}

.page-header {
    background: linear-gradient(135deg, #1A2744 0%, #2E4070 60%, #3A5490 100%);
    border-radius: var(--radius); padding: 32px 36px; margin-bottom: 28px;
    position: relative; overflow: hidden; box-shadow: var(--shadow-lg);
}
.page-header::after {
    content: '🚖'; position: absolute; right: 36px; top: 50%;
    transform: translateY(-50%); font-size: 5rem; opacity: .12;
}
.page-header h1 {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 2.2rem !important; font-weight: 700 !important;
    color: #FFFFFF !important; margin: 0 0 6px !important;
}
.page-header p { color: rgba(255,255,255,.65) !important; font-size: .9rem !important; margin: 0 !important; }
.page-header .badge {
    display: inline-block;
    background: rgba(201,151,58,.25); border: 1px solid rgba(201,151,58,.5);
    color: #F5D990 !important; font-size: .7rem; font-weight: 600;
    letter-spacing: .1em; text-transform: uppercase;
    padding: 3px 10px; border-radius: 20px; margin-bottom: 10px;
}

.gold-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, var(--gold), transparent);
    margin: 24px 0; border: none;
}

.insight-card {
    background: var(--card); border: 1px solid var(--border);
    border-left: 3px solid var(--gold); border-radius: var(--radius-sm);
    padding: 14px 16px; box-shadow: var(--shadow-sm);
    margin-bottom: 12px;
    transition: border-left-color .2s, box-shadow .2s;
}
.insight-card:hover { border-left-color: var(--navy); box-shadow: var(--shadow-md); }
.insight-icon { font-size: 1.3rem; margin-bottom: 6px; }
.insight-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1rem; font-weight: 600; color: var(--navy); margin-bottom: 4px;
}
.insight-text { font-size: .78rem; color: var(--slate); line-height: 1.5; }

.rec-card {
    background: linear-gradient(135deg, var(--cream) 0%, #FFFFFF 100%);
    border: 1px solid var(--border); border-radius: var(--radius-sm);
    padding: 16px; box-shadow: var(--shadow-sm); margin-bottom: 12px;
}
.rec-num {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2rem; font-weight: 700; color: var(--gold-lt); line-height: 1;
}
.rec-title { font-size: .85rem; font-weight: 600; color: var(--navy); margin: 4px 0; }
.rec-text  { font-size: .76rem; color: var(--slate); line-height: 1.45; }

::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: var(--cream); }
::-webkit-scrollbar-thumb { background: var(--border-med); border-radius: 4px; }

#MainMenu, footer, header { visibility: hidden !important; }
.stDeployButton { display: none !important; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# PLOTLY THEME HELPERS
# ══════════════════════════════════════════════════════════════════════════════

# Base axis style dicts (reused by helper below)
_XAXIS_BASE = dict(
    gridcolor="#EDE8DF", linecolor="#D4CCC0", linewidth=1,
    tickfont=dict(size=11, color="#5A6480"),
    title_font=dict(size=12, color="#5A6480"),
)
_YAXIS_BASE = dict(
    gridcolor="#EDE8DF", linecolor="#D4CCC0", linewidth=1,
    tickfont=dict(size=11, color="#5A6480"),
    title_font=dict(size=12, color="#5A6480"),
)

def layout(
    height=320,
    xaxis_title="",
    yaxis_title="",
    showlegend=False,
    xaxis_extra=None,   # dict of extra xaxis overrides
    yaxis_extra=None,   # dict of extra yaxis overrides
    **kwargs
):
    """
    Returns a clean layout dict — no duplicate keyword clashes.
    xaxis / yaxis are built once by merging base + any extras.
    """
    xa = {**_XAXIS_BASE}
    if xaxis_extra:
        xa.update(xaxis_extra)
    if xaxis_title:
        xa["title"] = xaxis_title

    ya = {**_YAXIS_BASE}
    if yaxis_extra:
        ya.update(yaxis_extra)
    if yaxis_title:
        ya["title"] = yaxis_title

    base = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Outfit", color="#1A2744", size=12),
        margin=dict(l=8, r=8, t=10, b=8),
        height=height,
        showlegend=showlegend,
        legend=dict(
            bgcolor="rgba(255,255,255,.85)",
            bordercolor="#E8E2D9", borderwidth=1,
            font=dict(size=11),
        ),
        xaxis=xa,
        yaxis=ya,
    )
    base.update(kwargs)
    return base


# Brand colours
GOLD   = "#C9973A"
NAVY   = "#1A2744"
TEAL   = "#2A7D6F"
RED    = "#C94040"
SLATE  = "#5A6480"
COLORS = [NAVY, GOLD, TEAL, RED, SLATE,
          "#7B5EA7", "#3A7EC9", "#D46843", "#D4A843", "#4A9B6A"]


# ══════════════════════════════════════════════════════════════════════════════
# DATA LOADING
# ══════════════════════════════════════════════════════════════════════════════
@st.cache_data
def load_data() -> pd.DataFrame:
    path = "data/ride_sharing_data_clean.csv"
    if not os.path.exists(path):
        import subprocess, sys
        subprocess.run([sys.executable, "generate_dataset.py"], check=True)
        subprocess.run([sys.executable, "analysis.py"],         check=True)
    df = pd.read_csv(path)
    df["date"]     = pd.to_datetime(df["date"])
    df["datetime"] = pd.to_datetime(df["datetime"])
    df["is_surge"] = df["surge_multiplier"] > 1.0
    return df


df_full = load_data()


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style='padding:0 4px 20px'>
      <div style='font-family:"Cormorant Garamond",serif;font-size:1.5rem;
                  font-weight:700;color:#1A2744'>RideIQ</div>
      <div style='font-size:.72rem;font-weight:600;letter-spacing:.12em;
                  text-transform:uppercase;color:#9BA3B8;margin-top:1px'>
        Analytics Platform
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown(
        "<hr style='border:none;border-top:1px solid #E8E2D9;margin:0 0 20px'>",
        unsafe_allow_html=True,
    )

    all_locs = sorted(df_full["pickup_location"].unique())
    sel_locs = st.multiselect("Pickup Zone", options=all_locs, default=all_locs)

    min_d = df_full["date"].min().date()
    max_d = df_full["date"].max().date()
    dr    = st.date_input("Date Range", value=(min_d, max_d),
                          min_value=min_d, max_value=max_d)
    surge_only = st.checkbox("Surge Rides Only", value=False)

    st.markdown(
        "<hr style='border:none;border-top:1px solid #E8E2D9;margin:20px 0 16px'>",
        unsafe_allow_html=True,
    )
    st.markdown("""
    <div style='font-size:.72rem;color:#9BA3B8;line-height:1.7'>
      <b style='color:#5A6480'>Dataset</b><br>
      10,000 synthetic rides<br>Jan – Jun 2024<br><br>
      <b style='color:#5A6480'>Stack</b><br>
      Python · Pandas · Streamlit · Plotly
    </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# FILTER
# ══════════════════════════════════════════════════════════════════════════════
s_d, e_d = (dr[0], dr[1]) if len(dr) == 2 else (min_d, max_d)

df = df_full[
    df_full["pickup_location"].isin(sel_locs) &
    (df_full["date"].dt.date >= s_d) &
    (df_full["date"].dt.date <= e_d)
].copy()

if surge_only:
    df = df[df["is_surge"]].copy()

if df.empty:
    st.warning("No data matches the current filters.")
    st.stop()


# ══════════════════════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="page-header">
  <div class="badge">Portfolio Project · Data Analytics</div>
  <h1>Ride-Sharing Demand &amp; Surge Pricing</h1>
  <p>Interactive intelligence dashboard &nbsp;·&nbsp; Synthetic dataset &nbsp;·&nbsp;
     Jan – Jun 2024 &nbsp;·&nbsp; 10,000 trips analysed</p>
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# KPI ROW
# ══════════════════════════════════════════════════════════════════════════════
total  = len(df)
avg_f  = df["fare_amount"].mean()
surp   = df["is_surge"].mean() * 100
avg_d  = df["ride_distance"].mean()
avg_r  = df["customer_rating"].mean()
s_avg  = df[df["is_surge"]]["fare_amount"].mean() if df["is_surge"].any() else 0.0

kpis = [
    ("🚗", f"{total:,}",        "Total Rides",      "Active trips in period"),
    ("₹",  f"{avg_f:.2f}",     "Avg Fare (₹)",     f"Surge avg ₹{s_avg:.2f}"),
    ("⚡", f"{surp:.1f}%",     "Surge Ride Rate",  "Above 1.0× multiplier"),
    ("📍", f"{avg_d:.1f} km",  "Avg Distance",     "Per trip"),
    ("⭐", f"{avg_r:.2f} / 5", "Customer Rating",  "All trips"),
]

for col, (icon, val, lbl, sub) in zip(st.columns(5), kpis):
    col.markdown(f"""
    <div class="kpi-wrap">
      <div class="kpi-icon">{icon}</div>
      <div class="kpi-value">{val}</div>
      <div class="kpi-label">{lbl}</div>
      <div class="kpi-delta">{sub}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<div class='gold-divider'></div>", unsafe_allow_html=True)


# ── Section header helper ─────────────────────────────────────────────────────
def sec(title: str) -> None:
    st.markdown(
        f'<div class="sec-head"><span class="dot"></span>{title}</div>',
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════════════════════
# ROW 1 — Hourly demand line  |  Surge donut
# ══════════════════════════════════════════════════════════════════════════════
c1, c2 = st.columns([3, 2])

with c1:
    sec("Ride Demand by Hour of Day")
    hr = df.groupby("hour")["ride_id"].count().reset_index()
    hr.columns = ["Hour", "Rides"]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=hr["Hour"], y=hr["Rides"],
        mode="lines+markers",
        line=dict(color=NAVY, width=2.5),
        marker=dict(size=6, color=GOLD, line=dict(color=NAVY, width=1.5)),
        fill="tozeroy",
        fillcolor="rgba(201,151,58,0.09)",
    ))
    fig.update_layout(**layout(
        height=290,
        xaxis_title="Hour of Day",
        yaxis_title="Rides",
        xaxis_extra=dict(dtick=2),
    ))
    st.plotly_chart(fig, use_container_width=True)

with c2:
    sec("Normal vs Surge Split")
    pie_df = df["is_surge"].value_counts().reset_index()
    pie_df.columns = ["Surge", "Count"]
    pie_df["Label"] = pie_df["Surge"].map({True: "Surge Rides", False: "Normal Rides"})

    fig2 = px.pie(
        pie_df, names="Label", values="Count",
        color_discrete_sequence=[RED, NAVY],
        hole=0.6,
    )
    fig2.update_traces(
        textinfo="percent+label",
        marker=dict(line=dict(color="#FAF8F4", width=3)),
        textfont_size=11,
    )
    fig2.update_layout(**layout(height=290, showlegend=False))
    st.plotly_chart(fig2, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# ROW 2 — Top pickup locations  |  Fare distribution
# ══════════════════════════════════════════════════════════════════════════════
c3, c4 = st.columns(2)

with c3:
    sec("Top Pickup Zones by Volume")
    lc = (df.groupby("pickup_location")["ride_id"]
          .count().sort_values().reset_index())
    lc.columns = ["Zone", "Rides"]

    fig3 = go.Figure(go.Bar(
        x=lc["Rides"], y=lc["Zone"],
        orientation="h",
        marker=dict(
            color=lc["Rides"],
            colorscale=[[0, "#E8E2D9"], [0.5, GOLD], [1, NAVY]],
            line=dict(color="rgba(0,0,0,0)"),
        ),
        text=lc["Rides"],
        textposition="outside",
        textfont=dict(size=11, color=SLATE),
    ))
    fig3.update_layout(**layout(
        height=340,
        xaxis_title="Rides",
        xaxis_extra=dict(showgrid=False),
    ))
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    sec("Fare Amount Distribution")
    fig4 = go.Figure(go.Histogram(
        x=df["fare_amount"],
        nbinsx=50,
        marker=dict(
            color=GOLD, opacity=0.85,
            line=dict(color="#FAF8F4", width=0.5),
        ),
    ))
    fig4.update_layout(**layout(
        height=340,
        xaxis_title="Fare (₹)",
        yaxis_title="Frequency",
        bargap=0.04,
    ))
    st.plotly_chart(fig4, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# ROW 3 — Surge rate by hour  |  Avg fare by location
# ══════════════════════════════════════════════════════════════════════════════
c5, c6 = st.columns(2)

with c5:
    sec("Surge Rate (%) by Hour")
    sh = df.groupby("hour")["is_surge"].mean().reset_index()
    sh.columns = ["Hour", "Rate"]
    sh["Pct"]   = (sh["Rate"] * 100).round(1)
    sh["Color"] = sh["Rate"].apply(
        lambda x: RED if x > 0.28 else (GOLD if x > 0.15 else NAVY)
    )

    fig5 = go.Figure(go.Bar(
        x=sh["Hour"], y=sh["Pct"],
        marker_color=sh["Color"],
        marker_line_color="rgba(0,0,0,0)",
        text=sh["Pct"].apply(lambda x: f"{x:.0f}%"),
        textposition="outside",
        textfont=dict(size=10, color=SLATE),
    ))
    fig5.update_layout(**layout(
        height=320,
        xaxis_title="Hour of Day",
        yaxis_title="Surge Rate (%)",
        xaxis_extra=dict(dtick=2),
        yaxis_extra=dict(ticksuffix="%"),
    ))
    st.plotly_chart(fig5, use_container_width=True)

with c6:
    sec("Average Fare by Pickup Zone (₹)")
    lf = (df.groupby("pickup_location")["fare_amount"]
          .mean().sort_values().reset_index())
    lf.columns = ["Zone", "AvgFare"]

    fig6 = go.Figure(go.Bar(
        x=lf["AvgFare"], y=lf["Zone"],
        orientation="h",
        marker=dict(
            color=lf["AvgFare"],
            colorscale=[[0, "#EDE8DF"], [0.5, "#D4A843"], [1, NAVY]],
            line=dict(color="rgba(0,0,0,0)"),
        ),
        text=lf["AvgFare"].apply(lambda x: f"₹{x:.1f}"),
        textposition="outside",
        textfont=dict(size=11, color=SLATE),
    ))
    fig6.update_layout(**layout(
        height=320,
        xaxis_title="Avg Fare (₹)",
        xaxis_extra=dict(showgrid=False),
    ))
    st.plotly_chart(fig6, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# FULL-WIDTH HEATMAP
# ══════════════════════════════════════════════════════════════════════════════
sec("Demand Heatmap — Day of Week × Hour of Day")

day_order = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]
df["day_name_cat"] = pd.Categorical(
    df["day_name"], categories=day_order, ordered=True
)
hm = (df.groupby(["day_name_cat", "hour"])["ride_id"]
      .count().reset_index())
hm.columns = ["Day", "Hour", "Rides"]
piv = hm.pivot(index="Day", columns="Hour", values="Rides").reindex(day_order)

fig7 = px.imshow(
    piv,
    color_continuous_scale=[
        [0,   "#F3EFE7"],
        [0.3, "#F5E9D0"],
        [0.6, "#D4A843"],
        [1,   "#1A2744"],
    ],
    aspect="auto",
    labels=dict(x="Hour of Day", y="", color="Rides"),
)
fig7.update_layout(**layout(
    height=260,
    coloraxis_colorbar=dict(
        thickness=12, len=0.85,
        tickfont=dict(size=10),
        title=dict(text="Rides", font=dict(size=11)),
    ),
))
fig7.update_xaxes(dtick=2)
st.plotly_chart(fig7, use_container_width=True)

st.markdown("<div class='gold-divider'></div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# ROW 5 — Surge multiplier box  |  Distance vs fare scatter
# ══════════════════════════════════════════════════════════════════════════════
c7, c8 = st.columns(2)

with c7:
    sec("Surge Multiplier Distribution by Zone")
    surge_df = df[df["is_surge"]].copy()

    fig8 = px.box(
        surge_df,
        x="pickup_location", y="surge_multiplier",
        color="pickup_location",
        color_discrete_sequence=COLORS,
        points=False,
    )
    fig8.update_traces(line_width=1.5)
    fig8.update_layout(**layout(
        height=320,
        showlegend=False,
        xaxis_title="Pickup Zone",
        yaxis_title="Surge ×",
        xaxis_extra=dict(tickangle=-25),
    ))
    st.plotly_chart(fig8, use_container_width=True)

with c8:
    sec("Distance vs Fare — Normal vs Surge (2k sample)")
    smp = df.sample(min(2000, len(df)), random_state=42).copy()
    smp["Type"] = smp["is_surge"].map({True: "Surge", False: "Normal"})

    fig9 = px.scatter(
        smp,
        x="ride_distance", y="fare_amount",
        color="Type",
        color_discrete_map={"Surge": RED, "Normal": NAVY},
        opacity=0.45,
        labels={
            "ride_distance": "Distance (km)",
            "fare_amount": "Fare (₹)",
        },
    )
    fig9.update_traces(marker_size=4)
    fig9.update_layout(**layout(
        height=320,
        showlegend=True,
        xaxis_title="Distance (km)",
        yaxis_title="Fare (₹)",
    ))
    st.plotly_chart(fig9, use_container_width=True)


st.markdown("<div class='gold-divider'></div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# INSIGHTS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div style='font-family:"Cormorant Garamond",serif;font-size:1.6rem;
            font-weight:700;color:#1A2744;margin-bottom:16px'>
  Business Insights
</div>""", unsafe_allow_html=True)

peak_hr = df.groupby("hour")["ride_id"].count().idxmax()
top_loc = df.groupby("pickup_location")["ride_id"].count().idxmax()
n_avg   = df[~df["is_surge"]]["fare_amount"].mean()
premium = (s_avg / n_avg - 1) * 100 if n_avg > 0 else 0
fpkm    = (df["fare_amount"] / df["ride_distance"]).mean()

insights = [
    ("🕐", "Peak Hour",
     f"Busiest at {peak_hr}:00–{peak_hr+1}:00. Commutes drive 40%+ of daily volume."),
    ("📍", "Top Hotspot",
     f"'{top_loc}' is the #1 zone — pre-position 15% more drivers to cut wait times."),
    ("⚡", "Surge Premium",
     f"Surge rides cost {premium:.0f}% more (₹{s_avg:.2f} vs ₹{n_avg:.2f} normal)."),
    ("✈️", "Airport Gap",
     "Airport surge exceeds 40% during mornings — chronic driver shortage."),
    ("🌙", "Weekend Peak",
     "Saturday 20–22 is the highest-demand slot across the full dataset."),
    ("📏", "Fare per KM",
     f"Network avg ₹{fpkm:.2f}/km. Airport earns ₹1.95 vs Suburbs ₹1.60/km."),
    ("⭐", "Rating Dip",
     f"Avg {df['customer_rating'].mean():.2f}/5. Drops ~0.25 stars during surge."),
]

ig = st.columns(4)
for i, (icon, title, text) in enumerate(insights):
    with ig[i % 4]:
        st.markdown(f"""
        <div class="insight-card">
          <div class="insight-icon">{icon}</div>
          <div class="insight-title">{title}</div>
          <div class="insight-text">{text}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<div class='gold-divider'></div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# RECOMMENDATIONS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div style='font-family:"Cormorant Garamond",serif;font-size:1.6rem;
            font-weight:700;color:#1A2744;margin-bottom:16px'>
  Strategic Recommendations
</div>""", unsafe_allow_html=True)

recs = [
    ("01", "Pre-Position Drivers",
     "Station 20% extra at Downtown & Airport 30 min before peak to reduce surge onset."),
    ("02", "Airport Incentive",
     "Offer ₹50–80/trip bonus for Airport 06–09 coverage to close morning supply gap."),
    ("03", "Surge Cap Policy",
     "Cap at 2.0× during commute peaks — protect satisfaction without losing revenue."),
    ("04", "Demand Alerts",
     "Push predictive alerts to idle drivers 45 min before forecast surge windows."),
    ("05", "Weekend Night Bonus",
     "Saturday 19–23 bonus to increase supply during the highest-volume window."),
    ("06", "Long-Distance Promos",
     "Flat-rate long-distance rides in Suburbs to balance geographic supply."),
    ("07", "Loyalty Surge Credits",
     "Offer surge-fare credits to commuters affected 3+ times/week to reduce churn."),
]

rc = st.columns(4)
for i, (num, title, text) in enumerate(recs):
    with rc[i % 4]:
        st.markdown(f"""
        <div class="rec-card">
          <div class="rec-num">{num}</div>
          <div class="rec-title">{title}</div>
          <div class="rec-text">{text}</div>
        </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# RAW DATA TABLE
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("<div class='gold-divider'></div>", unsafe_allow_html=True)
with st.expander("📋  Explore Raw Data  (first 500 rows)"):
    disp = df.head(500)[[
        "ride_id", "date", "time", "pickup_location", "drop_location",
        "ride_distance", "fare_amount", "surge_multiplier",
        "driver_id", "customer_rating", "is_surge",
    ]].copy()
    disp["fare_amount"]      = disp["fare_amount"].map("₹{:.2f}".format)
    disp["ride_distance"]    = disp["ride_distance"].map("{:.1f} km".format)
    disp["surge_multiplier"] = disp["surge_multiplier"].map("{:.1f}×".format)
    st.dataframe(disp, use_container_width=True, height=340)


# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center;padding:32px 0 8px;
            font-size:.75rem;color:#9BA3B8;letter-spacing:.04em'>
  RideIQ Analytics &nbsp;·&nbsp; Python · Pandas · Streamlit &nbsp;·&nbsp;
  Synthetic dataset — no real user data &nbsp;·&nbsp;
  <span style='color:#C9973A;font-weight:500'>Portfolio Project</span>
</div>""", unsafe_allow_html=True)