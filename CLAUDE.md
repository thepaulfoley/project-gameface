# CLAUDE.md

Notes for working on the Windows app in `Windows/`.

- **Python environment:** use `Windows/.venv` (Python 3.11).
- **Working directory:** run the app from the `Windows/` folder (`python run_app.py`), because it loads files by relative path.
- **Face detection:** `src/detectors/facemesh.py` uses MediaPipe `VIDEO` mode on a worker thread. Do not switch back to `LIVE_STREAM` mode: `detect_async` can deadlock with its Python result callback and freeze the app.
