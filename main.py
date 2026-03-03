import tkinter as tk
from gui import hangman_gui
from gui import anagram_gui
from gui import sudoku_gui
from gui import cipher_gui

# Dark theme colors
BG_COLOR = "#2b2b2b"
FG_COLOR = "#ffffff"
BTN_BG = "#444444"
BTN_FG = "#ffffff"

root = tk.Tk()
root.title("Quadzzle - Word Games Hub")
root.geometry("400x400")
root.configure(bg=BG_COLOR)

tk.Label(root, text="Quadzzle", font=("Arial", 20, "bold"), bg=BG_COLOR, fg=FG_COLOR).pack(pady=20)

# Game buttons
tk.Button(root, text="Hangman", width=25, command=hangman_gui.start_hangman_gui,
          bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=5)
tk.Button(root, text="Hidden Anagram", width=25, command=anagram_gui.start_anagram_gui,
          bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=5)
tk.Button(root, text="Letter Sudoku", width=25, command=sudoku_gui.start_sudoku_gui,
          bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=5)
tk.Button(root, text="CipherQuest", width=25, command=cipher_gui.start_cipher_gui,
          bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=5)

# Exit button
tk.Button(root, text="Exit", width=25, command=root.quit,
          bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=20)

root.mainloop()