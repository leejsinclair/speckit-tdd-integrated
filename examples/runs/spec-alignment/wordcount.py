import argparse
import sys


def main():
    parser = argparse.ArgumentParser(description="Count the words in a file.")
    parser.add_argument("path")
    path = parser.parse_args().path
    try:
        with open(path, encoding="utf-8") as handle:
            print(len(handle.read().split()))
    except FileNotFoundError:
        print(f"wordcount: no such file: {path}", file=sys.stderr)
        return 1
    return 0


sys.exit(main())
