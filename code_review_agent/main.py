import sys
import os
from .tools.file_reader import read_file
from .tools.git_diff import get_git_diff
from .agent import CodeReviewAgent

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m code_review_agent.main <file_path_or_git_dir> [--diff]")
        return

    path = sys.argv[1]
    is_diff = "--diff" in sys.argv

    if is_diff:
        content = get_git_diff(path)
    else:
        content = read_file(path)

    if content.startswith("Error:"):
        print(content)
        return

    agent = CodeReviewAgent()
    print(f"Analyzing {'diff' if is_diff else 'file'}: {path}...")
    result = agent.run(content)

    if result.get("error"):
        print(f"Error: {result['error']}")
    else:
        report = result.get("report", "")
        with open("review_report.md", "w") as f:
            f.write(str(report))
        print("Review report generated: review_report.md")

if __name__ == "__main__":
    main()
