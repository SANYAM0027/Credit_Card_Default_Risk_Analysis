import streamlit as st
import streamlit.components.v1 as components

# Set page to wide mode to accommodate the 1400px dashboard
st.set_page_config(layout="wide", page_title="Credit Card Default Risk Dashboard")

# The HTML/CSS code provided
dashboard_html = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Credit Card Default Risk Dashboard</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
  :root {
    --navy: #050e2a;
    --panel: #0a1535;
    --card: #0f1e45;
    --border: #1a3060;
    --royal: #1a56db;
    --mid: #3b82f6;
    --sky: #93c5fd;
    --red: #ef4444;
    --red-soft: rgba(239,68,68,0.12);
    --green: #10b981;
    --green-soft: rgba(16,185,129,0.12);
    --orange: #f59e0b;
    --orange-soft: rgba(245,158,11,0.12);
    --purple: #8b5cf6;
    --purple-soft: rgba(139,92,246,0.12);
    --gold: #f59e0b;
    --text: #e2e8f0;
    --muted: #64748b;
    --dim: #94a3b8;
  }

  * { margin: 0; padding: 0; box-sizing: border-box; }

  body {
    background: var(--navy);
    color: var(--text);
    font-family: 'Syne', sans-serif;
    width: 1380px; /* Adjusted slightly for streamlit padding */
    margin: 0 auto;
    padding: 20px;
  }

  /* ── HEADER ── */
  .header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background: var(--panel);
    border: 1px solid var(--border);
    border-top: 3px solid var(--royal);
    border-radius: 12px;
    padding: 18px 28px;
    margin-bottom: 16px;
  }
  .header-left h1 {
    font-size: 22px;
    font-weight: 800;
    color: #fff;
    letter-spacing: -0.5px;
  }
  .header-left p {
    font-size: 11px;
    color: var(--muted);
    margin-top: 4px;
    font-family: 'Space Mono', monospace;
  }
  .header-tags { display: flex; gap: 8px; margin-top: 8px; }
  .tag {
    font-size: 10px;
    font-family: 'Space Mono', monospace;
    padding: 3px 10px;
    border-radius: 4px;
    background: rgba(26,86,219,0.2);
    border: 1px solid rgba(26,86,219,0.4);
    color: var(--sky);
  }
  .header-right { text-align: right; }
  .header-right .author {
    font-size: 14px;
    font-weight: 700;
    color: var(--gold);
  }
  .header-right .role {
    font-size: 11px;
    color: var(--muted);
    margin-top: 2px;
  }
  .confidential {
    display: inline-block;
    margin-top: 6px;
    font-size: 9px;
    font-family: 'Space Mono', monospace;
    padding: 2px 8px;
    background: rgba(239,68,68,0.15);
    border: 1px solid rgba(239,68,68,0.3);
    border-radius: 3px;
    color: var(--red);
    letter-spacing: 1px;
    text-transform: uppercase;
  }

  /* ── KPI ROW ── */
  .kpi-row {
    display: grid;
    grid-template-columns: repeat(7, 1fr);
    gap: 10px;
    margin-bottom: 16px;
  }
  .kpi {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px;
    position: relative;
    overflow: hidden;
  }
  .kpi::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
  }
  .kpi.blue::before   { background: var(--royal); }
  .kpi.red::before    { background: var(--red); }
  .kpi.green::before  { background: var(--green); }
  .kpi.orange::before { background: var(--orange); }
  .kpi.purple::before { background: var(--purple); }

  .kpi-label {
    font-size: 9px;
    font-family: 'Space Mono', monospace;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 6px;
  }
  .kpi-value {
    font-size: 26px;
    font-weight: 800;
    line-height: 1;
    margin-bottom: 4px;
  }
  .kpi.blue .kpi-value   { color: var(--sky); }
  .kpi.red .kpi-value    { color: var(--red); }
  .kpi.green .kpi-value  { color: var(--green); }
  .kpi.orange .kpi-value { color: var(--orange); }
  .kpi.purple .kpi-value { color: var(--purple); }

  .kpi-sub { font-size: 10px; color: var(--dim); margin-bottom: 8px; }
  .kpi-bar-track {
    height: 4px;
    background: rgba(255,255,255,0.08);
    border-radius: 2px;
    overflow: hidden;
  }
  .kpi-bar-fill { height: 100%; border-radius: 2px; }
  .kpi.blue .kpi-bar-fill   { background: var(--royal); }
  .kpi.red .kpi-bar-fill    { background: var(--red); }
  .kpi.green .kpi-bar-fill  { background: var(--green); }
  .kpi.orange .kpi-bar-fill { background: var(--orange); }
  .kpi.purple .kpi-bar-fill { background: var(--purple); }

  /* ── MAIN GRID ── */
  .main-grid {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr 1fr;
    gap: 12px;
    margin-bottom: 12px;
  }

  /* ── BOTTOM GRID ── */
  .bottom-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-bottom: 12px;
  }

  /* ── PANEL ── */
  .panel {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px;
  }
  .panel-title {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
    color: var(--sky);
    margin-bottom: 14px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .panel-title span { opacity: 0.6; }

  /* ── DONUT ── */
  .donut-wrap {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 14px;
  }
  .donut-svg { flex-shrink: 0; }
  .donut-legend { flex: 1; }
  .legend-item {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 8px;
  }
  .legend-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    flex-shrink: 0;
  }
  .legend-label { font-size: 11px; color: var(--dim); }
  .legend-val { font-size: 13px; font-weight: 700; margin-left: auto; }

  .alert-box {
    background: rgba(239,68,68,0.1);
    border: 1px solid rgba(239,68,68,0.25);
    border-radius: 6px;
    padding: 8px 10px;
    font-size: 10px;
    color: var(--dim);
    line-height: 1.5;
  }
  .alert-box strong { color: var(--red); }

  /* ── BAR ROWS ── */
  .bar-row { margin-bottom: 10px; }
  .bar-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 4px;
  }
  .bar-name { font-size: 11px; color: var(--dim); font-family: 'Space Mono', monospace; }
  .bar-pct  { font-size: 12px; font-weight: 700; }
  .bar-track {
    height: 8px;
    background: rgba(255,255,255,0.07);
    border-radius: 4px;
    overflow: hidden;
  }
  .bar-fill { height: 100%; border-radius: 4px; }

  /* ── MINI TABLE ── */
  .mini-table { width: 100%; border-collapse: collapse; }
  .mini-table th {
    font-size: 9px;
    font-family: 'Space Mono', monospace;
    text-transform: uppercase;
    color: var(--muted);
    letter-spacing: 0.5px;
    padding: 5px 8px;
    background: rgba(26,86,219,0.12);
    text-align: left;
  }
  .mini-table td {
    font-size: 11px;
    padding: 6px 8px;
    border-bottom: 1px solid rgba(26,48,96,0.5);
    color: var(--dim);
  }
  .mini-table tr:last-child td { border-bottom: none; }
  .mini-table tr.danger td { background: rgba(239,68,68,0.07); }
  .mini-table tr.safe td   { background: rgba(16,185,129,0.07); }
  .val-red    { color: var(--red) !important; font-weight: 700; }
  .val-orange { color: var(--orange) !important; font-weight: 700; }
  .val-green  { color: var(--green) !important; font-weight: 700; }
  .val-blue   { color: var(--sky) !important; font-weight: 700; }
  .val-gold   { color: var(--gold) !important; font-weight: 700; }

  /* ── BEHAVIORAL FORMULA ── */
  .formula-box {
    background: rgba(26,86,219,0.1);
    border: 1px solid rgba(26,86,219,0.25);
    border-radius: 6px;
    padding: 8px 12px;
    font-size: 10px;
    font-family: 'Space Mono', monospace;
    color: var(--sky);
    margin-bottom: 12px;
    text-align: center;
    line-height: 1.6;
  }

  /* ── STRATEGY CARDS ── */
  .strategy-grid {
    display: grid;
    grid-template-columns: 1fr 1fr 1fr 1fr;
    gap: 10px;
  }
  .strat-card {
    border-radius: 8px;
    padding: 12px;
    border: 1px solid;
  }
  .strat-card.s1 { background: rgba(26,86,219,0.1); border-color: rgba(26,86,219,0.3); }
  .strat-card.s2 { background: rgba(245,158,11,0.1); border-color: rgba(245,158,11,0.3); }
  .strat-card.s3 { background: rgba(16,185,129,0.1); border-color: rgba(16,185,129,0.3); }
  .strat-card.s4 { background: rgba(139,92,246,0.1); border-color: rgba(139,92,246,0.3); }
  .strat-icon { font-size: 18px; margin-bottom: 6px; }
  .strat-title { font-size: 12px; font-weight: 700; color: #fff; margin-bottom: 5px; }
  .strat-desc { font-size: 10px; color: var(--dim); line-height: 1.5; }

  /* ── INSIGHTS ── */
  .insights-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 0; }
  .insight-item {
    display: flex;
    align-items: flex-start;
    gap: 8px;
    padding: 7px 0;
    border-bottom: 1px solid rgba(26,48,96,0.4);
  }
  .insight-item:nth-last-child(-n+2) { border-bottom: none; }
  .insight-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    flex-shrink: 0;
    margin-top: 4px;
  }
  .insight-text { font-size: 11px; color: var(--dim); line-height: 1.5; }
  .insight-text strong { color: #fff; }
  .insight-item:nth-child(odd) { padding-right: 16px; }
  .insight-item:nth-child(even) { padding-left: 16px; border-left: 1px solid rgba(26,48,96,0.4); }

  /* ── FOOTER ── */
  .footer {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
  }
  .footer-left  { font-size: 10px; color: var(--muted); font-family: 'Space Mono', monospace; }
  .footer-mid   { font-size: 10px; color: var(--muted); text-align: center; }
  .footer-right { font-size: 10px; color: var(--muted); font-family: 'Space Mono', monospace; text-align: right; }
  .footer-right .author-foot { color: var(--gold); font-weight: 700; }
</style>
</head>
<body>

<div class="header">
  <div class="header-left">
    <h1>📊 Credit Card Default Risk Dashboard</h1>
    <p>Behavioral &amp; Segmentation-Based Risk Assessment · MySQL + SQL · 30,000 Customers</p>
    <div class="header-tags">
      <span class="tag">MySQL</span>
      <span class="tag">SQL</span>
      <span class="tag">Feature Engineering</span>
      <span class="tag">Segmentation</span>
      <span class="tag">Behavioral Modeling</span>
    </div>
  </div>
  <div class="header-right">
    <div class="author">👤 Sanyam Chanana</div>
    <div class="role">Risk Analytics Division</div>
    <div class="confidential">⬤ Confidential</div>
  </div>
</div>

<div class="kpi-row">
  <div class="kpi blue">
    <div class="kpi-label">Total Customers</div>
    <div class="kpi-value">30K</div>
    <div class="kpi-sub">30,000 records</div>
    <div class="kpi-bar-track"><div class="kpi-bar-fill" style="width:100%"></div></div>
  </div>
  <div class="kpi red">
    <div class="kpi-label">Default Rate</div>
    <div class="kpi-value">22.12%</div>
    <div class="kpi-sub">1 in 5 customers</div>
    <div class="kpi-bar-track"><div class="kpi-bar-fill" style="width:22%"></div></div>
  </div>
  <div class="kpi red">
    <div class="kpi-label">Defaulters</div>
    <div class="kpi-value">6,636</div>
    <div class="kpi-sub">Confirmed defaults</div>
    <div class="kpi-bar-track"><div class="kpi-bar-fill" style="width:22%"></div></div>
  </div>
  <div class="kpi green">
    <div class="kpi-label">Non-Defaulters</div>
    <div class="kpi-value">23,364</div>
    <div class="kpi-sub">Performing accounts</div>
    <div class="kpi-bar-track"><div class="kpi-bar-fill" style="width:78%"></div></div>
  </div>
  <div class="kpi orange">
    <div class="kpi-label">Highest Risk Seg.</div>
    <div class="kpi-value">38.98%</div>
    <div class="kpi-sub">Low Limit + Senior</div>
    <div class="kpi-bar-track"><div class="kpi-bar-fill" style="width:39%"></div></div>
  </div>
  <div class="kpi green">
    <div class="kpi-label">Safest Segment</div>
    <div class="kpi-value">14.03%</div>
    <div class="kpi-sub">High Limit + Young</div>
    <div class="kpi-bar-track"><div class="kpi-bar-fill" style="width:14%"></div></div>
  </div>
  <div class="kpi purple">
    <div class="kpi-label">Risk Model Spread</div>
    <div class="kpi-value">5.3×</div>
    <div class="kpi-sub">13.8% → 73.7%</div>
    <div class="kpi-bar-track"><div class="kpi-bar-fill" style="width:74%"></div></div>
  </div>
</div>

<div class="main-grid">

  <div class="panel">
    <div class="panel-title">🥧 <span>Portfolio</span> Default Overview</div>
    <div class="donut-wrap">
      <svg class="donut-svg" width="100" height="100" viewBox="0 0 100 100">
        <circle cx="50" cy="50" r="40" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="18"/>
        <circle cx="50" cy="50" r="40" fill="none" stroke="#10b981" stroke-width="18"
          stroke-dasharray="195.4 251.2" stroke-dashoffset="0" transform="rotate(-90 50 50)"/>
        <circle cx="50" cy="50" r="40" fill="none" stroke="#ef4444" stroke-width="18"
          stroke-dasharray="55.5 251.2" stroke-dashoffset="-195.7" transform="rotate(-90 50 50)"/>
        <text x="50" y="46" text-anchor="middle" font-size="11" font-weight="800" fill="white" font-family="Syne">22.12%</text>
        <text x="50" y="59" text-anchor="middle" font-size="7" fill="#64748b" font-family="Syne">default</text>
      </svg>
      <div class="donut-legend">
        <div class="legend-item">
          <div class="legend-dot" style="background:#ef4444"></div>
          <span class="legend-label">Defaulters</span>
          <span class="legend-val val-red">6,636</span>
        </div>
        <div class="legend-item">
          <div class="legend-dot" style="background:#10b981"></div>
          <span class="legend-label">Non-Default</span>
          <span class="legend-val val-green">23,364</span>
        </div>
      </div>
    </div>
    <div class="alert-box">
      <strong>⚠ Portfolio Alert:</strong> 22.12% default rate exceeds typical industry thresholds. Segmentation-based mitigation is critical.
    </div>
  </div>

  <div class="panel">
    <div class="panel-title">💳 <span>Credit Limit</span> Segmentation</div>

    <div class="bar-row">
      <div class="bar-header">
        <span class="bar-name">Low Limit (&lt;50K)</span>
        <span class="bar-pct val-red">36.07%</span>
      </div>
      <div class="bar-track"><div class="bar-fill" style="width:72.1%;background:#ef4444"></div></div>
    </div>
    <div class="bar-row">
      <div class="bar-header">
        <span class="bar-name">Medium (50K–150K)</span>
        <span class="bar-pct val-orange">24.44%</span>
      </div>
      <div class="bar-track"><div class="bar-fill" style="width:48.9%;background:#f59e0b"></div></div>
    </div>
    <div class="bar-row" style="margin-bottom:14px">
      <div class="bar-header">
        <span class="bar-name">High Limit (&gt;150K)</span>
        <span class="bar-pct val-green">15.64%</span>
      </div>
      <div class="bar-track"><div class="bar-fill" style="width:31.3%;background:#10b981"></div></div>
    </div>

    <table class="mini-table">
      <thead><tr><th>Segment</th><th>Range</th><th>Default Rate</th></tr></thead>
      <tbody>
        <tr class="danger"><td>Low Limit</td><td>&lt;50K</td><td class="val-red">36.07%</td></tr>
        <tr><td>Medium</td><td>50K–150K</td><td class="val-orange">24.44%</td></tr>
        <tr class="safe"><td>High Limit</td><td>&gt;150K</td><td class="val-green">15.64%</td></tr>
      </tbody>
    </table>
  </div>

  <div class="panel">
    <div class="panel-title">🧠 <span>Behavioral</span> Risk Model</div>
    <div class="formula-box">
      avg_delay = (PAY_0 + PAY_2 + PAY_3 + PAY_4 + PAY_5 + PAY_6) ÷ 6
    </div>

    <div class="bar-row">
      <div class="bar-header">
        <span class="bar-name">Very High Risk</span>
        <span class="bar-pct val-red">73.70%</span>
      </div>
      <div class="bar-track"><div class="bar-fill" style="width:73.7%;background:#ef4444"></div></div>
    </div>
    <div class="bar-row">
      <div class="bar-header">
        <span class="bar-name">High Risk</span>
        <span class="bar-pct val-orange">57.37%</span>
      </div>
      <div class="bar-track"><div class="bar-fill" style="width:57.4%;background:#f97316"></div></div>
    </div>
    <div class="bar-row">
      <div class="bar-header">
        <span class="bar-name">Medium Risk</span>
        <span class="bar-pct val-gold">37.11%</span>
      </div>
      <div class="bar-track"><div class="bar-fill" style="width:37.1%;background:#f59e0b"></div></div>
    </div>
    <div class="bar-row">
      <div class="bar-header">
        <span class="bar-name">Low Risk</span>
        <span class="bar-pct val-green">13.81%</span>
      </div>
      <div class="bar-track"><div class="bar-fill" style="width:13.8%;background:#10b981"></div></div>
    </div>

    <table class="mini-table" style="margin-top:10px">
      <thead><tr><th>Tier</th><th>Rate</th><th>Action</th></tr></thead>
      <tbody>
        <tr class="danger"><td>Very High</td><td class="val-red">73.70%</td><td style="font-size:10px;color:#ef4444">Restrict</td></tr>
        <tr><td>High</td><td class="val-orange">57.37%</td><td style="font-size:10px;color:#f59e0b">Monitor</td></tr>
        <tr><td>Medium</td><td class="val-gold">37.11%</td><td style="font-size:10px;color:#f59e0b">Engage</td></tr>
        <tr class="safe"><td>Low</td><td class="val-green">13.81%</td><td style="font-size:10px;color:#10b981">Reward</td></tr>
      </tbody>
    </table>
  </div>

  <div class="panel">
    <div class="panel-title">👥 <span>Age Group</span> &amp; Combined Risk</div>

    <div style="margin-bottom:12px">
      <div class="bar-row">
        <div class="bar-header">
          <span class="bar-name">Young (&lt;30)</span>
          <span class="bar-pct val-blue">22.84%</span>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:45.7%;background:#3b82f6"></div></div>
      </div>
      <div class="bar-row">
        <div class="bar-header">
          <span class="bar-name">Middle Age (30–50)</span>
          <span class="bar-pct val-green">21.32%</span>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:42.6%;background:#10b981"></div></div>
      </div>
      <div class="bar-row">
        <div class="bar-header">
          <span class="bar-name">Senior (&gt;50)</span>
          <span class="bar-pct val-orange">25.43%</span>
        </div>
        <div class="bar-track"><div class="bar-fill" style="width:50.9%;background:#f59e0b"></div></div>
      </div>
    </div>

    <div style="font-size:10px;color:var(--muted);font-family:'Space Mono',monospace;margin-bottom:8px;text-transform:uppercase;letter-spacing:0.5px">Combined Risk Matrix</div>
    <table class="mini-table">
      <thead><tr><th>Combination</th><th>Rate</th><th>Risk</th></tr></thead>
      <tbody>
        <tr class="danger"><td style="font-weight:700;color:#fff">Low + Senior</td><td class="val-red">38.98%</td><td style="font-size:10px;color:#ef4444">▲ Highest</td></tr>
        <tr><td>Low + Young</td><td class="val-orange">~36%</td><td style="font-size:10px;color:#f59e0b">Very High</td></tr>
        <tr><td>Mid + Senior</td><td class="val-gold">~26%</td><td style="font-size:10px;color:#f59e0b">Elevated</td></tr>
        <tr><td>High + Mid</td><td class="val-blue">~16%</td><td style="font-size:10px;color:#3b82f6">Low</td></tr>
        <tr class="safe"><td style="font-weight:700;color:#fff">High + Young</td><td class="val-green">14.03%</td><td style="font-size:10px;color:#10b981">▼ Safest</td></tr>
      </tbody>
    </table>
  </div>
</div>

<div class="bottom-grid">
  <div class="panel">
    <div class="panel-title">📋 <span>Strategic</span> Recommendations</div>
    <div class="strategy-grid">
      <div class="strat-card s1"><div class="strat-icon">🛡️</div><div class="strat-title">Credit Control</div><div class="strat-desc">Reduce exposure for Very High Risk. Reassess underwriting.</div></div>
      <div class="strat-card s2"><div class="strat-icon">🔔</div><div class="strat-title">Monitoring</div><div class="strat-desc">Automate early-warning alerts for repayment delays.</div></div>
      <div class="strat-card s3"><div class="strat-icon">💚</div><div class="strat-title">Retention</div><div class="strat-desc">Incentivize Low Risk customers. Offer EMI options.</div></div>
      <div class="strat-card s4"><div class="strat-icon">📈</div><div class="strat-title">Optimization</div><div class="strat-desc">Improve capital allocation and reduce expected loss.</div></div>
    </div>
  </div>

  <div class="panel">
    <div class="panel-title">💡 <span>Key</span> Insights &amp; Conclusions</div>
    <div class="insights-grid">
      <div class="insight-item"><div class="insight-dot" style="background:#ef4444"></div><div class="insight-text"><strong>22.12%</strong> overall default rate — 1 in 5 customers default.</div></div>
      <div class="insight-item"><div class="insight-dot" style="background:#10b981"></div><div class="insight-text"><strong>High Limit + Young</strong> is the safest segment (14.03%).</div></div>
      <div class="insight-item"><div class="insight-dot" style="background:#f59e0b"></div><div class="insight-text"><strong>Low Limit</strong> customers are highest risk at 36.07%.</div></div>
      <div class="insight-item"><div class="insight-dot" style="background:#8b5cf6"></div><div class="insight-text"><strong>Repayment history</strong> is the strongest predictor.</div></div>
    </div>
  </div>
</div>

<div class="footer">
  <div class="footer-left">MySQL · SQL · Python · Streamlit</div>
  <div class="footer-mid">Credit Card Default Risk Dashboard · 30,000 Customers</div>
  <div class="footer-right"><span class="author-foot">Sanyam Chanana</span> · Risk Analytics Division</div>
</div>

</body>
</html>
"""

# Render the HTML in Streamlit
components.html(dashboard_html, height=950, scrolling=True)