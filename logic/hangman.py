import random
import os
import sys


def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


def load_words(filename="word_lists/hangman_words.txt"):
    path = resource_path(filename)
    with open(path, "r") as f:
        return [line.strip().upper() for line in f if line.strip()]


def start_game():
    words = load_words()
    word = random.choice(words).upper()
    guessed_letters = []
    attempts = 6
    return word, guessed_letters, attempts


def make_guess(word, guessed_letters, attempts, guess):
    guess = guess.upper()

    if not guess.isalpha() or len(guess) != 1:
        return guessed_letters, attempts, "Enter a single letter!"

    if guess in guessed_letters:
        return guessed_letters, attempts, "Already guessed!"

    guessed_letters.append(guess)

    if guess not in word:
        attempts -= 1

    return guessed_letters, attempts, ""


def get_display_word(word, guessed_letters):
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )


def is_won(word, guessed_letters):
    return all(letter in guessed_letters for letter in word)


def is_lost(attempts):
    return attempts <= 0