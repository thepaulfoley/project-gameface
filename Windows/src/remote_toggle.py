"""Lets a separate process toggle face control in the running app.

Uses two named Windows events, visible only within the user's login session:
  Toggle: set by the remote to request a toggle, consumed by the app.
  Active: kept set by the app while face control is on.
The events exist only while the app is running.
"""
import ctypes
from ctypes import wintypes

TOGGLE_EVENT = "Local\\ProjectGameface.Toggle"
ACTIVE_EVENT = "Local\\ProjectGameface.Active"

SYNCHRONIZE = 0x00100000
EVENT_MODIFY_STATE = 0x0002
WAIT_OBJECT_0 = 0

_k32 = ctypes.WinDLL("kernel32", use_last_error=True)
_k32.CreateEventW.argtypes = [
    wintypes.LPVOID, wintypes.BOOL, wintypes.BOOL, wintypes.LPCWSTR
]
_k32.CreateEventW.restype = wintypes.HANDLE
_k32.OpenEventW.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.LPCWSTR]
_k32.OpenEventW.restype = wintypes.HANDLE
_k32.SetEvent.argtypes = [wintypes.HANDLE]
_k32.ResetEvent.argtypes = [wintypes.HANDLE]
_k32.CloseHandle.argtypes = [wintypes.HANDLE]
_k32.WaitForSingleObject.argtypes = [wintypes.HANDLE, wintypes.DWORD]
_k32.WaitForSingleObject.restype = wintypes.DWORD


def _is_set(handle) -> bool:
    return _k32.WaitForSingleObject(handle, 0) == WAIT_OBJECT_0


class RemoteToggleServer:
    """App side. Call poll() regularly from the main thread."""

    def __init__(self):
        # Toggle resets itself when read, Active is reset manually.
        self.toggle_event = self._create(TOGGLE_EVENT, manual_reset=False)
        self.active_event = self._create(ACTIVE_EVENT, manual_reset=True)

    @staticmethod
    def _create(name, manual_reset):
        handle = _k32.CreateEventW(None, manual_reset, False, name)
        if not handle:
            raise ctypes.WinError(ctypes.get_last_error())
        return handle

    def poll(self, controller) -> None:
        if _is_set(self.toggle_event):
            controller.toggle_active()

        if controller.is_active.get():
            _k32.SetEvent(self.active_event)
        else:
            _k32.ResetEvent(self.active_event)


def get_state():
    """Remote side. True or False for on or off, None if app not running."""
    # Close the handle every time, so the event disappears with the app.
    handle = _k32.OpenEventW(SYNCHRONIZE, False, ACTIVE_EVENT)
    if not handle:
        return None
    try:
        return _is_set(handle)
    finally:
        _k32.CloseHandle(handle)


def request_toggle() -> bool:
    """Remote side. Returns False if the app is not running."""
    handle = _k32.OpenEventW(EVENT_MODIFY_STATE, False, TOGGLE_EVENT)
    if not handle:
        return False
    try:
        return bool(_k32.SetEvent(handle))
    finally:
        _k32.CloseHandle(handle)
