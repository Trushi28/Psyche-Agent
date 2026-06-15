# 🧠 Psyche Agent
### Psychological State-Driven Multi-Step Reasoning

> **Microsoft Agents League Hackathon 2026 — Reasoning Agents Track**  
> Built with Azure AI Foundry · Phi-4 · Python

---

## Architecture

![Psyche Agent Architecture](architecture.svg)

Three cognitive states process every problem **sequentially**, each transforming the output of the last. A quality gate scores the result — if it falls short, the loop runs again (max 3 cycles) with refined context before routing to the synthesizer.

---

## The Concept

Psyche Agent is not a conventional multi-agent system.

It is a reasoning engine that routes every problem through three distinct **psychological cognitive states**. Each state processes the same problem fundamentally differently — producing emergent insights that no single reasoning mode could reach alone.

> This is **not a mental health app.** This is cognitive architecture applied to AI reasoning.

Different psychological states don't just feel different — they **think** different. Psyche uses that as an architectural primitive.

| State | Temperature | Role | Superpower |
|-------|-------------|------|------------|
| 🔥 **ADHD** | 0.95 | Divergent Explorer | Makes unexpected lateral connections. Finds paths nobody considered. |
| ⚠️ **Anxiety** | 0.25 | Risk Analyst | Catches every failure mode, edge case, and hidden assumption. |
| 🌑 **Depression** | 0.15 | Reality Grounder | Strips optimism bias. Returns only what is genuinely viable. |

The **temperature cascade** (0.95 → 0.25 → 0.15) is itself architectural — it shifts the model from maximum divergence to maximum precision across the same base model.

---

## How the Loop Works

```
Problem
  ↓
ADHD Reasoner    (temp 0.95) → 3–5 divergent ideas
  ↓
Anxiety Reasoner (temp 0.25) → failure modes + edge cases per idea
  ↓
Depression Reasoner (temp 0.15) → strips assumptions, returns viable paths
  ↓
Quality Gate     (threshold: 0.55)
  ├─ below threshold → re-loop with refined context (max 3 cycles)
  └─ above threshold → Synthesizer
       ↓
    Final Answer (structured: solution, rationale, steps, risks, discards)
```

Each loop feeds the previous cycle's grounded output back as context for the ADHD agent — creating **iterative cognitive deepening**.

---

## Quickstart

### Option A — Local testing with Ollama

```bash
git clone https://github.com/your-username/psyche-agent
cd psyche-agent
pip install -r requirements.txt
cp .env.example .env
# .env already defaults to BACKEND=ollama, OLLAMA_MODEL=qwen3:4b
# Make sure Ollama is running: ollama serve

python test_local.py   # sanity check
streamlit run app.py   # web UI
```

### Option B — Azure AI Foundry (production)

```bash
# In .env:
# BACKEND=azure
# AZURE_ENDPOINT=https://your-project.eastus.inference.ml.azure.com/
# AZURE_API_KEY=your_key_here
# MODEL_NAME=Phi-4

streamlit run app.py
```

### CLI (either backend)

```bash
python main.py "How can a generative AI agent balance creativity with factual accuracy?"
```

---

## Setup: Azure AI Foundry

1. Go to [ai.azure.com](https://ai.azure.com)
2. Create a new project
3. **Models → Phi-4 → Deploy as Serverless API** (free tier, uses student credits)
4. Copy Endpoint + API Key from the deployment page
5. Paste into `.env` and set `BACKEND=azure`

---

## Project Structure

```
psyche-agent/
├── main.py                    ← CLI with rich terminal output
├── app.py                     ← Streamlit web UI
├── config.py                  ← Settings + backend switching
├── state_engine.py            ← Cognitive state machine + quality scorer
├── orchestrator.py            ← Reasoning loop + state transitions
├── synthesizer.py             ← Synthesis wrapper
├── test_local.py              ← Sanity check before demo
├── architecture.svg           ← Architecture diagram
├── agents/
│   ├── base_agent.py          ← Azure / Ollama dual backend
│   ├── adhd_agent.py          ← temp 0.95 — divergent
│   ├── anxiety_agent.py       ← temp 0.25 — risk analyst
│   ├── depression_agent.py    ← temp 0.15 — reality grounder
│   └── synthesizer_agent.py   ← temp 0.40 — final synthesis
└── requirements.txt
```

---

## What Makes This Different

Most multi-agent systems run specialists in **parallel** or a flat chain.

Psyche runs cognitive modes **sequentially with quality-gated feedback loops**. Each mode transforms the output of the previous one. The temperature cascade is deliberate: 0.95 for maximum divergence, down to 0.15 for maximum precision — using the same base model, tuned through system prompt and temperature alone.

The result is a reasoning trace that shows not just *what* the answer is, but *how a mind arrived there* — and which ideas didn't survive the full cognitive cycle.

---

## Built With

- [Azure AI Foundry](https://ai.azure.com) — Phi-4 model (production)
- [Ollama](https://ollama.com) — local inference (testing)
- `azure-ai-inference` — Azure AI Inference SDK
- `streamlit` — web interface
- `rich` — terminal output

---

*Built solo · Microsoft Agents League Hackathon 2026 · Reasoning Agents Track*  
*CMR Engineering College, Hyderabad · B.Tech Computer Science*
