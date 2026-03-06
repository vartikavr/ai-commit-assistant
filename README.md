# AI Commit Assistant

## Overview

**AI Commit Assistant** is a simple, hands-on Python CLI tool that automatically generates **concise git commit messages** using AI. The tool analyzes your staged changes and suggests commit messages following the **Conventional Commits** format (`feat`, `fix`, `docs`).  

It is designed to be **easy to use**, **fast**, and comes with a **beautiful CLI interface** powered by `rich` for colored output and interactive user actions.  

---

## Features

- **AI-powered commit messages**:
  - Uses **phi3:mini** via Ollama to summarize diffs.
  - Generates short, single-line commit messages (<70 characters).
  - Handles **added, removed, and modified files** accurately.
  - Enforces a strict prompt to reduce hallucinations and keep outputs relevant.
  
- **Interactive CLI**:
  - Shows staged files and colored git diffs.
  - Options to **commit, regenerate, edit, or cancel** messages.
  - Previews the AI-generated message in a neat panel.
  - Works via a simple alias: `git ai`.

- **Lightweight and local**:
  - Runs locally with no external API keys required.
  - Uses Python standard libraries and a few lightweight packages (`typer`, `rich`, `openai`).

---

## Motivation

Writing meaningful commit messages is tedious and easy to forget. This project automates that process with AI while keeping **developer control** in the loop. It ensures **consistent, readable, and conventional commits** without overcomplicating your workflow.  

Even though it uses **phi3:mini**, the project demonstrates how **LLMs can assist in everyday developer tasks**. For more complex workflows, larger models could provide even more accurate summaries and better handling of large diffs.

---

## Setup

### Prerequisites

- Git installed and available in PATH
- Python 3.10+
- Ollama installed locally

### 1) Clone the repository

```bash
git clone <your-local-repo-path>
cd ai-commit-assistant
```

### 2) Create a virtual environment and install dependencies

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1         # Windows

pip install typer rich openai
```

### 3) Set up Ollama and the model (required)

```bash
winget install Ollama.Ollama
ollama pull phi3:mini
ollama run phi3:mini
```

> You can close the interactive `ollama run` session after confirming the model starts.

### 4) Configure git alias (optional)

```bash
git config --global alias.ai "!<path-to-your-venv>/python.exe <path-to-your-cli.py>"
```
---

## Usage

1. **Stage your changes**:

```bash
git add .
```

2. **Generate AI commit message**:

```bash
git ai
```

3. **Interact with the CLI**:

- (c) commit — use the AI-generated message.
- (r) regenerate — get a new AI suggestion.
- (e) edit — modify the commit message.
- (x) cancel — exit without committing.

---

## AI and LLM Details

- Model: **phi3:mini** (Microsoft **SLM**) served locally via Ollama.
- LLM/SLM role: Performs **instruction-following text generation** over staged git diffs.
- Prompt engineering: Uses explicit constraints for scope, format, and brevity.
- Inference controls: Low `temperature` and capped `max_tokens` for stable output.
- Limitations: Smaller models can miss nuance on large or highly complex diffs.
- Future improvements: Swap to a larger **LLM** for stronger reasoning and summaries.

---

## AI Usage in This Project

This project applies AI/LLM concepts across the full commit-message pipeline:

1. **Context ingestion**: The SLM consumes staged diff context (`git diff --cached`).
2. **Semantic summarization**: It converts low-level patch changes into intent-level summaries.
3. **Structured generation**: Output is constrained to Conventional Commit syntax (`feat`, `fix`, `docs`).
4. **Prompt engineering**: The prompt enforces scope control, anti-hallucination rules, and length limits.
5. **Controlled inference**: Decoding settings prioritize concise, deterministic single-line messages.
6. **Regeneration loop**: Users can re-prompt the model to sample alternative valid summaries.
7. **Human-in-the-loop validation**: Final approval remains with the developer (commit/edit/cancel).

This demonstrates practical **AI-assisted developer tooling**: model-generated suggestions with human governance.