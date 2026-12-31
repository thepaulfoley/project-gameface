# Project Gameface
Project Gameface helps gamers control their mouse cursor using their head movement and facial gestures.

# Python application

## Installation
> Environment
>- Windows  
>- Python 3.11

### 1. Install Python 3.11
Check whether you already have it by running this in Command Prompt:
```
py -3.11 --version
```
If that does not print `Python 3.11.x`, install it in one of these ways:
- Run `winget install -e --id Python.Python.3.11`
- Download the "Windows installer (64-bit)" from the [Python 3.11.9 release page](https://www.python.org/downloads/release/python-3119/) and run it with the default options. Later 3.11 releases do not include a Windows installer.

Then open a new Command Prompt and run the check again. For more help, see the official guide to [using Python on Windows](https://docs.python.org/3.11/using/windows.html).

### 2. Install the dependencies
In Command Prompt, from this `Windows` folder, create a virtual environment and install the dependencies into it:
```
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```
Run the other commands in this README from this folder too. In each new Command Prompt, run `.venv\Scripts\activate.bat` first.

## Quick start
1. Run main application
    ```
    python run_app.py
    ```


# Configs
## Basic config

>[cursor.json](configs/default/cursor.json)  

|           |                                       |
|-----------|---------------------------------------|
| camera_id | Default camera index on your machine. |
| tracking_vert_idxs | Tracking points for controlling cursor ([see](assets/images/uv_unwrap_full.png)) |
| spd_up    | Cursor speed in the upward direction  |
| spd_down  | Cursor speed in downward direction    |
| spd_left  | Cursor speed in left direction        |
| spd_right | Cursor speed in right direction       |
| pointer_smooth  | Amount of cursor smoothness           |
| shape_smooth  | Reduces the flickering of the action           |
| hold_trigger_ms  | Hold action trigger delay in milliseconds           |
| auto_play  | Automatically begin playing when you launch the program           |
| mouse_acceleration  | Make the cursor move faster when the head moves quickly        |
| use_transformation_matrix  | Control cursor using head direction (tracking_vert_idxs will be ignored)   |
 

## Keybinds configs
>[mouse_bindings.json](configs/default/mouse_bindings.json)  
>[keyboard_bindings.json](configs/default/keyboard_bindings.json) 

The config parameters for keybinding configuration are in this structure.
```
gesture_name: [device_name, action_name, threshold, trigger_type]
```


|              |                                                                                           |
|--------------|-------------------------------------------------------------------------------------------|
| gesture_name | Face expression name, see the [list](src/shape_list.py#L16)       |
| device_name  | "mouse" or "keyboard"                                                                     |
| action_name  | "left", "right" and "middle" for mouse. "" for keyboard, for instance, "w" for the W key. |
| threshold    | The action trigger threshold has values ranging from 0.0 to 1.0.        |
| trigger_type | Action trigger type, use "single" for a single trigger, "hold" for ongoing action.                                 |





# Face control toggle
A small always-on-top button that turns face control on and off while the main application is running.
```
python face_control_toggle.py
```


# Desktop start script
Creates a `Start Gameface` shortcut on your Desktop. Double-click it to start the application and the face control toggle.
```
python create_desktop_script.py
```
Windows asks for permission once, to create a scheduled task named `Project Gameface`. The shortcut runs that task, so there is no prompt when you start the application. Run the command again if you move the project folder.

The task runs the application as administrator. Without that, Windows blocks facial clicks while a window with higher privileges has focus, such as the SofType on-screen keyboard. This also means any program that can change the files in this folder could gain administrator rights.

The log window is hidden by default; logs are always written to `log.txt`. To show the window, add `--show-logs` to the command above, or set `SHOW_LOGS` to `1` in `Start Gameface.bat` in this folder.

To undo the setup, delete the shortcut and run `schtasks /delete /tn "Project Gameface"` as administrator.


# Build
```
    pip install pyinstaller
    pyinstaller build.spec
    pyinstaller toggle.spec
```

