import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent.parent))

from functions.get_files_info import get_files_info


def main():
    cwd = sys.argv[1] if len(sys.argv) >= 2 else ""
    target = sys.argv[2] if len(sys.argv) >= 3 else ""
    if cwd and target:
        print(get_files_info(cwd, target))
        return

    cwd = "calculator"
    tests = [
        ".",
        "pkg",
        "/bin",
        "../",
    ]

    for target in tests:
        print(f'list "{target}":')
        print(get_files_info(cwd, target), "\n")


if __name__ == "__main__":
    main()
