# StackTrace AI

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Local LLM](https://img.shields.io/badge/LLM-Ollama-orange)

> **Explain programming errors instantly using local open‑source LLMs.**

![StackTrace Demo](demo/demo.gif)

StackTrace AI converts raw error messages and stack traces into:

- Clear explanations
- Suggested fixes
- Minimal working examples
- Prevention tips

All powered by **local models via Ollama**.

⚡ Local‑first  
🤖 Open‑source models  
🧠 Built for developers

No API keys. No cloud dependency. Runs completely on your machine.

---

# Why This Exists

Every developer has done this:

1. Copy an error message
2. Paste it into Google or ChatGPT
3. Scroll through StackOverflow

StackTrace AI automates that workflow.

Instead of searching manually, you get **instant explanations directly in your terminal.**

---

# Example

### Input

```
AttributeError: 'Action' object has no attribute 'fcurves'
```

### Output

```
## Diagnosis
The Blender Action object does not expose fcurves directly.

## Likely Causes
- Accessing animation curves from the wrong object
- Missing animation_data wrapper

## Fix
Use animation_data.action.fcurves instead.

## Minimal Example
obj.animation_data.action.fcurves

## Prevention
Always check Blender's API hierarchy when accessing animation data.
```

---

# Features

- Instant stack trace explanations
- Runs fully **locally with Ollama**
- Works across multiple programming languages
- CLI‑first developer workflow
- No API keys required
- Lightweight and fast

Supported languages include:

- Python
- JavaScript / TypeScript
- Rust
- Java
- Go
- C / C++

---

# Quick Install

### 1. Install Ollama

https://ollama.com

Start Ollama:

```
ollama serve
```

---

### 2. Pull a Model

Recommended models:

```
ollama pull llama3.1:8b
```

or

```
ollama pull qwen2.5:7b
```

---

### 3. Install StackTrace AI

Clone the repository:

```
git clone https://github.com/Engineernoob/stacktrace-ai.git
cd stacktrace-ai
```

Create a virtual environment:

```
python -m venv .venv
source .venv/bin/activate
```

Install the CLI:

```
pip install -e .
```

---

# Usage

### Explain an error directly

```
stacktrace "TypeError: undefined is not a function"
```

---

### Explain an error from a file

```
stacktrace --file error.txt
```

---

### Pipe logs directly

```
python app.py 2>&1 | stacktrace
```

---

### Explain the last shell command

```
stacktrace --last
```

---

# Python API

You can also use StackTrace AI inside Python code.

```
from stacktrace_ai.agent import explain_error

result = explain_error("TypeError: undefined is not a function")
print(result.content)
```

---

# Architecture

```
Developer Error
      ↓
StackTrace AI CLI
      ↓
Local LLM (Ollama)
      ↓
Structured Explanation
```

---

# Example Use Cases

Developers use StackTrace AI to:

- Debug runtime errors faster
- Understand unfamiliar stack traces
- Investigate CI/CD failures
- Learn new frameworks or APIs
- Analyze logs during development

---

# Supported Models

StackTrace AI works with **any Ollama model**.

Recommended:

- `llama3.1:8b`
- `qwen2.5:7b`
- `mistral:7b`

---

# Roadmap

Planned improvements:

- VSCode extension
- GitHub Action for CI failure explanations
- Language‑specific prompts
- Better language detection
- Automatic log monitoring

---

# Contributing

Contributions are welcome.

Areas where help would be valuable:

- Prompt engineering
- Language detection
- CLI improvements
- Tool integrations

Open an issue or submit a pull request.

---

# License

MIT License

---

# Author

GitHub:

https://github.com/Engineernoob

---

⭐ If this project helps you, consider **starring the repository**.