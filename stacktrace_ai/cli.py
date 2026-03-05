import argparse
import os
import sys
from pathlib import Path
from typing import Optional

from .agent import explain_error, OllamaError
from .util import DEFAULT_MODEL, DEFAULT_OLLAMA_URL


def _read_last_zsh_command() -> Optional[str]:
    """Best-effort: return the most recent command from ~/.zsh_history.

    Note: zsh history lines often look like:
      : 1700000000:0;some command here
    """
    hist = Path.home() / ".zsh_history"
    if not hist.exists():
        return None

    try:
        lines = hist.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return None

    if not lines:
        return None

    last = lines[-1].strip()
    if not last:
        return None

    # Strip zsh metadata prefix if present
    if ";" in last and last.startswith(":"):
        return last.split(";", 1)[1].strip() or None

    return last


def _last_shell_context() -> Optional[str]:
    """Return a short context string for --last.

    We can't reliably capture stderr from the *previous* command without a shell hook,
    so we provide the last command as context and ask the model to infer likely issues.
    """
    shell = os.getenv("SHELL", "")
    if shell.endswith("zsh") or "zsh" in shell:
        cmd = _read_last_zsh_command()
        if cmd:
            return f"Last shell command:\n{cmd}\n\nIf it errored, explain the most likely failure modes and fixes."

    return None


def _read_error_text(args: argparse.Namespace, parser: argparse.ArgumentParser) -> str:
    if getattr(args, "last", False):
        ctx = _last_shell_context()
        if not ctx:
            parser.error("--last is best-effort and currently supports zsh history on macOS. Use --file, stdin, or paste the error text.")
        return ctx

    if args.file:
        return Path(args.file).read_text(encoding="utf-8", errors="ignore")

    if args.text:
        return " ".join(args.text)

    # stdin
    if sys.stdin.isatty():
        parser.error("Provide error text, --file, --last, or pipe input via stdin.")

    return sys.stdin.read()


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="stacktrace",
        description="Explain errors with local OSS LLMs via Ollama.",
    )
    p.add_argument("text", nargs="*", help="Error text. If omitted, use --file/--last or stdin.")
    p.add_argument("--file", "-f", type=str, help="Path to a file containing the error/stacktrace.")
    p.add_argument("--last", action="store_true", help="Explain the most recent shell command (best-effort; zsh).")
    p.add_argument("--model", "-m", type=str, default=DEFAULT_MODEL, help=f"Ollama model (default: {DEFAULT_MODEL})")
    p.add_argument("--ollama-url", type=str, default=DEFAULT_OLLAMA_URL, help=f"Ollama URL (default: {DEFAULT_OLLAMA_URL})")
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    error_text = _read_error_text(args, parser)

    try:
        res = explain_error(error_text, model=args.model, base_url=args.ollama_url)
    except OllamaError as e:
        print(f"[stacktrace] Ollama error:\n{e}", file=sys.stderr)
        raise SystemExit(2)

    print(res.content)
    print(f"\n---\nModel: {res.model} | Time: {res.elapsed_ms}ms", file=sys.stderr)