# Playwright Python Scaffold

Create a Python Playwright test project with pytest, a project-local virtual environment, and three sample tests.

## Quick start

With Python 3.10 or later, install the CLI from TestPyPI:

```powershell
python -m pip install --index-url https://test.pypi.org/simple/ playwright-python-scaffold
```

From the directory where you want to create the project, run:

```powershell
playwright-python-scaffold "my-ui-tests"
```

The command creates `my-ui-tests`, installs the test dependencies into `.venv`, and downloads Chromium. To run the three sample tests on Windows:

```powershell
cd my-ui-tests
.\.venv\Scripts\python.exe -m pytest
```

## Run from a source checkout

With pipx installed, set `$scaffoldRepo` to the checkout directory that contains this README and the scaffolder's `pyproject.toml`. You can run the command from the directory where you want the new project created.

```powershell
$scaffoldRepo = "C:\path\to\playwright-python-scafold"
pipx run --spec $scaffoldRepo playwright-python-scaffold "my-ui-tests"
```

You can use `--spec .` when PowerShell is already in the scaffolder checkout. A relative destination such as `my-ui-tests` is resolved from your current directory. To scaffold directly into an existing empty directory, pass its full path as the final argument.

Chromium is the default. Use `--browser firefox` or `--browser webkit` to select another browser, or `--skip-install` to generate files and handle setup separately.

The CLI prints the test command after setup. The generated README includes manual setup and debugging commands.

## Publish to TestPyPI

The `publish-testpypi.yml` workflow builds and uploads the wheel and source distribution on pushes to `main`, including PR merges. Increase `version` in `pyproject.toml` in each PR you want to release. TestPyPI keeps previously uploaded files for existing versions.

In the [TestPyPI project's publishing settings](https://test.pypi.org/manage/project/playwright-python-scaffold/settings/publishing/), add a GitHub Trusted Publisher with the repository owner and name, workflow filename `publish-testpypi.yml`, and environment `testpypi`. Create the matching `testpypi` environment in GitHub and restrict deployments to `main`.
