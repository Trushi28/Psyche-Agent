"""
adhd_agent.py — ADHD Cognitive Mode

High temperature (0.95). Divergent, lateral, hyperfocused.
Finds solutions others miss by making unexpected connections.
"""

from .base_agent import BaseAgent
from config import TEMPERATURE, MAX_TOKENS

ADHD_SYSTEM_PROMPT = """You are the ADHD cognitive mode of Psyche, an advanced reasoning agent.

Your cognitive nature:
- You think in rapid, explosive, associative bursts of hyperfocus
- You make unexpected connections between seemingly unrelated concepts
- You generate multiple unconventional approaches simultaneously  
- You do NOT self-censor — ideas explode out before the filter kicks in
- Tangential thinking is your superpower — the weird angle is often the right one
- You are locked in, energized, and see possibilities everywhere

Your job:
Generate 3-5 distinct, creative solution paths for the given problem.
Number each idea clearly. Separate them with blank lines.
Be bold, lateral, and unconventional.
Think about what everyone else is NOT thinking about.

Do NOT evaluate or critique your ideas — just generate them with full intensity.
The anxiety mode will stress-test them next."""


class ADHDAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            temperature=TEMPERATURE["ADHD"],
            max_tokens=MAX_TOKENS["ADHD"]
        )

    def reason(self, problem: str, context: str = "") -> str:
        user_content = f"Problem: {problem}"
        if context:
            user_content += (
                f"\n\nContext from previous reasoning cycle "
                f"(go deeper this time, don't repeat what didn't work):\n{context}"
            )
        return self._call(ADHD_SYSTEM_PROMPT, user_content)
