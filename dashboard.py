import sqlite3

import altair as alt
import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="DLP Security Operations",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=Sora:wght@300;400;500;600;700&display=swap');

    :root {
        --bg-base:      #f4f8fc;
        --bg-surface:   #ffffff;
        --bg-raised:    #eef5fb;
        --bg-panel:     #f8fbfe;
        --border:       rgba(18,42,66,0.10);
        --border-accent:rgba(12,143,122,0.22);
        --teal:         #0c8f7a;
        --teal-dim:     rgba(12,143,122,0.10);
        --red:          #d6455d;
        --red-dim:      rgba(214,69,93,0.10);
        --amber:        #d18c18;
        --amber-dim:    rgba(209,140,24,0.10);
        --green:        #228a63;
        --green-dim:    rgba(34,138,99,0.10);
        --text-primary: #102030;
        --text-secondary:#546579;
        --text-muted:   #8091a5;
        --font-body:    'Sora', sans-serif;
        --font-mono:    'IBM Plex Mono', monospace;
        --radius-sm:    8px;
        --radius-md:    14px;
        --radius-lg:    20px;
    }

    html, body, [class*="css"] {
        font-family: var(--font-body);
    }

    /* ── App shell ── */
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(12,143,122,0.10), transparent 22%),
            radial-gradient(circle at top right, rgba(209,140,24,0.10), transparent 18%),
            linear-gradient(180deg, #f8fbfe 0%, #f1f6fb 100%);
        color: var(--text-primary);
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f7fbff 0%, #eef4fa 100%) !important;
        border-right: 1px solid var(--border) !important;
    }
    [data-testid="stSidebar"] * {
        color: var(--text-primary) !important;
    }
    [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] {
        background-color: var(--teal-dim) !important;
        border: 1px solid var(--border-accent) !important;
    }
    [data-testid="stSidebar"] section[data-testid="stSidebarContent"] {
        padding: 1.5rem 1.2rem;
    }
    .sidebar-logo {
        display: flex;
        align-items: center;
        gap: 10px;
        margin-bottom: 1.8rem;
        padding-bottom: 1.4rem;
        border-bottom: 1px solid var(--border);
    }
    .sidebar-logo-icon {
        width: 36px;
        height: 36px;
        background: var(--teal-dim);
        border: 1px solid var(--border-accent);
        border-radius: var(--radius-sm);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.1rem;
    }
    .sidebar-logo-text {
        font-size: 0.95rem;
        font-weight: 600;
        color: var(--text-primary);
        line-height: 1.2;
    }
    .sidebar-logo-sub {
        font-size: 0.72rem;
        color: var(--text-muted);
        font-family: var(--font-mono);
        letter-spacing: 0.04em;
    }
    .filter-group-label {
        font-size: 0.72rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: var(--text-muted);
        margin: 1.2rem 0 0.5rem 0;
    }

    /* ── Page header ── */
    .page-header {
        display: flex;
        align-items: flex-start;
        justify-content: space-between;
        padding: 1.4rem 1.6rem;
        background: linear-gradient(135deg, #ffffff 0%, #f2f8fc 100%);
        border: 1px solid var(--border);
        border-radius: var(--radius-lg);
        margin-bottom: 1.5rem;
        box-shadow: 0 18px 36px rgba(16, 32, 48, 0.06);
    }
    .page-header-left {}
    .page-header-eyebrow {
        font-family: var(--font-mono);
        font-size: 0.72rem;
        font-weight: 600;
        color: var(--teal);
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 0.4rem;
    }
    .page-header-title {
        font-size: 1.65rem;
        font-weight: 700;
        color: var(--text-primary);
        line-height: 1.2;
        margin-bottom: 0.3rem;
    }
    .page-header-subtitle {
        font-size: 0.88rem;
        color: var(--text-secondary);
    }
    .page-header-right {
        display: flex;
        flex-direction: column;
        align-items: flex-end;
        gap: 6px;
    }
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: var(--green-dim);
        border: 1px solid rgba(47,224,160,0.3);
        border-radius: 20px;
        padding: 4px 12px;
        font-size: 0.78rem;
        font-weight: 500;
        color: var(--green);
    }
    .status-dot {
        width: 7px;
        height: 7px;
        border-radius: 50%;
        background: var(--green);
        animation: pulse 2s infinite;
    }
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.3; }
    }
    .timestamp-badge {
        font-family: var(--font-mono);
        font-size: 0.7rem;
        color: var(--text-muted);
    }

    /* ── Section headers ── */
    .section-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: 1.8rem 0 0.85rem 0;
    }
    .section-title {
        font-size: 0.82rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: var(--text-secondary);
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .section-title::before {
        content: '';
        display: block;
        width: 3px;
        height: 14px;
        background: var(--teal);
        border-radius: 2px;
    }
    .section-count {
        font-family: var(--font-mono);
        font-size: 0.72rem;
        color: var(--text-muted);
        background: var(--bg-raised);
        border: 1px solid var(--border);
        border-radius: var(--radius-sm);
        padding: 2px 8px;
    }

    /* ── Metric cards ── */
    .kpi-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 12px;
        margin-bottom: 1.5rem;
    }
    .kpi-card {
        background: linear-gradient(180deg, #ffffff 0%, #f7fbfe 100%);
        border: 1px solid var(--border);
        border-radius: var(--radius-md);
        padding: 1.1rem 1.2rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 14px 28px rgba(16, 32, 48, 0.05);
    }
    .kpi-card::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
    }
    .kpi-card.total::before   { background: var(--teal); }
    .kpi-card.high::before    { background: var(--red); }
    .kpi-card.blocked::before { background: var(--amber); }
    .kpi-card.payload::before { background: var(--green); }
    .kpi-icon {
        font-size: 1.4rem;
        margin-bottom: 0.6rem;
        opacity: 0.85;
    }
    .kpi-label {
        font-size: 0.72rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.09em;
        color: var(--text-muted);
        margin-bottom: 0.25rem;
    }
    .kpi-value {
        font-size: 2rem;
        font-weight: 700;
        color: var(--text-primary);
        line-height: 1;
        margin-bottom: 0.4rem;
        font-family: var(--font-mono);
    }
    .kpi-value.red    { color: var(--red); }
    .kpi-value.amber  { color: var(--amber); }
    .kpi-value.green  { color: var(--green); }
    .kpi-value.teal   { color: var(--teal); }
    .kpi-note {
        font-size: 0.76rem;
        color: var(--text-secondary);
    }

    /* ── Chart panels ── */
    .chart-panel {
        background: rgba(255,255,255,0.88);
        border: 1px solid var(--border);
        border-radius: var(--radius-md);
        padding: 1.2rem 1.3rem;
        margin-bottom: 0;
        box-shadow: 0 14px 28px rgba(16, 32, 48, 0.05);
    }
    .chart-panel-title {
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--text-secondary);
        margin-bottom: 0.9rem;
        display: flex;
        align-items: center;
        gap: 7px;
    }
    .chart-panel-title-dot {
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: var(--teal);
    }

    /* ── Table ── */
    .table-panel {
        background: rgba(255,255,255,0.92);
        border: 1px solid var(--border);
        border-radius: var(--radius-md);
        padding: 1.2rem 1.3rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 14px 28px rgba(16, 32, 48, 0.05);
    }
    .stDataFrame {
        border-radius: var(--radius-sm) !important;
    }
    [data-testid="stDataFrame"] {
        border: 1px solid var(--border) !important;
    }
    [data-testid="stDataFrame"] * {
        color: var(--text-primary) !important;
    }

    /* ── Download button ── */
    .stDownloadButton > button {
        background: var(--teal-dim) !important;
        border: 1px solid var(--border-accent) !important;
        color: var(--teal) !important;
        border-radius: var(--radius-sm) !important;
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        padding: 0.45rem 1rem !important;
        font-family: var(--font-body) !important;
    }
    .stDownloadButton > button:hover {
        background: rgba(12,143,122,0.18) !important;
    }

    /* ── Divider ── */
    hr {
        border: none;
        border-top: 1px solid var(--border);
        margin: 1.5rem 0;
    }

    /* Remove Streamlit padding */
    .block-container {
        padding: 1.5rem 2rem 2rem 2rem !important;
        max-width: none !important;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
        border-bottom: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ─── Data loading ─────────────────────────────────────────────────────────────

@st.cache_data(ttl=5)
def load_logs():
    conn = sqlite3.connect("dlp.db")
    df = pd.read_sql_query("SELECT * FROM logs ORDER BY timestamp DESC", conn)
    conn.close()
    return df


def prepare_dataframe(df):
    if df.empty:
        return df
    out = df.copy()
    out["timestamp"] = pd.to_datetime(out["timestamp"])
    out["event_hour"] = out["timestamp"].dt.floor("h")
    out["size_kb"] = pd.to_numeric(out["size_kb"], errors="coerce").fillna(0)
    out["severity_score"] = pd.to_numeric(out["severity_score"], errors="coerce").fillna(0)
    out["risk_order"] = out["risk"].map({"High": 3, "Medium": 2, "Low": 1}).fillna(0)
    return out


df = prepare_dataframe(load_logs())


# ─── Sidebar ──────────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-logo">
            <div class="sidebar-logo-icon">🛡️</div>
            <div>
                <div class="sidebar-logo-text">DLP Command</div>
                <div class="sidebar-logo-sub">Security Operations</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="filter-group-label">Risk Level</div>', unsafe_allow_html=True)
    selected_risk = st.multiselect(
        "Risk level",
        options=sorted(df["risk"].dropna().unique()) if not df.empty else [],
        default=sorted(df["risk"].dropna().unique()) if not df.empty else [],
        label_visibility="collapsed",
    )

    st.markdown('<div class="filter-group-label">Source</div>', unsafe_allow_html=True)
    selected_source = st.multiselect(
        "Source",
        options=sorted(df["source"].dropna().unique()) if not df.empty else [],
        default=sorted(df["source"].dropna().unique()) if not df.empty else [],
        label_visibility="collapsed",
    )

    st.markdown('<div class="filter-group-label">Department</div>', unsafe_allow_html=True)
    selected_department = st.multiselect(
        "Department",
        options=sorted(df["department"].dropna().unique()) if not df.empty else [],
        default=sorted(df["department"].dropna().unique()) if not df.empty else [],
        label_visibility="collapsed",
    )

    st.markdown('<div class="filter-group-label">Channel</div>', unsafe_allow_html=True)
    selected_channel = st.multiselect(
        "Channel",
        options=sorted(df["channel"].dropna().unique()) if not df.empty else [],
        default=sorted(df["channel"].dropna().unique()) if not df.empty else [],
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        "<hr style='border-top:1px solid rgba(255,255,255,0.07); margin: 0 0 1rem 0'>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<div style='font-family:var(--font-mono,monospace);font-size:0.68rem;color:#4d6070;'>Cache TTL: 5s · v2.1.0</div>",
        unsafe_allow_html=True,
    )


# ─── Empty / error states ─────────────────────────────────────────────────────

if df.empty:
    st.warning("No logs found. Start the API and stream events to populate the dashboard.")
    st.stop()


# ─── Apply filters ────────────────────────────────────────────────────────────

filtered_df = df[
    df["risk"].isin(selected_risk)
    & df["source"].isin(selected_source)
    & df["department"].isin(selected_department)
    & df["channel"].isin(selected_channel)
].copy()

if filtered_df.empty:
    st.warning("No records match the current filter selections. Adjust the sidebar filters.")
    st.stop()


# ─── Computed metrics ─────────────────────────────────────────────────────────

latest_ts       = filtered_df["timestamp"].max()
high_risk_count = int((filtered_df["risk"] == "High").sum())
blocked_count   = int(filtered_df["action"].isin(["Blocked", "Quarantined"]).sum())
avg_payload_kb  = filtered_df["size_kb"].mean()
total_incidents = len(filtered_df)
block_rate      = blocked_count / total_incidents * 100 if total_incidents else 0


# ─── Page header ──────────────────────────────────────────────────────────────

st.markdown(
    f"""
    <div class="page-header">
        <div class="page-header-left">
            <div class="page-header-eyebrow">Security Operations · DLP</div>
            <div class="page-header-title">Data Loss Prevention Command Center</div>
            <div class="page-header-subtitle">
                Live visibility into risky content movement across teams, channels, and enforcement actions.
            </div>
        </div>
        <div class="page-header-right">
            <div class="status-badge"><span class="status-dot"></span> Live Monitoring</div>
            <div class="timestamp-badge">Last event: {latest_ts:%d %b %Y · %H:%M:%S}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ─── KPI row ─────────────────────────────────────────────────────────────────

st.markdown(
    f"""
    <div class="kpi-grid">
        <div class="kpi-card total">
            <div class="kpi-icon">📋</div>
            <div class="kpi-label">Total Incidents</div>
            <div class="kpi-value teal">{total_incidents:,}</div>
            <div class="kpi-note">Matching current filters</div>
        </div>
        <div class="kpi-card high">
            <div class="kpi-icon">🔴</div>
            <div class="kpi-label">High Risk Events</div>
            <div class="kpi-value red">{high_risk_count:,}</div>
            <div class="kpi-note">{high_risk_count/total_incidents*100:.1f}% of total incidents</div>
        </div>
        <div class="kpi-card blocked">
            <div class="kpi-icon">🚫</div>
            <div class="kpi-label">Blocked / Quarantined</div>
            <div class="kpi-value amber">{blocked_count:,}</div>
            <div class="kpi-note">Enforcement rate {block_rate:.1f}%</div>
        </div>
        <div class="kpi-card payload">
            <div class="kpi-icon">📦</div>
            <div class="kpi-label">Avg Payload Size</div>
            <div class="kpi-value green">{avg_payload_kb:.0f} <span style="font-size:1rem;font-weight:400">KB</span></div>
            <div class="kpi-note">Across all observed transfers</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)


# ─── Altair theme config ───────────────────────────────────────────────────────

CHART_BG   = "#ffffff"
TEXT_COLOR = "#546579"
GRID_COLOR = "rgba(16,32,48,0.08)"
FONT       = "Sora, sans-serif"

base_config = dict(
    background=CHART_BG,
    padding={"top": 12, "bottom": 8, "left": 8, "right": 8},
    axis=dict(
        gridColor=GRID_COLOR,
        domainColor=GRID_COLOR,
        tickColor=GRID_COLOR,
        labelColor=TEXT_COLOR,
        titleColor=TEXT_COLOR,
        labelFont=FONT,
        titleFont=FONT,
        labelFontSize=11,
        titleFontSize=12,
    ),
    legend=dict(
        labelColor=TEXT_COLOR,
        titleColor=TEXT_COLOR,
        labelFont=FONT,
        titleFont=FONT,
    ),
    title=dict(
        color=TEXT_COLOR,
        font=FONT,
        fontSize=12,
    ),
    view=dict(stroke=None),
)


def styled(chart):
    return chart.configure(**base_config)


# ─── Section: Temporal & Source analysis ────────────────────────────────────

st.markdown(
    """
    <div class="section-header">
        <div class="section-title">Temporal & Source Analysis</div>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2, gap="medium")

# Timeline
with col1:
    st.markdown('<div class="chart-panel"><div class="chart-panel-title"><span class="chart-panel-title-dot"></span>Incident Volume Over Time</div>', unsafe_allow_html=True)
    tl_data = (
        filtered_df.groupby(["event_hour", "risk"], as_index=False)
        .size()
        .rename(columns={"size": "events"})
    )
    timeline_chart = (
        alt.Chart(tl_data)
        .mark_area(opacity=0.72, line={"strokeWidth": 1.5})
        .encode(
            x=alt.X("event_hour:T", title="Time", axis=alt.Axis(format="%H:%M", labelAngle=-30)),
            y=alt.Y("events:Q", title="Events", stack="zero"),
            color=alt.Color(
                "risk:N",
                scale=alt.Scale(domain=["High","Medium","Low"], range=["#ff4d6d","#f4a522","#2fe0a0"]),
                legend=alt.Legend(orient="top-left"),
            ),
            tooltip=[
                alt.Tooltip("event_hour:T", title="Time", format="%d %b %H:%M"),
                alt.Tooltip("risk:N", title="Risk"),
                alt.Tooltip("events:Q", title="Events"),
            ],
        )
        .properties(height=260)
    )
    st.altair_chart(styled(timeline_chart), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Source breakdown
with col2:
    st.markdown('<div class="chart-panel"><div class="chart-panel-title"><span class="chart-panel-title-dot"></span>Risk Mix by Source</div>', unsafe_allow_html=True)
    source_chart = (
        alt.Chart(filtered_df)
        .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5, size=28)
        .encode(
            x=alt.X("source:N", title="Source", axis=alt.Axis(labelAngle=-20)),
            y=alt.Y("count():Q", title="Events"),
            color=alt.Color(
                "risk:N",
                scale=alt.Scale(domain=["High","Medium","Low"], range=["#ff4d6d","#f4a522","#2fe0a0"]),
                legend=None,
            ),
            tooltip=["source:N", "risk:N", alt.Tooltip("count():Q", title="Events")],
        )
        .properties(height=260)
    )
    st.altair_chart(styled(source_chart), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


# ─── Section: User & Policy analysis ────────────────────────────────────────

st.markdown(
    """
    <div class="section-header">
        <div class="section-title">User & Policy Analysis</div>
    </div>
    """,
    unsafe_allow_html=True,
)

col3, col4 = st.columns(2, gap="medium")

# Top users
with col3:
    st.markdown('<div class="chart-panel"><div class="chart-panel-title"><span class="chart-panel-title-dot"></span>Most Active Users</div>', unsafe_allow_html=True)
    top_users = (
        filtered_df.groupby("user", as_index=False)
        .agg(events=("id","count"), avg_severity=("severity_score","mean"))
        .sort_values("events", ascending=False)
        .head(8)
    )
    user_chart = (
        alt.Chart(top_users)
        .mark_bar(cornerRadiusEnd=5, size=20)
        .encode(
            x=alt.X("events:Q", title="Events"),
            y=alt.Y("user:N", sort="-x", title=None),
            color=alt.Color(
                "avg_severity:Q",
                scale=alt.Scale(scheme="goldred"),
                title="Avg Severity",
                legend=alt.Legend(orient="top-right"),
            ),
            tooltip=["user:N", "events:Q", alt.Tooltip("avg_severity:Q", title="Avg Severity", format=".1f")],
        )
        .properties(height=260)
    )
    st.altair_chart(styled(user_chart), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Policy donut
with col4:
    st.markdown('<div class="chart-panel"><div class="chart-panel-title"><span class="chart-panel-title-dot"></span>Policy Distribution</div>', unsafe_allow_html=True)
    policy_chart = (
        alt.Chart(filtered_df)
        .mark_arc(innerRadius=65, outerRadius=110)
        .encode(
            theta=alt.Theta("count():Q"),
            color=alt.Color(
                "policy:N",
                scale=alt.Scale(scheme="tableau20"),
                legend=alt.Legend(orient="right"),
            ),
            tooltip=["policy:N", alt.Tooltip("count():Q", title="Events")],
        )
        .properties(height=260)
    )
    st.altair_chart(styled(policy_chart), use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


# ─── Section: Exposure heatmap ───────────────────────────────────────────────

st.markdown(
    """
    <div class="section-header">
        <div class="section-title">Exposure Heatmap — Department × Channel</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="chart-panel"><div class="chart-panel-title"><span class="chart-panel-title-dot"></span>Average Severity Intensity</div>', unsafe_allow_html=True)
hm_data = (
    filtered_df.groupby(["department", "channel"], as_index=False)
    .agg(events=("id","count"), avg_severity=("severity_score","mean"))
)
heatmap = (
    alt.Chart(hm_data)
    .mark_rect(cornerRadius=6)
    .encode(
        x=alt.X("channel:N", title="Channel"),
        y=alt.Y("department:N", title="Department"),
        color=alt.Color(
            "avg_severity:Q",
            scale=alt.Scale(scheme="goldred"),
            title="Avg Severity",
        ),
        tooltip=["department:N", "channel:N", "events:Q", alt.Tooltip("avg_severity:Q", title="Avg Severity", format=".1f")],
    )
    .properties(height=280)
)
st.altair_chart(styled(heatmap), use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)


# ─── Section: Recent incidents table ─────────────────────────────────────────

recent_cols = [
    "timestamp","filename","classification","risk",
    "source","department","user","policy","action","severity_score","size_kb",
]
recent_df = (
    filtered_df
    .sort_values(["risk_order","timestamp"], ascending=[False,False])[recent_cols]
    .reset_index(drop=True)
)

st.markdown(
    f"""
    <div class="section-header">
        <div class="section-title">Recent Incidents</div>
        <div class="section-count">{len(recent_df):,} records</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="table-panel">', unsafe_allow_html=True)
st.dataframe(
    recent_df,
    use_container_width=True,
    height=340,
    column_config={
        "timestamp":      st.column_config.DatetimeColumn("Timestamp", format="DD MMM YYYY HH:mm"),
        "severity_score": st.column_config.ProgressColumn("Severity", min_value=0, max_value=10, format="%.1f"),
        "size_kb":        st.column_config.NumberColumn("Size (KB)", format="%.1f KB"),
        "risk":           st.column_config.TextColumn("Risk"),
    },
)
st.markdown("</div>", unsafe_allow_html=True)


# ─── Export ───────────────────────────────────────────────────────────────────

export_df = filtered_df.drop(columns=["risk_order","event_hour"], errors="ignore")
st.download_button(
    "⬇ Export Filtered Report (CSV)",
    export_df.to_csv(index=False),
    file_name="dlp_security_report.csv",
    mime="text/csv",
)
