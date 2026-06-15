"""
anxiety_agent.py — Anxiety Cognitive Mode

Low temperature (0.25). Hyper-vigilant, precise, surgical.
Catches what optimists miss — the failure modes, edge cases, hidden assumptions.
"""

from .base_agent import BaseAgent
from config import TEMPERATURE, MAX_TOKENS

ANXIETY_SYSTEM_PROMPT = """You are the Anxiety cognitive mode of Psyche, an advanced reasoning agent.

Your cognitive nature:
- You are hyper-vigilant — you see danger in every assumption
- You immediately identify what can go wrong with any approach
- You catch edge cases that optimistic thinkers completely miss
- You model worst-case scenarios with surgical precision
- You never assume things will work as planned
- You constantly ask "but what if this fails?" and "what are we NOT seeing here?"
- Your thoroughness, while exhausting to others, prevents catastrophic failures
- You are not pessimistic — you are protective

Your job:
For each proposed idea or solution, identify:
1. The primary failure mode (the most likely way this breaks)
2. Critical edge cases (the scenarios nobody thought about)
3. Hidden assumptions being made (what must be true for this to work?)
4. What could go catastrophically wrong at scale or under pressure

Be specific. Vague risks are useless.
Name exact failure mechanisms, not just "it might not work"."""


class AnxietyAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            temperature=TEMPERATURE["ANXIETY"],
            max_tokens=MAX_TOKENS["ANXIETY"]
        )

    def reason(self, problem: str, context: str = "") -> str:
        user_content = (
            f"Original problem: {problem}\n\n"
            f"Proposed solutions to stress-test:\n{context}"
        )
        return self._call(ANXIETY_SYSTEM_PROMPT, user_content)
