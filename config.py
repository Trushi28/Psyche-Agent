import os
from dotenv import load_dotenv

load_dotenv()

# ── Backend selection ─────────────────────────────────────────────────────────
# Set BACKEND=ollama in .env to run locally with Ollama (no Azure needed)
# Set BACKEND=azure  in .env for the real Azure AI Foundry submission
BACKEND = os.getenv("BACKEND", "azure").lower()

# Azure AI Foundry Settings (used when BACKEND=azure)
AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT", "")
AZURE_API_KEY  = os.getenv("AZURE_API_KEY", "")
MODEL_NAME     = os.getenv("MODEL_NAME", "Phi-4")

# Ollama settings (used when BACKEND=ollama — for local testing)
OLLAMA_MODEL   = os.getenv("OLLAMA_MODEL", "qwen3:4b")

# Temperature per cognitive state — this IS the architecture
# ADHD: high chaos → divergent, creative, lateral
# ANXIETY: low chaos → precise, risk-focused, surgical
# DEPRESSION: very low → grounded, minimal, constrained
TEMPERATURE = {
    "ADHD":       0.95,
    "ANXIETY":    0.25,
    "DEPRESSION": 0.15,
    "SYNTHESIS":  0.40,
}

MAX_TOKENS = {
    "ADHD":       1024,
    "ANXIETY":    1024,
    "DEPRESSION": 768,
    "SYNTHESIS":  1024,
}

# Orchestration settings
QUALITY_THRESHOLD = 0.55   # minimum score to skip re-loop
MAX_LOOPS = 3               # hard cap on reasoning loops
