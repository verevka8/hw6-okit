import subprocess
import sys
from pathlib import Path
from textwrap import indent


CHECKS = (
    ("Black", ["black", "--check", "--diff", "src"]),
    ("Flake8", ["flake8", "--extend-ignore=CCR001", "src"]),
    (
        "Когнитивная сложность",
        ["flake8", "--select=CCR001", "--max-cognitive-complexity=7", "src"],
    ),
    (
        "Pyrefly",
        ["pyrefly", "check", "--config", "pyrefly.toml", "--min-severity=warn"],
    ),
    ("Vulture", ["vulture", "src", "vulture_whitelist.py"]),
    ("Bandit", ["bandit", "-r", "src"]),
    ("Pytest", ["pytest", "-q"]),
)


def main():
    report_path = Path("reports/static-analysis.md")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    status = 0
    with report_path.open("w", encoding="utf-8") as report:
        report.write("# Фактическая часть отчета\n")
        for title, args in CHECKS:
            command = [sys.executable, "-m", *args]
            command_text = "python -m " + " ".join(args)
            print(f"\n{title}\n{command_text}", flush=True)
            result = subprocess.run(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            output = result.stdout.replace(f"{Path.cwd()}/", "").rstrip()
            output = output or "(нет вывода)"
            print(output, flush=True)
            print(f"Код возврата {result.returncode}", flush=True)
            report.write(
                f"\n## {title}\n\n"
                f"`{command_text}`\n\n"
                f"Код возврата **{result.returncode}**\n\n"
                f"{indent(output, '    ')}\n"
            )
            if result.returncode:
                status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
