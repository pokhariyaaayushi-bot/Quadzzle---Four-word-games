import tkinter as tk
from logic import letter_sudoku
import random

BG_COLOR = "#2b2b2b"
FG_COLOR = "#ffffff"
BTN_BG = "#444444"
BTN_FG = "#ffffff"
ENTRY_BG = "#3c3f41"
ENTRY_FG = "#ffffff"

def start_sudoku_gui():
    window = tk.Toplevel()
    window.title("Letter Sudoku")
    window.geometry("550x600")
    window.configure(bg=BG_COLOR)

    tk.Label(window, text="Letter Sudoku", font=("Arial",14,"bold"), bg=BG_COLOR, fg=FG_COLOR).pack(pady=10)

    puzzles = letter_sudoku.load_puzzles()
    grid = [row[:] for row in random.choice(puzzles)]
    rows = len(grid)
    cols = len(grid[0])

    frame = tk.Frame(window, bg=BG_COLOR)
    frame.pack()

    entries = [[None]*cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            val = tk.StringVar()
            e = tk.Entry(frame, width=2, font=("Arial",16), justify="center", textvariable=val,
                         bg=ENTRY_BG, fg=ENTRY_FG)
            e.grid(row=r,column=c,padx=2,pady=2)
            if grid[r][c] != ".":
                val.set(grid[r][c])
                e.config(state="disabled")
            entries[r][c] = val

    result = tk.Label(window, text="", bg=BG_COLOR, fg=FG_COLOR)
    result.pack(pady=10)

    def check_solution():
        for r in range(rows):
            for c in range(cols):
                if entries[r][c].get().upper() != grid[r][c]:
                    result.config(text="Incorrect solution!")
                    return
        result.config(text="Congratulations! You solved it!")

    tk.Button(window, text="Check Solution", command=check_solution, bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=10)
    tk.Button(window, text="Close", command=window.destroy, bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=10)