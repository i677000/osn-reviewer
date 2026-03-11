# OSN Reviewer

AI-powered code review CLI tool.

This tool analyzes git diffs and produces structured bug reports using an LLM.  
The output is designed to be fed directly back into coding agents (such as Codex) to automatically fix detected issues.

---

## Features

- Reviews git diff automatically
- Detects:
  - logic issues
  - syntax mistakes
  - documentation inconsistencies
  - accidental changes
- Produces structured BUG_REPORT output
- Designed for AI-assisted development workflows

---

## Example workflow

1. Implement a task using your coding agent (Codex, etc).
2. Run the reviewer:

```bash
review docs/dig_m_4_execupion_plan.md "Dashboard Page"
```

3. The tool analyzes the git diff and returns:

```
BUG_REPORT

BUG 1
File: ...
Description: ...
Why it is a problem: ...
Suggested fix: ...
```

4. Paste the report back to the coding agent to automatically fix issues.

---

## Installation

Clone repository:

```bash
git clone https://github.com/i677000/osn-reviewer.git
cd osn-reviewer
```

Install dependencies:

```bash
pip install --break-system-packages -r requirements.txt
```

---

## Configuration

Create `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

---

## Usage

Run from any project that has a git repository:

```bash
review <task_file> "<task_name>"
```

Example:

```bash
review docs/dig_m_4_execupion_plan.md "Dashboard Page"
```

The tool will:

1. Read the task description
2. Analyze git diff
3. Run AI review
4. Produce bug report

---

## Project structure

```
cli.py
requirements.txt

reviewer/
    review.py
    rules.md
```

---

## License

MIT