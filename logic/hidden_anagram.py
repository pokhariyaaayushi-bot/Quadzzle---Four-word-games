import os
import sys
import random

def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

def load_words(filename="word_lists/anagram_words.txt"):
    path = resource_path(filename)
    try:
        with open(path, "r") as f:
            return [line.strip().lower() for line in f if line.strip()]
    except:
        return ["python","puzzle","anagram","logic"]

def generate_anagram(word):
    letters = list(word)
    random.shuffle(letters)
    return "".join(letters)