# Modular Python Testbed

Development workspace for a bachelor project on modular audio/video acquisition, timestamped logging and evaluation. The planned scope includes a CV prototype, audio-angle estimation and sound-to-PTZ integration. Real measurements and documented limitations are central to the evaluation.

## Project status

The Python package and test environment are in place. The first test checks that the installed package version matches the project metadata. Session logging, device integration and evaluation are planned work. No experimental results have been collected here yet.

Read [the implementation plan](tasks/plan.md), [the task checklist](tasks/todo.md) and [the evaluation protocol](tasks/evaluation-protocol.md).

## Windows setup

Install Python 3.12, Git and VS Code with the Python extension. Open this folder in VS Code. In its PowerShell terminal, run the following commands from the project root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e '.[dev]'
.\.venv\Scripts\python.exe -m pytest -q
```

In VS Code, use **Python: Select Interpreter** and select `.venv\Scripts\python.exe` if it is not selected automatically. The workspace settings enable pytest discovery.

## Layout

| Path | Purpose |
| --- | --- |
| `src/testbed/` | Python package |
| `tests/` | Automated tests |
| `tasks/` | Plan, checklist and evaluation protocol |
| `pyproject.toml` | Package metadata and development dependencies |
| `.vscode/` | Workspace settings and extension recommendation |

## Git

The local repository starts on `main`. Set your own Git author name and email before the first commit. Connect the GitHub repository you choose after creating the initial commit. Keep original recordings and personal data outside the repository.
