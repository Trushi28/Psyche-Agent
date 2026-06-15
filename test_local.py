"""
test_local.py — Quick sanity check before recording your demo.

Run this FIRST to make sure Ollama is responding correctly.
Usage: python test_local.py
"""

import os
os.environ.setdefault("BACKEND", "ollama")

import sys
sys.path.insert(0, ".")

def test_state_machine():
    from state_engine import StateEngine, CognitiveState
    engine = StateEngine()
    assert engine.current_state == CognitiveState.ADHD
    engine.transition()
    assert engine.current_state == CognitiveState.ANXIETY
    engine.transition()
    assert engine.current_state == CognitiveState.DEPRESSION
    
    score = engine.score_output(
        "1. Approach this problem with a novel idea. 2. Consider an alternative. 3. What if we imagine something different?",
        CognitiveState.ADHD
    )
    assert score > 0.4, f"Score too low: {score}"
    print(f"  State machine: OK (ADHD score={score:.2f})")


def test_ollama_connection():
    try:
        import ollama
        models = ollama.list()
        names = [m.get("name", m.get("model", "")) for m in models.get("models", [])]
        print(f"  Ollama connected: OK — models available: {names}")
        return names
    except Exception as e:
        print(f"  Ollama: FAILED — {e}")
        print("  Make sure Ollama is running: ollama serve")
        return []


def test_single_agent_call(model_name: str):
    from psyche.adhd_agent import ADHDAgent

    # Force ollama backend
    import config
    config.BACKEND = "ollama"
    config.OLLAMA_MODEL = model_name

    # Patch env for base_agent
    os.environ["BACKEND"]      = "ollama"
    os.environ["OLLAMA_MODEL"] = model_name

    agent = ADHDAgent()
    out   = agent.reason("How can I improve multi-step reasoning in an AI agent?")
    assert len(out.strip()) > 50, "Output too short"
    print(f"  ADHD agent call: OK ({len(out)} chars)")
    print(f"  Preview: {out[:120].replace(chr(10),' ')}...")


if __name__ == "__main__":
    print("\n=== Psyche Agent — Local Test ===\n")

    print("[1] State machine...")
    test_state_machine()

    print("\n[2] Ollama connection...")
    models = test_ollama_connection()

    if models:
        model = next(
            (m for m in models if "qwen" in m.lower() or "phi" in m.lower()),
            models[0]
        )
        print(f"\n[3] Single agent call with '{model}'...")
        try:
            test_single_agent_call(model)
            print("\n✅ All checks passed. Run: streamlit run app.py")
        except Exception as e:
            print(f"\n  Agent call: FAILED — {e}")
    else:
        print("\n⚠️  Ollama not running. Start it with: ollama serve")
        print("   Then pull a model: ollama pull qwen3:4b")
        print("\n   State machine tests passed — logic is correct.")
