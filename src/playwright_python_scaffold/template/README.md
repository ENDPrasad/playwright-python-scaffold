# Playwright tests

The samples exercise a bundled HTML page. Update the fixture in `tests/conftest.py` to navigate to your application and adapt the tests to its behavior.

## Run the tests

Run these commands from this project directory after scaffolding. On Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m pytest --headed
```

On macOS or Linux:

```sh
./.venv/bin/python -m pytest
./.venv/bin/python -m pytest --headed
```

Failed tests retain Playwright traces in `test-results/`.

## Set up manually

If you generated the project with `--skip-install` or need to resume setup, run the applicable commands below.

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install @BROWSER@
```

On macOS or Linux:

```sh
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m playwright install @BROWSER@
```
