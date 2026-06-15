"""
state_engine.py — Psyche Agent's Cognitive State Machine

The core innovation: three psychological states with defined transitions,
each producing qualitatively different reasoning outputs.
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import List


class CognitiveState(Enum):
    ADHD       = "ADHD"
    ANXIETY    = "ANXIETY"
    DEPRESSION = "DEPRESSION"


# Sequential transition: ADHD → ANXIETY → DEPRESSION → (loop back if quality low)
STATE_TRANSITIONS = {
    CognitiveState.ADHD:       CognitiveState.ANXIETY,
    CognitiveState.ANXIETY:    CognitiveState.DEPRESSION,
    CognitiveState.DEPRESSION: CognitiveState.ADHD,
}

STATE_DESCRIPTIONS = {
    CognitiveState.ADHD:       "🔥 Hyperfocus Mode — Divergent Exploration",
    CognitiveState.ANXIETY:    "⚠️  Vigilance Mode — Risk Analysis",
    CognitiveState.DEPRESSION: "🌑 Grounding Mode — Reality Check",
}

STATE_COLORS = {
    CognitiveState.ADHD:       "#FFD700",
    CognitiveState.ANXIETY:    "#FF4444",
    CognitiveState.DEPRESSION: "#4488FF",
}


@dataclass
class ReasoningStep:
    state:         CognitiveState
    input_context: str
    output:        str
    quality_score: float
    loop:          int


@dataclass
class ReasoningTrace:
    problem:        str
    steps:          List[ReasoningStep] = field(default_factory=list)
    final_synthesis: str = ""
    total_loops:    int  = 0
    final_quality:  float = 0.0


class StateEngine:
    def __init__(self):
        self.current_state = CognitiveState.ADHD
        self.loop_count    = 0

    def transition(self) -> CognitiveState:
        self.current_state = STATE_TRANSITIONS[self.current_state]
        return self.current_state

    def reset_to_adhd(self):
        self.current_state = CognitiveState.ADHD
        self.loop_count += 1

    def score_output(self, output: str, state: CognitiveState) -> float:
        """
        Heuristic quality scorer — no extra API call needed.
        Checks length + state-specific content markers.
        """
        if not output or len(output.strip()) < 50:
            return 0.0

        score = 0.0
        length = len(output.strip())

        # Length scoring — longer means more reasoning depth
        if length > 100:  score += 0.20
        if length > 300:  score += 0.15
        if length > 600:  score += 0.10

        lower = output.lower()

        if state == CognitiveState.ADHD:
            markers = [
                "1.", "2.", "3.", "approach", "idea", "solution",
                "what if", "consider", "imagine", "alternative",
                "novel", "unconventional", "could", "perhaps"
            ]
        elif state == CognitiveState.ANXIETY:
            markers = [
                "risk", "fail", "edge case", "problem", "issue",
                "concern", "what if", "could go wrong", "vulnerability",
                "limitation", "assumption", "danger", "critical", "however"
            ]
        else:  # DEPRESSION
            markers = [
                "realistic", "actually", "viable", "concrete", "only",
                "constraint", "minimum", "feasible", "genuinely", "proven",
                "specifically", "measurable", "evidence", "verifiable"
            ]

        matches = sum(1 for m in markers if m in lower)
        score += min(0.55, matches * 0.07)

        return min(1.0, score)
