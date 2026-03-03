import tkinter as tk
import random
from logic import cipherquest

BG_COLOR = "#2b2b2b"
FG_COLOR = "#ffffff"
BTN_BG = "#444444"
BTN_FG = "#ffffff"
ENTRY_BG = "#3c3f41"
ENTRY_FG = "#ffffff"

score = 0

def start_cipher_gui():
    window = tk.Toplevel()
    window.title("CipherQuest")
    window.geometry("500x400")
    window.configure(bg=BG_COLOR)

    word = random.choice(cipherquest.WORDS)
    shift = random.randint(1,5)
    encoded_word = cipherquest.caesar_cipher(word, shift)

    tk.Label(window, text="CipherQuest - Word Decoder", font=("Arial", 14, "bold"), bg=BG_COLOR, fg=FG_COLOR).pack(pady=10)
    tk.Label(window, text=f"Encoded Word: {encoded_word} (shift={shift})", font=("Arial", 16), bg=BG_COLOR, fg=FG_COLOR).pack(pady=10)

    entry = tk.Entry(window, bg=ENTRY_BG, fg=ENTRY_FG, font=("Arial", 14))
    entry.pack(pady=10)
    result = tk.Label(window, text="", bg=BG_COLOR, fg=FG_COLOR)
    result.pack(pady=10)

    attempts = {"count":3}

    def check_guess():
        guess = entry.get().upper()
        entry.delete(0, tk.END)
        global score
        nonlocal word

        if guess == word:
            score += 10
            result.config(text=f"Correct! Score: {score}")
        else:
            attempts["count"] -= 1
            if attempts["count"] == 0:
                result.config(text=f"Out of attempts! Word was: {word}")
            else:
                result.config(text=f"Incorrect! Attempts left: {attempts['count']}")

    tk.Button(window, text="Guess", command=check_guess, bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=10)
    tk.Button(window, text="Close", command=window.destroy, bg=BTN_BG, fg=BTN_FG, activebackground="#555555").pack(pady=10)