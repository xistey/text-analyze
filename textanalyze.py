import argparse
import string
from collections import Counter

def analyze(path):
    with open(path) as f: text = f.read()
    words = text.lower().translate(str.maketrans('', '', string.punctuation)).split()
    lines = text.split('\n')
    chars = len(text)
    word_count = len(words)
    line_count = len(lines)
    unique = len(set(words))
    common = Counter(words).most_common(10)
    print(f"Characters: {chars}")
    print(f"Words: {word_count}")
    print(f"Lines: {line_count}")
    print(f"Unique words: {unique}")
    print(f"Most common: {common}")

def main():
    parser = argparse.ArgumentParser(description='Analyze text files')
    parser.add_argument('file', help='Text file')
    args = parser.parse_args()
    analyze(args.file)

if __name__ == '__main__': main()