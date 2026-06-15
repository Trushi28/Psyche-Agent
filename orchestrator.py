"""
orchestrator.py — Psyche's main reasoning loop

Controls state transitions, quality scoring, loop decisions,
and routes to the synthesizer when quality threshold is reached.
"""

from typing import Callable, Optional
from state_engine import (
    StateEngine, CognitiveState,
    ReasoningTrace, ReasoningStep
)
from psyche import ADHDAgent, AnxietyAgent, DepressionAgent, SynthesizerAgent
from config import QUALITY_THRESHOLD, MAX_LOOPS


class PsycheOrchestrator:
    def __init__(self, on_state_change: Optional[Callable] = None):
        self.engine          = StateEngine()
        self.adhd            = ADHDAgent()
        self.anxiety         = AnxietyAgent()
        self.depression      = DepressionAgent()
        self.synthesizer     = SynthesizerAgent()
        self.on_state_change = on_state_change

    def _notify(self, state: Optional[CognitiveState], loop: int):
        if self.on_state_change:
            self.on_state_change(state, loop)

    def reason(self, problem: str) -> ReasoningTrace:
        trace = ReasoningTrace(problem=problem)

        # Best outputs across loops — safety net if we hit MAX_LOOPS
        best: dict = {"adhd": "", "anxiety": "", "depression": "", "score": 0.0}
        loop_context = ""

        for loop in range(MAX_LOOPS):
            current_loop = loop + 1

            # ── ADHD ─────────────────────────────────────────────────────────
            self.engine.current_state = CognitiveState.ADHD
            self._notify(CognitiveState.ADHD, current_loop)

            adhd_out   = self.adhd.reason(problem, loop_context)
            adhd_score = self.engine.score_output(adhd_out, CognitiveState.ADHD)
            trace.steps.append(ReasoningStep(
                state=CognitiveState.ADHD, input_context=loop_context,
                output=adhd_out, quality_score=adhd_score, loop=current_loop
            ))

            # ── ANXIETY ──────────────────────────────────────────────────────
            self.engine.transition()
            self._notify(CognitiveState.ANXIETY, current_loop)

            anxiety_out   = self.anxiety.reason(problem, adhd_out)
            anxiety_score = self.engine.score_output(anxiety_out, CognitiveState.ANXIETY)
            trace.steps.append(ReasoningStep(
                state=CognitiveState.ANXIETY, input_context=adhd_out,
                output=anxiety_out, quality_score=anxiety_score, loop=current_loop
            ))

            # ── DEPRESSION ───────────────────────────────────────────────────
            self.engine.transition()
            self._notify(CognitiveState.DEPRESSION, current_loop)

            combined      = f"Creative ideas:\n{adhd_out}\n\nRisk analysis:\n{anxiety_out}"
            dep_out       = self.depression.reason(problem, combined)
            dep_score     = self.engine.score_output(dep_out, CognitiveState.DEPRESSION)
            trace.steps.append(ReasoningStep(
                state=CognitiveState.DEPRESSION, input_context=combined,
                output=dep_out, quality_score=dep_score, loop=current_loop
            ))

            # ── Quality gate ─────────────────────────────────────────────────
            avg = (adhd_score + anxiety_score + dep_score) / 3

            if avg > best["score"]:
                best.update(adhd=adhd_out, anxiety=anxiety_out,
                            depression=dep_out, score=avg)

            if avg >= QUALITY_THRESHOLD:
                trace.total_loops  = current_loop
                trace.final_quality = avg
                break

            # Below threshold — pass grounded output back as refined context
            loop_context = (
                f"Loop {current_loop} score: {avg:.2f} — insufficient.\n"
                f"Grounded output from last attempt:\n{dep_out}\n\n"
                f"Go deeper. Find what was missed."
            )
        else:
            # Hit MAX_LOOPS cap — use best collected across all loops
            trace.total_loops  = MAX_LOOPS
            trace.final_quality = best["score"]

        # ── Synthesis ─────────────────────────────────────────────────────────
        self._notify(None, trace.total_loops)
        trace.final_synthesis = self.synthesizer.synthesize(
            problem, best["adhd"], best["anxiety"], best["depression"]
        )

        return trace
