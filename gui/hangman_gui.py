import tkinter as tk
from logic import hangman
import random

BG_COLOR = "#2b2b2b"
FG_COLOR = "#ffffff"
BTN_BG = "#444444"
BTN_FG = "#ffffff"
ENTRY_BG = "#3c3f41"
ENTRY_FG = "#ffffff"

score = 0

def start_hangman_gui():
    window = tk.Toplevel()
    window.title("Hangman")
    window.geometry("500x400")
    window.configure(bg=BG_COLOR)

    words = hangman.load_words()
    word = random.choice(words)
    lives = {"count": 6}
    revealed = ["_" for _ in word]

    tk.Label(window, text="Hangman Game", font=("Arial", 14, "bold"), bg=BG_COLOR, fg=FG_COLOR).pack(pady=10)

    word_label = tk.Label(window, text=" ".join(revealed), font=("Arial", 18), bg=BG_COLOR, fg=FG_COLOR)
    word_label.pack(pady=10)

    lives_label = tk.Label(window, text=f"Lives: {lives['count']}", bg=BG_COLOR, fg=FG_COLOR)
    lives_label.pack()

    entry = tk.Entry(window, bg=ENTRY_BG, fg=ENTRY_FG, font=("Arial", 14))
    entry.pack(pady=10)

    result = tk.Label(window, text="", bg=BG_COLOR, fg=FG_COLOR)
    result.pack(pady=10)

    def check_guess():
        guess = entry.get().upper()
        entry.delete(0, tk.END)
        nonlocal word, revealed, lives
        global score

        if guess in word:
            for i, char in enumerate(word):
                if char == guess:
                    revealed[i] = guess
            word_label.config(text=" ".join(revealed))
            if "_" not in revealed:
                score += 10
                result.config(text=f"You Win! Score: {score}")
        else:
            lives["count"] -= 1
            lives_label.config(text=f"Lives: {lives['count']}")
            if lives["count"] == 0:
                result.config(text=f"Game Over! Word was {word}")

    tk.Button(window, text="Guess", command=check_guess, bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=10)
    tk.Button(window, text="Close", command=window.destroy, bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=10)