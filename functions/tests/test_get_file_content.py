import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from functions.get_file_content import get_file_content


def main():
    cwd = "calculator"

    # tests = ["lorem.txt"]
    tests = [
        "main.py",
        "pkg/calculator.py",
        "/bin/cat",
        "pkg/does_not_exist.py",
    ]

    for file in tests:
        print(f'read "{file}":')
        print(get_file_content(cwd, file), "\n")


if __name__ == "__main__":
    main()
