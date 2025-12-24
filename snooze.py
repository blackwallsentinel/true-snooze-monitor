import ctypes
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk
import webbrowser
import keyboard


def turn_off_screen():
    ctypes.windll.user32.SendMessageW(65535, 274, 61808, 2)
    print("screen off")


def turn_screen_on():
    ctypes.windll.user32.SendMessageW(65535, 274, 61808, -1)
    print("screen on")


def create_ui():
    root = tk.Tk()
    root.title("ScreenSwitch v0.0.1")
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    window_width =int( screen_width/ 4)
    window_height =int( screen_height/ 4) 

    x_position = (screen_width // 2) - (window_width // 2)
    y_position = (screen_height // 2) - (window_height // 2) 
    root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

    subtitle_label = tk.Label(root, text="Lightweight Quick Monitor Snooze", font=("Helvetica", 20))
    subtitle_label.pack(pady=1)
    title_label = tk.Label(root, text="ScreenSwitch", font=("Helvetica", 40))
    title_label.pack(pady=10)

    shortcuts_label = tk.Label(root, text="Shortcuts:", font=("Helvetica", 20))
    shortcuts_label.pack(pady=(10,0))

    off_label = tk.Label(root, text="Alt + Shift + O: Turn off monitor", font=("Helvetica", 20))
    off_label.pack(pady=5)

    on_label = tk.Label(root, text="Alt + Shift + P: Turn on monitor", font=("Helvetica", 20))
    on_label.pack(pady=5)

    link_label = tk.Label(root, text="this software is available for FREE at ", font=("Helvetica", 10), wraplength=window_width)
    link_label.pack(pady=(20,0))

    link = ttk.Label(root, text="https://github.com/blackwallsentinel/true-snooze-monitor", font=tkfont.Font(family="Helvetica", underline=1), cursor="hand2")
    link.pack(pady=(20,0))
    link.bind("<Button-1>", lambda e: webbrowser.open_new_tab("https://github.com/blackwallsentinel/true-snooze-monitor"))

    done_button = tk.Button(root, text="Done", command=root.destroy, font=("Helvetica", 20))
    done_button.place(x=window_width-100, y=window_height - 105)

    root.mainloop()

keyboard.add_hotkey('alt+shift+o', turn_off_screen)
keyboard.add_hotkey('alt+shift+p', turn_screen_on)
create_ui()


