from typing import List

from functions.run_python_file import run_python_file


def main():
    cwd = "calculator"

    tests: List[tuple[str, List[str] | None]] = [
        ("main.py", None),
        ("main.py", ["3 + 5"]),
        ("tests.py", None),
        ("../main.py", None),
        ("nonexistent.py", None),
        ("lorem.txt", None),
    ]

    for file, args in tests:
        print(f'run "{file}"' + (f" {args}" if args else "") + ":")
        print(run_python_file(cwd, file, args), "\n")


if __name__ == "__main__":
    main()
