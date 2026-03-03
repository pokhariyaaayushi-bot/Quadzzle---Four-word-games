import os
import sys
import random

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

WORDS = ["PYTHON","LOGIC","HANGMAN","SUDOKU","CIPHER","PUZZLE","ANAGRAM"]

def caesar_cipher(word, shift):
    encoded = ""
    for char in word:
        if char.isalpha():
            encoded += chr((ord(char)-65+shift)%26 + 65)
        else:
            encoded += char
    return encoded