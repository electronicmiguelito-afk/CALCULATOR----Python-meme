import tkinter as tk
import os
import subprocess

class MinimalistLavenderCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("320x460")
        self.root.resizable(False, False)

        # --- VIDEO FILE PATH ---
        self.VIDEO_FILE = "three.mp4"

        # --- MINIMALIST LAVENDER PALETTE ---
        self.BG_COLOR = "#E6E6FA"          # Soft Lavender
        self.DISPLAY_BG = "#DCD0FF"       # Light Purple Screen
        self.TEXT_COLOR = "#4B0082"       # Deep Indigo Text
        self.NUM_BTN_BG = "#F5F0FF"       # Light Lavender
        self.OP_BTN_BG = "#D8BFD8"        # Thistle Lavender
        self.CLEAR_BTN_BG = "#E6C280"     # Soft Muted Amber
        self.EQUAL_BTN_BG = "#B0E0E6"     # Powder Blue Accent

        self.root.configure(bg=self.BG_COLOR)
        self.expression = ""

        # --- DISPLAY SCREEN ---
        self.display_var = tk.StringVar(value="0")
        self.display = tk.Entry(
            root, textvariable=self.display_var, font=("Helvetica", 24, "bold"),
            bg=self.DISPLAY_BG, fg=self.TEXT_COLOR, bd=0, justify="right",
            highlightthickness=0
        )
        self.display.pack(padx=20, pady=(30, 15), fill="x", ipady=12)

        # --- BUTTON GRID ---
        btn_frame = tk.Frame(root, bg=self.BG_COLOR)
        btn_frame.pack(padx=20, pady=10)

        buttons = [
            ('C', 0, 0, self.CLEAR_BTN_BG), ('(', 0, 1, self.OP_BTN_BG), (')', 0, 2, self.OP_BTN_BG), ('/', 0, 3, self.OP_BTN_BG),
            ('7', 1, 0, self.NUM_BTN_BG),   ('8', 1, 1, self.NUM_BTN_BG), ('9', 1, 2, self.NUM_BTN_BG), ('*', 1, 3, self.OP_BTN_BG),
            ('4', 2, 0, self.NUM_BTN_BG),   ('5', 2, 1, self.NUM_BTN_BG), ('6', 2, 2, self.NUM_BTN_BG), ('-', 2, 3, self.OP_BTN_BG),
            ('1', 3, 0, self.NUM_BTN_BG),   ('2', 3, 1, self.NUM_BTN_BG), ('3', 3, 2, self.NUM_BTN_BG), ('+', 3, 3, self.OP_BTN_BG),
            ('0', 4, 0, self.NUM_BTN_BG),   ('.', 4, 1, self.NUM_BTN_BG), ('=', 4, 2, self.EQUAL_BTN_BG)
        ]

        for char, row, col, color in buttons:
            colspan = 2 if char == '=' else 1
            btn = tk.Button(
                btn_frame, text=char, font=("Helvetica", 13, "bold"),
                bg=color, fg=self.TEXT_COLOR, activebackground="#DCD0FF",
                bd=0, width=5 * colspan, height=2, highlightthickness=0,
                command=lambda c=char: self.on_button_click(c)
            )
            btn.grid(row=row, column=col, columnspan=colspan, padx=4, pady=4, sticky="nsew")

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.display_var.set("0")
        elif char == '=':
            self.calculate_result()
        else:
            if self.display_var.get() == "0" and char not in "+-*/.":
                self.expression = char
            else:
                self.expression += str(char)
            self.display_var.set(self.expression)

    def calculate_result(self):
        clean_expr = self.expression.replace(" ", "")
        
        # Trigger video on 2+2
        if clean_expr == "2+2":
            self.display_var.set("4")
            self.expression = "4"
            self.play_vlc_video()
            return

        try:
            result = eval(self.expression)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            self.display_var.set(str(result))
            self.expression = str(result)
        except Exception:
            self.display_var.set("Error")
            self.expression = ""

    def play_vlc_video(self):
        """Launches the video in FULLSCREEN using VLC Media Player directly."""
        vlc_path = r"C:\Program Files\VideoLAN\VLC\vlc.exe"
        vlc_path_x86 = r"C:\Program Files (x86)\VideoLAN\VLC\vlc.exe"
        video_path = os.path.abspath(self.VIDEO_FILE)

        # Fullscreen + play and close flags
        flags = ["--fullscreen", "--play-and-exit"]

        if os.path.exists(vlc_path):
            subprocess.Popen([vlc_path] + flags + [video_path])
        elif os.path.exists(vlc_path_x86):
            subprocess.Popen([vlc_path_x86] + flags + [video_path])
        else:
            # Fallback if VLC is not in default path
            os.startfile(video_path)

if __name__ == "__main__":
    root = tk.Tk()
    app = MinimalistLavenderCalculator(root)
    root.mainloop()