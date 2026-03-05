from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass
from typing import Any, Dict, TypedDict, cast

import requests

from .util import DEFAULT_MODEL, DEFAULT_OLLAMA_URL, guess_language


SYSTEM_PROMPT = """
You are StackTrace AI, a senior software engineer who explains programming errors.

Always produce concise and actionable responses.

Return output in this format:

## Diagnosis
Short explanation of what the error means.

## Likely Causes
- bullet list of possible causes

## Fix
- bullet list explaining how to fix it

## Minimal Example
Provide minimal working code showing the fix.

## Prevention
Tips to avoid this error in the future.
"""


@dataclass
class ExplainResult:
    content: str
    model: str
    elapsed_ms: int


class OllamaError(RuntimeError):
    pass


class OllamaMessage(TypedDict):
    role: str
    content: str


class OllamaResponse(TypedDict, total=False):
    message: OllamaMessage


def _ollama_chat(
    prompt: str,
    model: str = DEFAULT_MODEL,
    base_url: str = DEFAULT_OLLAMA_URL,
    timeout_s: int = 60,
) -> str:
    """
    Send a chat request to Ollama's /api/chat endpoint.
    """
    url = base_url.rstrip("/") + "/api/chat"

    payload: Dict[str, Any] = {
        "model": model,
        "stream": False,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT.strip()},
            {"role": "user", "content": prompt},
        ],
        "options": {
            "temperature": float(os.getenv("STACKTRACE_TEMPERATURE", "0.2")),
            "top_p": float(os.getenv("STACKTRACE_TOP_P", "0.95")),
        },
    }

    try:
        response = requests.post(url, json=payload, timeout=timeout_s)
    except requests.RequestException as e:
        raise OllamaError(f"Failed to reach Ollama at {base_url}. Is Ollama running?") from e

    if response.status_code != 200:
        raise OllamaError(f"Ollama returned error {response.status_code}: {response.text}")

    data = cast(OllamaResponse, response.json())
    msg = data.get("message")

    if not msg or "content" not in msg:
        raise OllamaError(f"Unexpected Ollama response: {json.dumps(response.json())[:400]}")

    return msg["content"].strip()


def explain_error(
    error_text: str,
    model: str = DEFAULT_MODEL,
    base_url: str = DEFAULT_OLLAMA_URL,
) -> ExplainResult:
    """
    Analyze a programming error and return a structured explanation.
    """
    language = guess_language(error_text)

    prompt = f"""Language guess: {language}

Error log:
{error_text}

Explain the issue and provide a fix.
"""

    start = time.time()
    content = _ollama_chat(prompt, model=model, base_url=base_url)
    elapsed_ms = int((time.time() - start) * 1000)

    return ExplainResult(content=content, model=model, elapsed_ms=elapsed_ms)