"""
app.py — Psyche Agent Web Interface
Streamlit UI for the Microsoft Agents League Hackathon demo
"""

import streamlit as st
from state_engine import CognitiveState, ReasoningTrace
from orchestrator import PsycheOrchestrator

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Psyche Agent",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@700&display=swap');

html, body, [class*="css"] {
    background-color: #07070f;
    color: #e0e0e0;
}
.stApp { background-color: #07070f; }

.hero-title {
    font-family: 'Orbitron', monospace;
    font-size: 2.8rem;
    font-weight: 700;
    color: #00f5ff;
    text-align: center;
    letter-spacing: 0.1em;
    text-shadow: 0 0 30px #00f5ff66;
    margin-bottom: 0.2rem;
}
.hero-sub {
    font-family: 'Share Tech Mono', monospace;
    color: #444;
    text-align: center;
    font-size: 0.85rem;
    letter-spacing: 0.2em;
    margin-bottom: 2rem;
}

.state-card {
    border-radius: 6px;
    padding: 1rem 1.2rem;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.82rem;
    line-height: 1.6;
    min-height: 160px;
    margin-top: 0.5rem;
    white-space: pre-wrap;
    overflow-y: auto;
    max-height: 420px;
}
.adhd-card      { background: #1a1500; border: 1px solid #FFD70066; color: #FFD700; }
.anxiety-card   { background: #1a0000; border: 1px solid #FF444466; color: #FF8888; }
.depression-card{ background: #000d1a; border: 1px solid #4488FF66; color: #88AAFF; }

.state-label {
    font-family: 'Orbitron', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.15em;
    margin-bottom: 0.3rem;
}
.adhd-label       { color: #FFD700; }
.anxiety-label    { color: #FF4444; }
.depression-label { color: #4488FF; }

.synthesis-box {
    background: #0a0f15;
    border: 1px solid #00f5ff44;
    border-radius: 6px;
    padding: 1.5rem 2rem;
    font-size: 0.9rem;
    line-height: 1.7;
    margin-top: 1rem;
    white-space: pre-wrap;
}

.metric-box {
    background: #0d0d17;
    border: 1px solid #ffffff11;
    border-radius: 6px;
    text-align: center;
    padding: 0.8rem;
}
.metric-val   { font-family: 'Orbitron', monospace; font-size: 1.6rem; color: #00f5ff; }
.metric-label { font-size: 0.7rem; color: #555; letter-spacing: 0.1em; margin-top: 0.2rem; }

.loop-badge {
    display: inline-block;
    background: #ffffff08;
    border: 1px solid #ffffff22;
    border-radius: 4px;
    padding: 0.15rem 0.5rem;
    font-size: 0.7rem;
    color: #666;
    font-family: 'Share Tech Mono', monospace;
    margin-bottom: 0.4rem;
}
</style>
""", unsafe_allow_html=True)


# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">🧠 PSYCHE AGENT</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-sub">PSYCHOLOGICAL STATE-DRIVEN MULTI-STEP REASONING '
    '· MICROSOFT AGENTS LEAGUE 2026</div>',
    unsafe_allow_html=True
)
st.divider()

# ── Input area ─────────────────────────────────────────────────────────────────
problem = st.text_area(
    "Problem / Question",
    placeholder=(
        "e.g.  How can a generative AI agent balance creativity with factual accuracy "
        "without losing coherence in multi-turn reasoning?"
    ),
    height=90,
    label_visibility="collapsed"
)

col_l, col_btn, col_r = st.columns([2, 3, 2])
with col_btn:
    run = st.button("⚡ ACTIVATE PSYCHE", use_container_width=True, type="primary")

st.divider()

# ── Placeholder columns ────────────────────────────────────────────────────────
col_adhd, col_anxiety, col_depression = st.columns(3)

with col_adhd:
    st.markdown('<div class="state-label adhd-label">🔥 ADHD MODE</div>', unsafe_allow_html=True)
    st.markdown('<div class="state-label" style="color:#444;font-size:0.65rem">Divergent Exploration · temp 0.95</div>', unsafe_allow_html=True)
    adhd_ph = st.empty()
    adhd_ph.markdown('<div class="state-card adhd-card">Awaiting activation...</div>', unsafe_allow_html=True)

with col_anxiety:
    st.markdown('<div class="state-label anxiety-label">⚠️ ANXIETY MODE</div>', unsafe_allow_html=True)
    st.markdown('<div class="state-label" style="color:#444;font-size:0.65rem">Risk Analysis · temp 0.25</div>', unsafe_allow_html=True)
    anxiety_ph = st.empty()
    anxiety_ph.markdown('<div class="state-card anxiety-card">Awaiting activation...</div>', unsafe_allow_html=True)

with col_depression:
    st.markdown('<div class="state-label depression-label">🌑 DEPRESSION MODE</div>', unsafe_allow_html=True)
    st.markdown('<div class="state-label" style="color:#444;font-size:0.65rem">Reality Grounding · temp 0.15</div>', unsafe_allow_html=True)
    depression_ph = st.empty()
    depression_ph.markdown('<div class="state-card depression-card">Awaiting activation...</div>', unsafe_allow_html=True)

st.divider()

synthesis_header = st.empty()
synthesis_ph     = st.empty()
metrics_ph       = st.empty()


# ── Run logic ──────────────────────────────────────────────────────────────────
if run and problem.strip():

    # Track latest output per state for live UI updates
    latest = {
        CognitiveState.ADHD:       "",
        CognitiveState.ANXIETY:    "",
        CognitiveState.DEPRESSION: "",
    }

    def on_state_change(state, loop):
        if state == CognitiveState.ADHD:
            adhd_ph.markdown(
                f'<div class="loop-badge">LOOP {loop}</div>'
                f'<div class="state-card adhd-card">Reasoning in hyperfocus mode...</div>',
                unsafe_allow_html=True
            )
        elif state == CognitiveState.ANXIETY:
            anxiety_ph.markdown(
                f'<div class="loop-badge">LOOP {loop}</div>'
                f'<div class="state-card anxiety-card">Stress-testing solutions...</div>',
                unsafe_allow_html=True
            )
        elif state == CognitiveState.DEPRESSION:
            depression_ph.markdown(
                f'<div class="loop-badge">LOOP {loop}</div>'
                f'<div class="state-card depression-card">Grounding in reality...</div>',
                unsafe_allow_html=True
            )
        elif state is None:
            synthesis_header.markdown("### 🎯 Final Synthesis")
            synthesis_ph.markdown(
                '<div class="synthesis-box">Synthesizing all cognitive states...</div>',
                unsafe_allow_html=True
            )

    orchestrator = PsycheOrchestrator(on_state_change=on_state_change)

    with st.spinner("Psyche is reasoning through all cognitive states..."):
        try:
            trace = orchestrator.reason(problem.strip())
        except Exception as e:
            st.error(f"Error: {e}\n\nCheck your .env — AZURE_ENDPOINT and AZURE_API_KEY must be set.")
            st.stop()

    # ── Populate state outputs from trace ──────────────────────────────────────
    last_per_state = {}
    for step in trace.steps:
        last_per_state[step.state] = step

    if CognitiveState.ADHD in last_per_state:
        s = last_per_state[CognitiveState.ADHD]
        adhd_ph.markdown(
            f'<div class="loop-badge">LOOP {s.loop} · QUALITY {s.quality_score:.2f}</div>'
            f'<div class="state-card adhd-card">{s.output}</div>',
            unsafe_allow_html=True
        )

    if CognitiveState.ANXIETY in last_per_state:
        s = last_per_state[CognitiveState.ANXIETY]
        anxiety_ph.markdown(
            f'<div class="loop-badge">LOOP {s.loop} · QUALITY {s.quality_score:.2f}</div>'
            f'<div class="state-card anxiety-card">{s.output}</div>',
            unsafe_allow_html=True
        )

    if CognitiveState.DEPRESSION in last_per_state:
        s = last_per_state[CognitiveState.DEPRESSION]
        depression_ph.markdown(
            f'<div class="loop-badge">LOOP {s.loop} · QUALITY {s.quality_score:.2f}</div>'
            f'<div class="state-card depression-card">{s.output}</div>',
            unsafe_allow_html=True
        )

    # ── Synthesis ──────────────────────────────────────────────────────────────
    synthesis_header.markdown("### 🎯 Final Synthesis")
    synthesis_ph.markdown(
        f'<div class="synthesis-box">{trace.final_synthesis}</div>',
        unsafe_allow_html=True
    )

    # ── Metrics ────────────────────────────────────────────────────────────────
    m1, m2, m3, m4 = metrics_ph.columns(4)
    m1.markdown(
        f'<div class="metric-box"><div class="metric-val">{trace.total_loops}</div>'
        f'<div class="metric-label">REASONING LOOPS</div></div>',
        unsafe_allow_html=True
    )
    m2.markdown(
        f'<div class="metric-box"><div class="metric-val">{trace.final_quality:.2f}</div>'
        f'<div class="metric-label">QUALITY SCORE</div></div>',
        unsafe_allow_html=True
    )
    m3.markdown(
        f'<div class="metric-box"><div class="metric-val">{len(trace.steps)}</div>'
        f'<div class="metric-label">TOTAL STEPS</div></div>',
        unsafe_allow_html=True
    )
    m4.markdown(
        f'<div class="metric-box"><div class="metric-val">3</div>'
        f'<div class="metric-label">COGNITIVE STATES</div></div>',
        unsafe_allow_html=True
    )

elif run and not problem.strip():
    st.warning("Enter a problem first.")
