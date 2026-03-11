import subprocess
from pathlib import Path
from openai import OpenAI


def get_git_diff():
    result = subprocess.run(
        ["git", "diff"],
        capture_output=True,
        text=True
    )
    return result.stdout


def get_changed_files():
    result = subprocess.run(
        ["git", "diff", "--name-only"],
        capture_output=True,
        text=True
    )
    return result.stdout.strip()


def extract_task(doc_path: str, task_name: str) -> str:
    text = Path(doc_path).read_text()

    lines = text.splitlines()
    buffer = []
    capture = False

    for line in lines:
        if task_name.lower() in line.lower():
            capture = True

        if capture:
            buffer.append(line)

        if capture and line.strip() == "":
            break

    return "\n".join(buffer)


def run_review(task_text: str, diff: str, rules: str):

    # limit diff size so LLM does not receive huge patches
    MAX_DIFF_SIZE = 15000
    if len(diff) > MAX_DIFF_SIZE:
        diff = diff[:MAX_DIFF_SIZE] + "\n\n[diff truncated]"

    client = OpenAI()

    prompt = f"""
You are a senior software engineer performing code review.

TASK:
{task_text}

RULES:
{rules}

CODE DIFF:
{diff}

Review the changes and detect:

1. Does the code implement the task correctly?
2. Possible logical bugs
3. Runtime errors
4. Security issues
5. Dependency issues

Return format:

BUG_REPORT

If issues exist:

BUG 1
File:
Description:
Why it is a problem:
Suggested fix:

BUG 2
File:
Description:
Why it is a problem:
Suggested fix:

If no issues exist return exactly:

NO_BUGS_FOUND
"""

    response = client.responses.create(
        model="gpt-5-mini",
        input=prompt
    )

    return response.output_text