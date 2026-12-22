# Modular Python Testbed for ONVIF PTZ Camera

Development workspace for a bachelor project on modular audio/video acquisition, timestamped logging and evaluation. The planned scope includes a CV prototype, audio-angle estimation and sound-to-PTZ integration. Real measurements and documented limitations are central to the evaluation.

## Project status

The Python package includes validated session and event records, SQLite persistence and a simulated audio/video session runner. Device integration and evaluation are planned work. No real experimental results have been collected here yet.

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

## Run an offline session

From the project root in PowerShell

```powershell
.\.venv\Scripts\python.exe -m testbed --scenario 'Synthetic pilot'
.\.venv\Scripts\python.exe -m pytest -q
```

The runner creates a unique session ID and saves six events to `data/sessions/synthetic.sqlite3`. Use `--db` to choose another database path and `--session-id` to supply a unique ID. Reusing an ID in the same database is rejected.

Each session records its ID, UTC start and end, input mode, scenario and status. Each event records its ID, session ID, source ID, type, UTC timestamp, JSON payload and optional media reference. UTC times are stored as ISO 8601 strings with microsecond precision. The simulated timestamps follow a fixed 10 ms audio interval with video events 5 ms later. They do not measure real device timing.

The generator creates stereo samples and grayscale frames in memory. The database stores their summaries. Missing or invalid synthetic input is recorded as `input_failed` and the session is marked `failed`. Raw samples and frames are not saved.

The default database is excluded from Git. Keep real recordings and personal data outside the repository.

## Git

The local repository starts on `main`. Set your own Git author name and email before the first commit. Connect the GitHub repository you choose after creating the initial commit. Keep original recordings and personal data outside the repository.
