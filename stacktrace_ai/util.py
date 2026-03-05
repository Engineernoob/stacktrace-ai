import os
import re

DEFAULT_MODEL = os.getenv("STACKTRACE_MODEL","qwen3:1.7b")
DEFAULT_OLLAMA_URL = os.getenv("OLLAMA_URL","http://127.0.0.1:11434")

def guess_language(text: str) -> str:
  t = text.lower()

  if "traceback (most recent call last)" in t or "syntaxerror" in t or "attributeerror" in t:
    return "Python"
  if "node:" in t or "typeerror" in t and "undefined" in t or "npm" in t:
    return "JavaScript/TypeScript"
  if "panic:" in t or re.search(r"\bthread '.*' panicked\b", t):
    return "Rust"
  if "exception in thread" in t or "java.lang." in t:
    return "Java"
  if "segmentation fault" in t or "core dumped" in t:
    return "C/C++"
  if "go:" in t and ("panic" in t or "runtime error" in t):
    return "Go"
  return "Unknown"