"""
synthesizer_agent.py — Synthesis layer using same dual-backend pattern
"""

from .base_agent import BaseAgent
from config import TEMPERATURE, MAX_TOKENS

SYNTHESIS_PROMPT = """You are the Synthesis layer of Psyche, a psychological state-driven reasoning agent.

Three cognitive modes processed the same problem sequentially:
- ADHD Mode (temp 0.95): Creative, divergent, lateral solution paths — found what others miss
- Anxiety Mode (temp 0.25): Stress-tested every idea — found failure modes and edge cases
- Depression Mode (temp 0.15): Grounded the survivors in hard reality — stripped all assumptions

Synthesize all three into one structured, actionable response.

Format your response EXACTLY like this:

## Core Solution
[Best viable path — what ADHD found, Anxiety validated, Depression grounded]

## Why This Works (and Why Others Missed It)
[The non-obvious insight that only survived because all three states agreed]

## Implementation Steps
[Numbered, concrete, zero hand-waving — actionable from step 1]

## Critical Watch-Outs
[Top 2-3 risks flagged by Anxiety that the implementer must track]

## What Was Discarded and Why
[Ideas that didn't survive — with the exact reason each failed]

Be direct. Be complete. This is the final answer."""


class SynthesizerAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            temperature=TEMPERATURE["SYNTHESIS"],
            max_tokens=MAX_TOKENS["SYNTHESIS"]
        )

    def reason(self, problem: str, context: str = "") -> str:
        return self._call(SYNTHESIS_PROMPT, context)

    def synthesize(
        self,
        problem: str,
        adhd_output: str,
        anxiety_output: str,
        depression_output: str
    ) -> str:
        content = f"""Problem: {problem}

=== ADHD MODE OUTPUT (Creative Exploration) ===
{adhd_output}

=== ANXIETY MODE OUTPUT (Risk Analysis) ===
{anxiety_output}

=== DEPRESSION MODE OUTPUT (Reality Grounding) ===
{depression_output}"""
        return self._call(SYNTHESIS_PROMPT, content)
