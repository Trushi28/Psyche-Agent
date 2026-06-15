"""
synthesizer.py — Thin wrapper for backwards compatibility.
Actual logic is in agents/synthesizer_agent.py
"""
from psyche.synthesizer_agent import SynthesizerAgent

class Synthesizer:
    def __init__(self):
        self._agent = SynthesizerAgent()

    def synthesize(self, problem, adhd_output, anxiety_output, depression_output):
        return self._agent.synthesize(problem, adhd_output, anxiety_output, depression_output)
