import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from functions.write_file import write_file


def main():
    cwd = "calculator"

    tests = [
        ("lorem.txt", "wait, this isn't lorem ipsum"),
        ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("/tmp/temp.txt", "this should not be allowed"),
    ]

    for file, content in tests:
        print(f'write "{file}" ("{content[:10]}..."):')
        print(write_file(cwd, file, content), "\n")


if __name__ == "__main__":
    main()
