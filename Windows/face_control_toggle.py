"""Small always-on-top button that toggles face control in Project Gameface."""
import ctypes
import tkinter as tk
from ctypes import wintypes

from src.remote_toggle import get_state, request_toggle

POLL_MS = 150
HOVER_MS = 400
GWL_EXSTYLE = -20
WS_EX_NOACTIVATE = 0x08000000
BAR_COLOR = "#3C4043"

# state: (text, background)
LOOKS = {
    True: ("ON", "#188038"),
    False: ("OFF", "#B3261E"),
    None: ("No app", "#5F6368"),
}


class ToggleWindow:

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Face control toggle")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.resizable(False, False)

        grip = tk.Label(self.root, text="\u22ee\u22ee", bg=BAR_COLOR,
                        fg="white", cursor="fleur", padx=5)
        grip.pack(side="left", fill="y")
        grip.bind("<ButtonPress-1>", self.start_drag)
        grip.bind("<B1-Motion>", self.drag)

        self.button = tk.Button(self.root, width=6, relief="flat", bd=0,
                                fg="white", activeforeground="white",
                                disabledforeground="white", takefocus=False,
                                font=("Segoe UI", 10, "bold"), pady=5,
                                command=self.on_click)
        self.button.pack(side="left")
        self.hover_timer = None
        self.button.bind("<Enter>", self.start_hover, add="+")
        self.button.bind("<Leave>", self.cancel_hover, add="+")

        close = tk.Button(self.root, text="\u2715", relief="flat", bd=0,
                          bg=BAR_COLOR, fg="white", takefocus=False, padx=6,
                          command=self.root.destroy)
        close.pack(side="left", fill="y")

        self.root.update_idletasks()
        x = self.root.winfo_screenwidth() - self.root.winfo_reqwidth() - 20
        self.root.geometry(f"+{x}+20")
        self.root.update()
        self.keep_focus_elsewhere()
        self.refresh()

    def keep_focus_elsewhere(self):
        """Stop clicks here from taking focus away from the game."""
        user32 = ctypes.WinDLL("user32")
        user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
        user32.SetWindowLongW.argtypes = [
            wintypes.HWND, ctypes.c_int, ctypes.c_long
        ]
        hwnd = int(self.root.wm_frame(), 16)
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style | WS_EX_NOACTIVATE)

    def start_drag(self, event):
        self.drag_from = (event.x_root - self.root.winfo_x(),
                          event.y_root - self.root.winfo_y())

    def drag(self, event):
        self.root.geometry(f"+{event.x_root - self.drag_from[0]}"
                           f"+{event.y_root - self.drag_from[1]}")

    def on_click(self):
        self.cancel_hover()
        request_toggle()

    def start_hover(self, _event=None):
        """Hovering turns face control on, but never off.

        Only starts when the pointer enters while off, so clicking to turn it
        off does not turn it straight back on.
        """
        self.cancel_hover()
        if get_state() is False:
            self.hover_timer = self.root.after(HOVER_MS, self.finish_hover)

    def cancel_hover(self, _event=None):
        if self.hover_timer is not None:
            self.root.after_cancel(self.hover_timer)
            self.hover_timer = None

    def finish_hover(self):
        self.hover_timer = None
        if get_state() is False:
            request_toggle()

    def refresh(self):
        state = get_state()
        text, color = LOOKS[state]
        self.button.configure(text=text, bg=color, activebackground=color,
                              state="disabled" if state is None else "normal")
        self.root.after(POLL_MS, self.refresh)


if __name__ == "__main__":
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
    ToggleWindow().root.mainloop()
