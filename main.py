# ============================================================
# Student Performance Analyzer
# Run:  python main.py
# Opens a beautiful dashboard in your browser automatically!
# ============================================================

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os, base64, webbrowser
from io import BytesIO

# ── Subjects ─────────────────────────────────────────────────
SUBJECTS = ["Math", "Science", "English", "History", "Computer"]

# ── 1. Load Data ─────────────────────────────────────────────
def load_data():
    df = pd.read_csv("data/students.csv")
    print(f"✔  Loaded {len(df)} student records.")
    return df

# ── 2. Preprocess ─────────────────────────────────────────────
def preprocess(df):
    df["Total"]      = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    df["Grade"]      = df["Percentage"].apply(assign_grade)
    df["Status"]     = df["Percentage"].apply(lambda p: "Pass" if p >= 40 else "Fail")
    return df

def assign_grade(p):
    if p >= 90: return "A+"
    elif p >= 80: return "A"
    elif p >= 70: return "B"
    elif p >= 60: return "C"
    elif p >= 50: return "D"
    else: return "F"

# ── 3. Stats ──────────────────────────────────────────────────
def compute_statistics(df):
    stats = {}
    for sub in SUBJECTS:
        m = df[sub].to_numpy()
        stats[sub] = {
            "mean": round(np.mean(m), 1),
            "median": round(np.median(m), 1),
            "std": round(np.std(m), 1),
            "max": int(np.max(m)),
            "min": int(np.min(m)),
        }
    return stats

# ── 4. Chart helper ───────────────────────────────────────────
def fig_to_base64(fig):
    buf = BytesIO()
    fig.savefig(buf, format="png", dpi=130, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    buf.seek(0)
    data = base64.b64encode(buf.read()).decode("utf-8")
    plt.close(fig)
    return data

# ── 5. Charts ─────────────────────────────────────────────────
DARK_BG  = "#1e2130"
CARD_BG  = "#252a3d"
TEXT_COL = "#e0e4f0"
GRID_COL = "#2e3450"

def chart_subject_averages(df):
    avgs   = [df[s].mean() for s in SUBJECTS]
    colors = ["#6c8ef5","#5ddbb8","#f7c948","#f07b6e","#b07ef5"]
    fig, ax = plt.subplots(figsize=(7, 4), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)
    bars = ax.bar(SUBJECTS, avgs, color=colors, width=0.55, zorder=3)
    for bar, avg in zip(bars, avgs):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                f"{avg:.1f}", ha="center", va="bottom",
                fontsize=10, color=TEXT_COL, fontweight="bold")
    ax.axhline(40, color="#ff6b6b", linestyle="--", linewidth=1.2,
               label="Pass mark (40)", zorder=2)
    ax.set_ylim(0, 115)
    ax.set_title("Subject-wise Average Marks", color=TEXT_COL,
                 fontsize=13, fontweight="bold", pad=14)
    ax.tick_params(colors=TEXT_COL)
    ax.set_ylabel("Average Marks", color=TEXT_COL)
    ax.yaxis.grid(True, color=GRID_COL, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    for spine in ax.spines.values(): spine.set_visible(False)
    legend = ax.legend(facecolor=CARD_BG, labelcolor=TEXT_COL, fontsize=9)
    return fig_to_base64(fig)

def chart_grade_pie(df):
    grade_order = ["A+","A","B","C","D","F"]
    counts = df["Grade"].value_counts()
    grades = [g for g in grade_order if g in counts.index]
    vals   = [counts[g] for g in grades]
    colors = ["#5ddbb8","#6c8ef5","#f7c948","#f07b6e","#b07ef5","#ff6b6b"]
    fig, ax = plt.subplots(figsize=(5.5, 4.5), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)
    wedges, texts, autotexts = ax.pie(
        vals, labels=grades, autopct="%1.0f%%",
        colors=colors[:len(grades)], startangle=120,
        wedgeprops={"edgecolor": DARK_BG, "linewidth": 2})
    for t in texts:    t.set_color(TEXT_COL); t.set_fontsize(12)
    for t in autotexts: t.set_color("#1e2130"); t.set_fontsize(10); t.set_fontweight("bold")
    ax.set_title("Grade Distribution", color=TEXT_COL,
                 fontsize=13, fontweight="bold", pad=14)
    return fig_to_base64(fig)

def chart_top_bottom(df):
    top5    = df.nlargest(5,  "Percentage")[["Name","Percentage"]].iloc[::-1]
    bottom5 = df.nsmallest(5, "Percentage")[["Name","Percentage"]].iloc[::-1]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4), facecolor=DARK_BG)
    for ax in (ax1, ax2): ax.set_facecolor(DARK_BG)
    ax1.barh(top5["Name"], top5["Percentage"], color="#5ddbb8", height=0.55)
    ax1.set_title("Top 5 Students", color=TEXT_COL, fontsize=12, fontweight="bold")
    ax1.set_xlim(0, 110)
    ax1.tick_params(colors=TEXT_COL)
    for spine in ax1.spines.values(): spine.set_visible(False)
    ax1.xaxis.grid(True, color=GRID_COL, linewidth=0.8)
    ax1.set_axisbelow(True)
    for i, v in enumerate(top5["Percentage"]):
        ax1.text(v+1, i, f"{v:.1f}%", va="center", color=TEXT_COL, fontsize=9)
    ax2.barh(bottom5["Name"], bottom5["Percentage"], color="#f07b6e", height=0.55)
    ax2.set_title("Needs Attention", color=TEXT_COL, fontsize=12, fontweight="bold")
    ax2.set_xlim(0, 110)
    ax2.tick_params(colors=TEXT_COL)
    for spine in ax2.spines.values(): spine.set_visible(False)
    ax2.xaxis.grid(True, color=GRID_COL, linewidth=0.8)
    ax2.set_axisbelow(True)
    for i, v in enumerate(bottom5["Percentage"]):
        ax2.text(v+1, i, f"{v:.1f}%", va="center", color=TEXT_COL, fontsize=9)
    fig.tight_layout(pad=2)
    return fig_to_base64(fig)

def chart_scatter(df):
    fig, ax = plt.subplots(figsize=(7, 4), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)
    sc = ax.scatter(df["Attendance"], df["Percentage"],
                    c=df["Percentage"], cmap="RdYlGn",
                    s=90, edgecolors=DARK_BG, linewidths=0.8, zorder=3)
    m, b = np.polyfit(df["Attendance"], df["Percentage"], 1)
    xs = np.linspace(df["Attendance"].min(), df["Attendance"].max(), 100)
    ax.plot(xs, m*xs+b, color="#6c8ef5", linestyle="--",
            linewidth=1.5, label="Trend line", zorder=2)
    corr = np.corrcoef(df["Attendance"], df["Percentage"])[0,1]
    ax.text(0.04, 0.90, f"Correlation: {corr:.2f}",
            transform=ax.transAxes, fontsize=10, color=TEXT_COL,
            bbox=dict(facecolor=CARD_BG, edgecolor="#3a4060", boxstyle="round,pad=0.4"))
    ax.set_title("Attendance vs Performance", color=TEXT_COL, fontsize=13, fontweight="bold", pad=14)
    ax.set_xlabel("Attendance (%)", color=TEXT_COL)
    ax.set_ylabel("Percentage (%)", color=TEXT_COL)
    ax.tick_params(colors=TEXT_COL)
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.yaxis.grid(True, color=GRID_COL, linewidth=0.8, zorder=0)
    ax.xaxis.grid(True, color=GRID_COL, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    legend = ax.legend(facecolor=CARD_BG, labelcolor=TEXT_COL, fontsize=9)
    cbar = plt.colorbar(sc, ax=ax)
    cbar.ax.yaxis.set_tick_params(color=TEXT_COL)
    plt.setp(cbar.ax.yaxis.get_ticklabels(), color=TEXT_COL)
    return fig_to_base64(fig)

def chart_boxplot(df):
    data   = [df[s].to_numpy() for s in SUBJECTS]
    colors = ["#6c8ef5","#5ddbb8","#f7c948","#f07b6e","#b07ef5"]
    fig, ax = plt.subplots(figsize=(7, 4), facecolor=DARK_BG)
    ax.set_facecolor(DARK_BG)
    bp = ax.boxplot(data, patch_artist=True, notch=False,
                    medianprops=dict(color="#1e2130", linewidth=2),
                    whiskerprops=dict(color=TEXT_COL),
                    capprops=dict(color=TEXT_COL),
                    flierprops=dict(marker="o", color=TEXT_COL, alpha=0.5))
    for patch, c in zip(bp["boxes"], colors): patch.set_facecolor(c)
    ax.set_xticklabels(SUBJECTS, color=TEXT_COL)
    ax.axhline(40, color="#ff6b6b", linestyle="--", linewidth=1.2, label="Pass mark")
    ax.set_title("Score Distribution per Subject", color=TEXT_COL, fontsize=13, fontweight="bold", pad=14)
    ax.set_ylabel("Marks", color=TEXT_COL)
    ax.tick_params(colors=TEXT_COL)
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.yaxis.grid(True, color=GRID_COL, linewidth=0.8, zorder=0)
    ax.set_axisbelow(True)
    legend = ax.legend(facecolor=CARD_BG, labelcolor=TEXT_COL, fontsize=9)
    return fig_to_base64(fig)

# ── 6. Build HTML Dashboard ───────────────────────────────────
def build_html(df, stats):
    print("  Generating charts...")
    img_avg     = chart_subject_averages(df)
    img_pie     = chart_grade_pie(df)
    img_topbot  = chart_top_bottom(df)
    img_scatter = chart_scatter(df)
    img_box     = chart_boxplot(df)
    print("  ✔  All 5 charts done")

    passed  = int((df["Status"] == "Pass").sum())
    failed  = int((df["Status"] == "Fail").sum())
    avg_pct = round(float(df["Percentage"].mean()), 1)
    top_std = df.loc[df["Percentage"].idxmax(), "Name"]
    top_pct = round(float(df["Percentage"].max()), 1)

    # ── Student table rows ─────────────────────────────────────
    def grade_color(g):
        return {"A+":"#5ddbb8","A":"#6c8ef5","B":"#f7c948",
                "C":"#f0a86e","D":"#f07b6e","F":"#ff6b6b"}.get(g,"#aaa")

    def status_badge(s):
        c = "#5ddbb8" if s=="Pass" else "#ff6b6b"
        bg = "#1a3a30" if s=="Pass" else "#3a1a1a"
        return f'<span style="background:{bg};color:{c};padding:2px 10px;border-radius:20px;font-size:12px;font-weight:600">{s}</span>'

    rows = ""
    for _, r in df.sort_values("Percentage", ascending=False).iterrows():
        gc = grade_color(r["Grade"])
        rows += f"""
        <tr>
          <td>{r['StudentID']}</td>
          <td style="font-weight:600">{r['Name']}</td>
          <td>{r['Math']}</td><td>{r['Science']}</td>
          <td>{r['English']}</td><td>{r['History']}</td>
          <td>{r['Computer']}</td>
          <td>{r['Total']}</td>
          <td><b>{r['Percentage']}%</b></td>
          <td style="color:{gc};font-weight:700">{r['Grade']}</td>
          <td>{r['Attendance']}%</td>
          <td>{status_badge(r['Status'])}</td>
        </tr>"""

    # ── Stats table rows ───────────────────────────────────────
    stat_rows = ""
    for sub in SUBJECTS:
        s = stats[sub]
        stat_rows += f"""
        <tr>
          <td style="font-weight:600">{sub}</td>
          <td>{s['mean']}</td><td>{s['median']}</td>
          <td>{s['std']}</td><td>{s['max']}</td><td>{s['min']}</td>
        </tr>"""

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Student Performance Analyzer</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:#141824; color:#e0e4f0; font-family:'Segoe UI',sans-serif; }}

  /* NAV */
  nav {{ background:#1a1f2e; padding:18px 40px; display:flex;
         align-items:center; gap:16px;
         border-bottom:2px solid #6c8ef5; position:sticky; top:0; z-index:99; }}
  nav .logo {{ font-size:20px; font-weight:800; color:#6c8ef5; letter-spacing:1px; }}
  nav .sub  {{ font-size:13px; color:#8891b0; }}

  /* LAYOUT */
  .container {{ max-width:1300px; margin:0 auto; padding:32px 24px; }}
  h2 {{ font-size:18px; font-weight:700; color:#b0badd;
        margin:40px 0 18px; letter-spacing:.5px;
        padding-left:12px; border-left:3px solid #6c8ef5; }}

  /* STAT CARDS */
  .stat-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:16px; }}
  .stat-card {{ background:#1e2436; border-radius:14px; padding:22px 24px;
                border:1px solid #2a3050; text-align:center; }}
  .stat-card .val {{ font-size:36px; font-weight:800; }}
  .stat-card .lbl {{ font-size:13px; color:#8891b0; margin-top:6px; }}
  .c-blue  {{ color:#6c8ef5; }}
  .c-green {{ color:#5ddbb8; }}
  .c-red   {{ color:#f07b6e; }}
  .c-yell  {{ color:#f7c948; }}

  /* CHART GRID */
  .chart-grid-2 {{ display:grid; grid-template-columns:1fr 1fr; gap:20px; }}
  .chart-grid-1 {{ display:grid; grid-template-columns:1fr; gap:20px; }}
  .chart-card {{ background:#1e2436; border-radius:14px; padding:20px;
                 border:1px solid #2a3050; }}
  .chart-card img {{ width:100%; border-radius:8px; }}

  /* TABLE */
  .table-wrap {{ overflow-x:auto; border-radius:14px;
                 border:1px solid #2a3050; }}
  table {{ width:100%; border-collapse:collapse; background:#1e2436; }}
  thead tr {{ background:#252d45; }}
  th {{ padding:12px 14px; font-size:12px; color:#8891b0;
        text-transform:uppercase; letter-spacing:.6px;
        font-weight:600; text-align:center; }}
  td {{ padding:11px 14px; font-size:13px; text-align:center;
        border-top:1px solid #252d45; color:#d0d8f0; }}
  tr:hover td {{ background:#232843; }}
  tr:nth-child(even) td {{ background:#1a2035; }}
  tr:nth-child(even):hover td {{ background:#232843; }}

  /* FOOTER */
  footer {{ text-align:center; padding:32px; color:#3a4060; font-size:12px; }}
</style>
</head>
<body>

<nav>
  <div>
    <div class="logo">📊 Student Performance Analyzer</div>
    <div class="sub">Academic Report Dashboard &nbsp;|&nbsp; Python · NumPy · Pandas · Matplotlib</div>
  </div>
</nav>

<div class="container">

  <!-- STAT CARDS -->
  <h2>Class Summary</h2>
  <div class="stat-grid">
    <div class="stat-card">
      <div class="val c-blue">{len(df)}</div>
      <div class="lbl">Total Students</div>
    </div>
    <div class="stat-card">
      <div class="val c-green">{passed}</div>
      <div class="lbl">Passed</div>
    </div>
    <div class="stat-card">
      <div class="val c-red">{failed}</div>
      <div class="lbl">Failed</div>
    </div>
    <div class="stat-card">
      <div class="val c-yell">{avg_pct}%</div>
      <div class="lbl">Class Average</div>
    </div>
    <div class="stat-card">
      <div class="val c-green" style="font-size:22px;padding-top:6px">{top_std}</div>
      <div class="lbl">Top Scorer &nbsp;·&nbsp; {top_pct}%</div>
    </div>
  </div>

  <!-- CHARTS ROW 1 -->
  <h2>Subject Performance</h2>
  <div class="chart-grid-2">
    <div class="chart-card"><img src="data:image/png;base64,{img_avg}" alt="Subject Averages"></div>
    <div class="chart-card"><img src="data:image/png;base64,{img_pie}" alt="Grade Distribution"></div>
  </div>

  <!-- CHARTS ROW 2 -->
  <h2>Student Rankings</h2>
  <div class="chart-grid-1">
    <div class="chart-card"><img src="data:image/png;base64,{img_topbot}" alt="Top Bottom Students"></div>
  </div>

  <!-- CHARTS ROW 3 -->
  <h2>Analytics</h2>
  <div class="chart-grid-2">
    <div class="chart-card"><img src="data:image/png;base64,{img_scatter}" alt="Attendance vs Performance"></div>
    <div class="chart-card"><img src="data:image/png;base64,{img_box}" alt="Score Distribution"></div>
  </div>

  <!-- SUBJECT STATS TABLE -->
  <h2>Subject-wise Statistics (NumPy)</h2>
  <div class="table-wrap">
    <table>
      <thead><tr>
        <th>Subject</th><th>Mean</th><th>Median</th>
        <th>Std Dev</th><th>Max</th><th>Min</th>
      </tr></thead>
      <tbody>{stat_rows}</tbody>
    </table>
  </div>

  <!-- STUDENT TABLE -->
  <h2>All Students — Detailed Records</h2>
  <div class="table-wrap">
    <table>
      <thead><tr>
        <th>ID</th><th>Name</th><th>Math</th><th>Science</th>
        <th>English</th><th>History</th><th>Computer</th>
        <th>Total</th><th>Percentage</th><th>Grade</th>
        <th>Attendance</th><th>Status</th>
      </tr></thead>
      <tbody>{rows}</tbody>
    </table>
  </div>

</div>
<footer>Student Performance Analyzer &nbsp;·&nbsp; Built with Python · NumPy · Pandas · Matplotlib</footer>
</body>
</html>"""

    os.makedirs("reports", exist_ok=True)
    path = os.path.abspath("reports/dashboard.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path

# ── Main ──────────────────────────────────────────────────────
def main():
    print("\n" + "="*50)
    print("   STUDENT PERFORMANCE ANALYZER")
    print("="*50)
    df    = load_data()
    df    = preprocess(df)
    stats = compute_statistics(df)
    print("✔  Statistics computed")
    path  = build_html(df, stats)
    print(f"\n✅  Dashboard ready!")
    print(f"   Opening in browser: {path}\n")
    webbrowser.open(f"file:///{path}")

if __name__ == "__main__":
    main()
