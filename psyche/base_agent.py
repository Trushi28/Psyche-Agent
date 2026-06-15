"""
base_agent.py — Dual-backend agent base class

BACKEND=azure  → Azure AI Foundry + Phi-4 (production)
BACKEND=ollama → Local Ollama (testing — set OLLAMA_MODEL=qwen3:4b)
"""

import re
import os
from config import (
    BACKEND, AZURE_ENDPOINT, AZURE_API_KEY,
    MODEL_NAME, OLLAMA_MODEL
)


class BaseAgent:
    def __init__(self, temperature: float, max_tokens: int):
        self.temperature = temperature
        self.max_tokens  = max_tokens
        self.backend     = BACKEND

        if self.backend == "azure":
            from azure.ai.inference import ChatCompletionsClient
            from azure.core.credentials import AzureKeyCredential
            self._client = ChatCompletionsClient(
                endpoint=AZURE_ENDPOINT,
                credential=AzureKeyCredential(AZURE_API_KEY)
            )
            self.model = MODEL_NAME
        else:
            import ollama as _ol
            self._ollama = _ol
            self.model   = OLLAMA_MODEL

    # ── Public interface ─────────────────────────────────────────────────────

    def _call(self, system_prompt: str, user_content: str) -> str:
        if self.backend == "azure":
            return self._call_azure(system_prompt, user_content)
        return self._call_ollama(system_prompt, user_content)

    # ── Backends ─────────────────────────────────────────────────────────────

    def _call_azure(self, system_prompt: str, user_content: str) -> str:
        from azure.ai.inference.models import SystemMessage, UserMessage
        response = self._client.complete(
            messages=[
                SystemMessage(content=system_prompt),
                UserMessage(content=user_content)
            ],
            model=self.model,
            temperature=self.temperature,
            max_tokens=self.max_tokens
        )
        return response.choices[0].message.content.strip()

    def _call_ollama(self, system_prompt: str, user_content: str) -> str:
        # Prepend /no_think to disable Qwen3's chain-of-thought (massively faster)
        content = f"/no_think\n{user_content}"

        response = self._ollama.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": content}
            ],
            options={
                "temperature": self.temperature,
                # Cap tokens lower for local — Ollama doesn't need Azure-scale limits
                "num_predict": min(self.max_tokens, 700),
            }
        )
        raw = response["message"]["content"].strip()

        # Strip any leftover <think>...</think> blocks just in case
        clean = re.sub(r"<think>.*?</think>", "", raw, flags=re.DOTALL).strip()
        return clean

    def reason(self, problem: str, context: str = "") -> str:
        raise NotImplementedError
