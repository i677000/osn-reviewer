import click
from pathlib import Path
from dotenv import load_dotenv

from reviewer.review import get_git_diff, get_changed_files, extract_task, run_review

load_dotenv()


@click.command()
@click.argument("doc")
@click.argument("task")
def review(doc: str, task: str) -> None:
    rules = (Path(__file__).parent / "reviewer" / "rules.md").read_text()
    diff = get_git_diff()

    if not diff.strip():
        print("No git diff detected.")
        return

    files = get_changed_files()
    task_text = extract_task(doc, task)

    print("\nFiles changed:\n")
    print(files if files else "(none)")
    print("\nRunning AI review...\n")

    result = run_review(task_text, diff, rules)
    print(result)


if __name__ == "__main__":
    review()