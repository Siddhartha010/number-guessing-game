import os
import string
from collections import Counter

def safe_path(filepath):
    base = os.path.abspath(os.getcwd())
    resolved = os.path.abspath(filepath)
    if not resolved.startswith(base):
        raise ValueError(f"Access denied: '{filepath}' is outside the allowed directory.")
    return resolved

def count_words(filepath):
    with open(safe_path(filepath), "r") as f:
        text = f.read().lower()

    words = text.translate(str.maketrans("", "", string.punctuation)).split()
    return Counter(words)

def display_results(counter, top_n=10):
    total = sum(counter.values())
    unique = len(counter)
    print(f"\n=== Word Counter Results ===")
    print(f"Total words : {total}")
    print(f"Unique words: {unique}")
    print(f"\nTop {top_n} most frequent words:")
    print(f"{'Word':<20} {'Count':>5}  {'Frequency':>10}")
    print("-" * 40)
    for word, count in counter.most_common(top_n):
        print(f"{word:<20} {count:>5}  {count/total*100:>9.1f}%")

def main():
    filepath = input("Enter the path to a text file (or press Enter for 'sample.txt'): ").strip()
    if not filepath:
        filepath = "sample.txt"

    try:
        counter = count_words(filepath)
        display_results(counter)
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
    except ValueError as e:
        print(e)

if __name__ == "__main__":
    main()
