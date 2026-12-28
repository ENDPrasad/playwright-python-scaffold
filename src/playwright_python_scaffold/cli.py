"""Generate and set up a Playwright test project."""

import argparse
from importlib.resources import files
import os
from pathlib import Path
import subprocess
import sys


TEMPLATE_FILES = (
    ("gitignore", ".gitignore"),
    ("README.md", "README.md"),
    ("pyproject.toml", "pyproject.toml"),
    ("requirements.txt", "requirements.txt"),
    ("tests/conftest.py", "tests/conftest.py"),
    ("tests/test_demo.py", "tests/test_demo.py"),
    ("tests/fixtures/demo.html", "tests/fixtures/demo.html"),
)


def generate_project(target: Path, browser: str) -> None:
    if target.exists() and (not target.is_dir() or any(target.iterdir())):
        raise FileExistsError(f"Target must be a new or empty directory: {target}")
    target.mkdir(parents=True, exist_ok=True)
    template = files("playwright_python_scaffold").joinpath("template")
    for source, output in TEMPLATE_FILES:
        destination = target / output
        destination.parent.mkdir(parents=True, exist_ok=True)
        content = template.joinpath(*source.split("/")).read_text(encoding="utf-8")
        if source in {"pyproject.toml", "README.md"}:
            content = content.replace("@BROWSER@", browser)
        with destination.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(content)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New or empty project directory")
    parser.add_argument(
        "--browser", choices=("chromium", "firefox", "webkit"), default="chromium",
        help="Browser to install and use in pytest (default: chromium)",
    )
    parser.add_argument("--skip-install", action="store_true", help="Generate files only")
    args = parser.parse_args(argv)
    target = args.directory.resolve()

    try:
        generate_project(target, args.browser)
    except OSError as error:
        print(f"Could not generate project: {error}", file=sys.stderr)
        return 1

    print(f"Created project at {target}", flush=True)
    project_python = (
        r".\.venv\Scripts\python.exe" if os.name == "nt" else "./.venv/bin/python"
    )
    if args.skip_install:
        print("See the generated README.md for setup commands.")
        return 0

    setup_steps = (
        ([sys.executable, "-m", "venv", ".venv"], "python -m venv .venv"),
        (
            [project_python, "-m", "pip", "install", "-r", "requirements.txt"],
            f"{project_python} -m pip install -r requirements.txt",
        ),
        (
            [project_python, "-m", "playwright", "install", args.browser],
            f"{project_python} -m playwright install {args.browser}",
        ),
    )
    for command, retry in setup_steps:
        try:
            # Use an absolute executable path because Windows resolves executables
            # independently of the child process's working directory.
            if command[0] == project_python:
                command[0] = str(target / project_python)
            subprocess.run(command, cwd=target, check=True)
        except (OSError, subprocess.CalledProcessError) as error:
            print(f"Setup failed: {error}", file=sys.stderr)
            print(f"From {target}, retry: {retry}", file=sys.stderr)
            print("See README.md for the full setup sequence.", file=sys.stderr)
            return 1

    print(f"From {target}, run the sample tests with:")
    print(f"  {project_python} -m pytest")
    return 0


if __name__ == "__main__":
    sys.exit(main())
