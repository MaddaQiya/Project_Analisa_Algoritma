import streamlit as st
import numpy as np
import pandas as pd
import time
import altair as alt

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Simulator Optimasi APBN",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
    color: #e2e8f0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1e293b 0%, #0f172a 100%);
    border-right: 1px solid #334155;
}
section[data-testid="stSidebar"] * {
    color: #cbd5e1 !important;
}

/* Hero banner */
.hero-banner {
    background: linear-gradient(135deg, #1e3a5f 0%, #1a4731 100%);
    border: 1px solid #2563eb33;
    border-radius: 16px;
    padding: 32px 40px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -10%;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, #2563eb15 0%, transparent 70%);
    border-radius: 50%;
}
.hero-title {
    font-size: 2rem;
    font-weight: 800;
    color: #f8fafc;
    margin: 0 0 8px 0;
    letter-spacing: -0.5px;
}
.hero-subtitle {
    font-size: 1rem;
    color: #94a3b8;
    margin: 0;
}
.hero-badge {
    display: inline-block;
    background: #2563eb22;
    border: 1px solid #3b82f655;
    color: #60a5fa;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    margin-bottom: 12px;
    text-transform: uppercase;
}

/* Step cards */
.step-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 12px;
}
.step-number {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    background: #2563eb;
    color: white;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 700;
    margin-right: 10px;
}
.step-title {
    font-weight: 700;
    color: #f1f5f9;
    font-size: 0.95rem;
}
.step-desc {
    color: #94a3b8;
    font-size: 0.875rem;
    margin-top: 8px;
    line-height: 1.6;
}

/* Matrix cell highlight */
.highlight-cell {
    background-color: #16a34a !important;
    color: white !important;
    font-weight: 700;
}

/* Metric cards */
[data-testid="metric-container"] {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 16px 20px;
}
[data-testid="metric-container"] label {
    color: #94a3b8 !important;
    font-size: 0.8rem !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #f8fafc !important;
    font-size: 1.8rem !important;
    font-weight: 800 !important;
}

/* Section headers */
.section-header {
    font-size: 1.1rem;
    font-weight: 700;
    color: #f1f5f9;
    margin: 24px 0 12px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-line {
    flex: 1;
    height: 1px;
    background: #334155;
}

/* Result table */
.dataframe {
    background: #1e293b !important;
    border-radius: 10px !important;
}
thead tr th {
    background: #0f172a !important;
    color: #94a3b8 !important;
    font-size: 0.78rem !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    border-bottom: 1px solid #334155 !important;
}
tbody tr td {
    color: #e2e8f0 !important;
    border-bottom: 1px solid #1e293b !important;
}
tbody tr:hover td {
    background: #0f172a55 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #2563eb, #1d4ed8);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    font-size: 1rem;
    padding: 12px 32px;
    width: 100%;
    transition: all 0.2s;
    letter-spacing: 0.3px;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #3b82f6, #2563eb);
    transform: translateY(-1px);
    box-shadow: 0 8px 25px #2563eb44;
}

/* Slider */
.stSlider [data-baseweb="slider"] {
    accent-color: #2563eb;
}

/* Expander */
.streamlit-expanderHeader {
    background: #1e293b !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
    color: #cbd5e1 !important;
    font-weight: 600 !important;
}
.streamlit-expanderContent {
    background: #0f172a !important;
    border: 1px solid #334155 !important;
    border-top: none !important;
}

/* Progress / animation */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #2563eb, #16a34a) !important;
}

/* Info / success / warning boxes */
.stSuccess {
    background: #14532d22 !important;
    border: 1px solid #16a34a55 !important;
    border-radius: 10px !important;
    color: #4ade80 !important;
}
.stInfo {
    background: #1e3a5f22 !important;
    border: 1px solid #2563eb55 !important;
    border-radius: 10px !important;
    color: #60a5fa !important;
}

/* Mono font for matrix */
.matrix-font {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
}
</style>
""", unsafe_allow_html=True)

# ── Dataset ───────────────────────────────────────────────────────────────────
kementerian = [
    {"nama": "Badan Gizi Nasional",                    "cost": 217.8, "value": 240},
    {"nama": "Kementerian Pertahanan",                 "cost": 167.4, "value": 134},
    {"nama": "Polri",                                  "cost": 109.6, "value":  98},
    {"nama": "Kementerian Kesehatan",                  "cost": 104.3, "value": 125},
    {"nama": "Kementerian Sosial",                     "cost":  76.0, "value":  95},
    {"nama": "Kementerian Agama",                      "cost":  75.2, "value":  67},
    {"nama": "Kementerian Pekerjaan Umum",             "cost":  70.8, "value":  81},
    {"nama": "Kementerian Dikti, Sains, & Teknologi",  "cost":  65.8, "value":  79},
    {"nama": "Kementerian Keuangan",                   "cost":  47.1, "value":  47},
    {"nama": "Kementerian Pendidikan Dasar & Menengah","cost":  33.6, "value":  42},
]

SCALE = 10  # multiplier to convert floats → ints

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 12px 0 20px;'>
        <div style='font-size:2.5rem;'>🏛️</div>
        <div style='font-weight:800; font-size:1.1rem; color:#f1f5f9;'>APBN Optimizer</div>
        <div style='font-size:0.75rem; color:#64748b;'>Dynamic Programming · 0/1 Knapsack</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**⚙️ Parameter Simulasi**")

    budget = st.slider(
        "💰 Maksimal Anggaran APBN (Triliun Rp)",
        min_value=100, max_value=1000,
        value=500, step=10,
        help="Total anggaran yang tersedia untuk dialokasikan"
    )

    speed = st.slider(
        "⚡ Kecepatan Animasi (detik/langkah)",
        min_value=0.00, max_value=0.20,
        value=0.02, step=0.01,
        format="%.2f",
        help="Delay antar iterasi saat animasi matriks berjalan"
    )

    show_matrix_anim = st.checkbox("🎬 Tampilkan Animasi Matriks", value=True)

    st.markdown("---")
    st.markdown("**📊 Dataset Kementerian**")
    df_sidebar = pd.DataFrame(kementerian)[["nama","cost","value"]]
    df_sidebar.columns = ["Kementerian","Biaya (T)","Value"]
    st.dataframe(df_sidebar, hide_index=True, use_container_width=True)

    st.markdown("---")
    st.caption("Dibuat untuk keperluan edukasi Algoritma Optimasi")

# ── Hero Banner ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <div class="hero-badge">🎓 Algoritma · Dynamic Programming</div>
    <div class="hero-title">🏛️ Simulator Optimasi APBN</div>
    <div class="hero-subtitle">
        Mengoptimalkan alokasi anggaran kementerian menggunakan pendekatan <strong>0/1 Knapsack Problem</strong>
        dengan metode <strong>Bottom-Up Dynamic Programming</strong>.
        Dapatkan manfaat maksimal dalam batasan anggaran yang ditentukan.
    </div>
</div>
""", unsafe_allow_html=True)

# ── Explanation Steps ─────────────────────────────────────────────────────────
with st.expander("📖 Penjelasan Langkah Algoritma", expanded=False):
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="step-card">
            <span class="step-number">1</span><span class="step-title">Scaling (Penskalaan)</span>
            <div class="step-desc">
                Karena biaya kementerian berupa bilangan desimal (float), nilai <code>cost</code> dan <code>budget</code>
                dikalikan dengan <strong>SCALE = 10</strong> lalu dibulatkan menjadi integer.
                Ini memungkinkan nilai digunakan sebagai indeks array/matriks yang valid.
                <br><br>Contoh: 217.8T × 10 = <strong>2178</strong>
            </div>
        </div>
        <div class="step-card">
            <span class="step-number">2</span><span class="step-title">Inisialisasi Tabel DP</span>
            <div class="step-desc">
                Dibuat matriks NumPy berukuran <strong>(n+1) × (W+1)</strong>, di mana <em>n</em> = jumlah kementerian
                dan <em>W</em> = budget yang sudah diskalakan. Seluruh sel diisi dengan <strong>0</strong>
                sebagai nilai awal (basis kasus: 0 item atau 0 kapasitas).
            </div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="step-card">
            <span class="step-number">3</span><span class="step-title">Pengisian Nested Loop (Bottom-Up)</span>
            <div class="step-desc">
                Dua perulangan bersarang: iterasi setiap kementerian <em>i</em> dan setiap kapasitas <em>w</em>.
                Untuk setiap sel <code>dp[i][w]</code>:
                <ul style="margin:8px 0; padding-left:20px;">
                <li>Jika cost item ≤ w: pilih max antara <em>tidak ambil</em> vs <em>ambil item</em></li>
                <li>Jika cost item > w: nilai sama dengan baris sebelumnya</li>
                </ul>
                Formula: <code>dp[i][w] = max(dp[i-1][w], dp[i-1][w-c] + v)</code>
            </div>
        </div>
        <div class="step-card">
            <span class="step-number">4</span><span class="step-title">Backtracking (Pelacakan)</span>
            <div class="step-desc">
                Setelah tabel terisi, lakukan penelusuran mundur dari <code>dp[n][W]</code>.
                Jika <code>dp[i][w] ≠ dp[i-1][w]</code>, berarti item ke-<em>i</em> dipilih.
                Kurangi kapasitas dengan cost item tersebut, lanjutkan ke baris atas.
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── Run Button ────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
run_col, _ = st.columns([1, 2])
with run_col:
    run = st.button("🚀 Jalankan Optimasi", use_container_width=True)

st.markdown("---")

# ── Main Algorithm ────────────────────────────────────────────────────────────
if run:
    n = len(kementerian)
    costs_scaled = [round(k["cost"] * SCALE) for k in kementerian]
    values       = [k["value"] for k in kementerian]
    W            = round(budget * SCALE)

    # ── Step 1: Scaling Info ──────────────────────────────────────────────
    st.markdown("""
    <div class="section-header">
        <span>📐 Langkah 1 — Penskalaan Data</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    sc1, sc2, sc3 = st.columns(3)
    sc1.metric("SCALE Factor", f"×{SCALE}")
    sc2.metric("Budget Original", f"Rp {budget} T")
    sc3.metric("Budget Scaled", f"{W} unit")

    scale_data = pd.DataFrame({
        "Kementerian": [k["nama"] for k in kementerian],
        "Cost (T Rp)":  [k["cost"]  for k in kementerian],
        "Cost Scaled":  costs_scaled,
        "Value":         values,
    })
    with st.expander("🔢 Lihat tabel penskalaan"):
        st.dataframe(scale_data, hide_index=True, use_container_width=True)

    # ── Step 2: Initialize DP ─────────────────────────────────────────────
    st.markdown("""
    <div class="section-header" style="margin-top:24px;">
        <span>🗂️ Langkah 2 — Inisialisasi Matriks DP</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    dp = np.zeros((n + 1, W + 1), dtype=np.int64)

    st.info(f"📊 Matriks DP dibuat: **({n+1}) baris × ({W+1}) kolom** — seluruh sel diinisialisasi dengan 0")

    # ── Step 3: Fill DP with animation ───────────────────────────────────
    st.markdown("""
    <div class="section-header" style="margin-top:24px;">
        <span>⚙️ Langkah 3 — Pengisian Bottom-Up (Nested Loop)</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    progress_bar   = st.progress(0, text="Memulai komputasi…")
    status_text    = st.empty()
    matrix_holder  = st.empty()

    # Decide display columns (cap at 60 for readability)
    display_cols = min(W + 1, 61)
    col_step     = max(1, (W + 1) // display_cols)
    display_indices = list(range(0, W + 1, col_step))[:display_cols]

    total_steps = n * (W + 1)
    step_count  = 0

    # Animation: refresh every N columns to avoid too-frequent redraws
    REFRESH_EVERY = max(1, (W + 1) // 30)

    for i in range(1, n + 1):
        ci = costs_scaled[i - 1]
        vi = values[i - 1]
        for w in range(W + 1):
            if ci <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-ci] + vi)
            else:
                dp[i][w] = dp[i-1][w]

            step_count += 1

            # Update animation
            if show_matrix_anim and (w % REFRESH_EVERY == 0 or w == W):
                pct = step_count / total_steps
                progress_bar.progress(pct, text=f"Iterasi item {i}/{n} — kapasitas {w}/{W}")
                status_text.markdown(
                    f"🔄 **Item {i}** — *{kementerian[i-1]['nama']}*  |  "
                    f"Cost: {kementerian[i-1]['cost']} T  |  "
                    f"Value: {vi}  |  "
                    f"dp[{i}][{w}] = **{dp[i][w]}**"
                )

                # Build display dataframe (last few rows around current i)
                disp_rows  = list(range(max(0, i - 3), i + 1))
                row_labels = [f"i={r}" for r in disp_rows]
                matrix_display = pd.DataFrame(
                    dp[np.ix_(disp_rows, display_indices)],
                    index=row_labels,
                    columns=[str(d) for d in display_indices],
                )

                def highlight_current(s):
                    styles = []
                    for col in s.index:
                        col_idx = display_indices[list(s.index).index(col)]
                        if s.name == f"i={i}" and col_idx <= w:
                            styles.append("background-color:#16a34a44; color:#4ade80; font-weight:600;")
                        else:
                            styles.append("background-color:#0f172a; color:#94a3b8;")
                    return styles

                matrix_holder.dataframe(
                    matrix_display.style.apply(highlight_current, axis=1),
                    use_container_width=True,
                )
                if speed > 0:
                    time.sleep(speed)

    progress_bar.progress(1.0, text="✅ Komputasi selesai!")
    status_text.empty()

    # Show final matrix in expander
    with st.expander("🔍 Lihat Tabel DP Final (seluruh baris)", expanded=False):
        disp_final = pd.DataFrame(
            dp[:, display_indices],
            index=[f"i={r}" for r in range(n + 1)],
            columns=[str(d) for d in display_indices],
        )
        st.dataframe(
            disp_final.style.background_gradient(cmap="Blues", axis=None),
            use_container_width=True,
        )

    # ── Step 4: Backtracking ──────────────────────────────────────────────
    st.markdown("""
    <div class="section-header" style="margin-top:24px;">
        <span>🔍 Langkah 4 — Backtracking (Pelacakan Pilihan)</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    selected = []
    w = W
    backtrack_log = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            selected.append(i - 1)
            backtrack_log.append({
                "Step": f"i={i} → i={i-1}",
                "Kementerian": kementerian[i-1]["nama"],
                "dp[i][w]": int(dp[i][w]),
                "dp[i-1][w]": int(dp[i-1][w]),
                "Keputusan": "✅ DIPILIH",
                "Sisa Kapasitas": w - costs_scaled[i-1],
            })
            w -= costs_scaled[i-1]
        else:
            backtrack_log.append({
                "Step": f"i={i} → i={i-1}",
                "Kementerian": kementerian[i-1]["nama"],
                "dp[i][w]": int(dp[i][w]),
                "dp[i-1][w]": int(dp[i-1][w]),
                "Keputusan": "❌ Tidak dipilih",
                "Sisa Kapasitas": w,
            })

    with st.expander("🔎 Detail proses backtracking"):
        st.dataframe(pd.DataFrame(backtrack_log), hide_index=True, use_container_width=True)

    # ── Results ───────────────────────────────────────────────────────────
    st.markdown("""
    <div class="section-header" style="margin-top:28px;">
        <span>🏆 Hasil Optimasi</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    selected_items = [kementerian[idx] for idx in selected]
    total_value    = sum(k["value"] for k in selected_items)
    total_cost     = sum(k["cost"]   for k in selected_items)
    remaining      = budget - total_cost
    efficiency     = (total_value / total_cost * 100) if total_cost > 0 else 0

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("🎯 Total Manfaat (Value)",    f"{total_value}",      delta=f"dari {sum(values)} total")
    m2.metric("💰 Total Biaya Terpakai",     f"Rp {total_cost:.1f} T", delta=f"-{remaining:.1f} T sisa")
    m3.metric("📦 Kementerian Terpilih",     f"{len(selected_items)} dari {n}")
    m4.metric("📈 Efisiensi (Value/Cost)",   f"{efficiency:.1f}%")

    # Selected items table
    st.markdown("#### 📋 Daftar Kementerian Terpilih")
    df_selected = pd.DataFrame([{
        "No":              i + 1,
        "Kementerian":     k["nama"],
        "Biaya (T Rp)":    k["cost"],
        "Value":           k["value"],
        "Rasio V/C":       round(k["value"] / k["cost"], 3),
    } for i, k in enumerate(selected_items)])

    st.dataframe(df_selected, hide_index=True, use_container_width=True)

    # ── Chart ─────────────────────────────────────────────────────────────
    st.markdown("#### 📊 Perbandingan Value vs Biaya")

    chart_data = pd.DataFrame([
        {"Kementerian": k["nama"], "Metrik": "Value",      "Nilai": k["value"]}
        for k in selected_items
    ] + [
        {"Kementerian": k["nama"], "Metrik": "Biaya (T Rp)", "Nilai": k["cost"]}
        for k in selected_items
    ])

    # Shorten long names for chart
    chart_data["Label"] = chart_data["Kementerian"].str.replace(
        r"Kementerian |Badan |Nasional", "", regex=True
    ).str.strip().str[:25]

    chart = (
        alt.Chart(chart_data)
        .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
        .encode(
            x=alt.X("Label:N", sort=None,
                    axis=alt.Axis(labelAngle=-35, labelColor="#94a3b8", titleColor="#94a3b8",
                                  gridColor="#1e293b", labelLimit=200)),
            y=alt.Y("Nilai:Q",
                    axis=alt.Axis(labelColor="#94a3b8", titleColor="#94a3b8", gridColor="#334155")),
            color=alt.Color("Metrik:N",
                            scale=alt.Scale(domain=["Value", "Biaya (T Rp)"],
                                            range=["#22c55e", "#3b82f6"]),
                            legend=alt.Legend(labelColor="#94a3b8", titleColor="#94a3b8")),
            xOffset="Metrik:N",
            tooltip=["Kementerian:N", "Metrik:N", alt.Tooltip("Nilai:Q", format=".1f")],
        )
        .properties(height=360, background="transparent")
        .configure_view(strokeWidth=0, fill="transparent")
        .configure_axis(domainColor="#334155")
    )

    st.altair_chart(chart, use_container_width=True)

    # Comparison: selected vs not selected
    not_selected = [k for k in kementerian if k not in selected_items]
    if not_selected:
        st.markdown("#### ❌ Kementerian Tidak Terpilih (Melampaui Sisa Anggaran)")
        df_not = pd.DataFrame([{
            "Kementerian": k["nama"],
            "Biaya (T Rp)": k["cost"],
            "Value": k["value"],
            "Alasan": "Budget tidak cukup / tidak optimal"
        } for k in not_selected])
        st.dataframe(df_not, hide_index=True, use_container_width=True)

    # ── Optimal value annotation ──────────────────────────────────────────
    st.markdown(f"""
    <div style='background: linear-gradient(135deg, #14532d22, #15803d11);
                border: 1px solid #16a34a55; border-radius: 12px;
                padding: 20px 24px; margin-top: 24px; text-align: center;'>
        <div style='font-size:0.8rem; color:#4ade80; text-transform:uppercase;
                    letter-spacing:1px; margin-bottom:8px;'>🎯 Nilai Optimal DP</div>
        <div style='font-size:2.5rem; font-weight:800; color:#f0fdf4;'>
            dp[{n}][{W}] = <span style='color:#4ade80;'>{int(dp[n][W])}</span>
        </div>
        <div style='font-size:0.9rem; color:#86efac; margin-top:6px;'>
            Nilai manfaat maksimal yang dapat dicapai dalam anggaran Rp {budget} Triliun
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.success(
        f"✅ Optimasi selesai! Diperoleh **{len(selected_items)} kementerian** dengan total value "
        f"**{total_value}** menggunakan anggaran **Rp {total_cost:.1f} T** dari {budget} T yang tersedia."
    )

else:
    # Idle state
    st.markdown("""
    <div style='text-align:center; padding: 60px 20px; color: #475569;'>
        <div style='font-size: 4rem; margin-bottom: 16px;'>⚙️</div>
        <div style='font-size: 1.2rem; font-weight: 600; color: #64748b; margin-bottom: 8px;'>
            Atur parameter di sidebar, lalu klik <strong style="color:#3b82f6;">Jalankan Optimasi</strong>
        </div>
        <div style='font-size: 0.9rem; color: #475569;'>
            Algoritma akan mengisi tabel DP secara animasi dan menampilkan hasil optimal.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Preview dataset as cards
    st.markdown("""
    <div class="section-header">
        <span>📦 Preview Dataset Kementerian</span>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(2)
    for i, k in enumerate(kementerian):
        with cols[i % 2]:
            ratio = k["value"] / k["cost"]
            bar_w = min(100, int(ratio * 35))
            st.markdown(f"""
            <div style='background:#1e293b; border:1px solid #334155; border-radius:10px;
                        padding:14px 18px; margin-bottom:10px;'>
                <div style='font-weight:700; color:#f1f5f9; font-size:0.88rem;
                            margin-bottom:8px;'>{k["nama"]}</div>
                <div style='display:flex; justify-content:space-between; margin-bottom:6px;'>
                    <span style='color:#60a5fa; font-size:0.8rem;'>💰 Rp {k["cost"]} T</span>
                    <span style='color:#4ade80; font-size:0.8rem;'>🎯 Value: {k["value"]}</span>
                    <span style='color:#f59e0b; font-size:0.75rem;'>V/C: {ratio:.2f}</span>
                </div>
                <div style='background:#0f172a; border-radius:4px; height:4px; overflow:hidden;'>
                    <div style='background:linear-gradient(90deg,#3b82f6,#22c55e);
                                width:{bar_w}%; height:100%; border-radius:4px;'></div>
                </div>
            </div>
            """, unsafe_allow_html=True)
