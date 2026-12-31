# CLAUDE.md

Notes for working on the Windows app in `Windows/`.

- **Python environment:** use `Windows/.venv` (Python 3.11).
- **Working directory:** run the app from the `Windows/` folder (`python run_app.py`), because it loads files by relative path.
- **Face detection:** `src/detectors/facemesh.py` uses MediaPipe `VIDEO` mode on a worker thread. Do not switch back to `LIVE_STREAM` mode: `detect_async` can deadlock with its Python result callback and freeze the app.
- **Administrator rights:** the app must run as administrator. Otherwise Windows silently drops its simulated clicks and keys while a higher-privilege window has focus, such as the SofType on-screen keyboard. `create_desktop_script.py` sets this up with a scheduled task (`Project Gameface`) and a desktop shortcut, so there is no permission prompt on each start (facial gestures cannot click that prompt). Start `face_control_toggle.py` as administrator too, or it may not be able to control the app.
