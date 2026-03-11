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

## Development Workflow

This tool is designed for AI-assisted development where a coding agent (for example Codex) implements tasks defined in planning documents.

Typical workflow:

1. Define a milestone and tasks in a document  
   Example:

```
docs/dig_m_4_execupion_plan.md
```

Each task describes the expected behavior and constraints for implementation.

2. Ask the coding agent to implement a task

Example prompt to the coding agent:

```
Read docs/dig_m_4_execupion_plan.md and implement task "M4 Stage 4 – Dashboard Page".
```

The agent modifies the codebase.

3. Run the reviewer

```
review docs/dig_m_4_execupion_plan.md "M4 Stage 4 – Dashboard Page"
```

The reviewer will:

- read the task description
- read the current git diff
- analyze whether the changes match the task
- detect implementation issues

4. The tool outputs a structured BUG_REPORT

Example:

```
BUG_REPORT

BUG 1
File: frontend/dashboard.ts
Description: Dashboard route was added but authentication middleware was not applied.

Why it is a problem:
Unauthenticated users may access the dashboard.

Suggested fix:
Add existing FastAPI auth middleware to the dashboard route.
```

5. Feed the BUG_REPORT back to the coding agent

Example prompt:

```
Fix the following issues:

<BUG_REPORT>
```

The agent then fixes the problems.

This creates a development loop:

Agent writes code → Reviewer analyzes diff → Agent fixes issues

The goal is to reduce manual code review effort when using AI coding agents.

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