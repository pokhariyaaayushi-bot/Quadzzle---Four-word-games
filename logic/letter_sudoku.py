import os
import sys
import random

def resource_path(relative_path):
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

PUZZLE_FILE = "word_lists/sudoku_letters.txt"

def load_puzzles():
    puzzles = []
    path = resource_path(PUZZLE_FILE)
    with open(path,"r") as f:
        current = []
        for line in f:
            line = line.strip()
            if line == "":
                if current:
                    puzzles.append(current)
                    current = []
            else:
                current.append(line.split())
        if current:
            puzzles.append(current)
    return puzzles