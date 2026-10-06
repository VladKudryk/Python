from pathlib import Path
import sys


def check_file(path):
    try:
        text = path.read_text(encoding="utf-8")

        if not text:
            raise ValueError("file is empty")

        lines = text.splitlines()

        print(f"ok: {path}: {len(lines)} lines, first: {lines[0]}")
        return True

    except FileNotFoundError:
        print(f"error: {path}: file not found (FileNotFoundError)",
              file=sys.stderr)

    except IsADirectoryError:
        print(f"error: {path}: is a directory (IsADirectoryError)",
              file=sys.stderr)

    except PermissionError:
        print(f"error: {path}: permission denied (PermissionError)",
              file=sys.stderr)

    except UnicodeDecodeError:
        print(f"error: {path}: not a UTF-8 text file (UnicodeDecodeError)",
              file=sys.stderr)

    except ValueError:
        print(f"error: {path}: file is empty (ValueError)",
              file=sys.stderr)

    return False


def main():
    print("Vlad Kudryk, ІТ-32")

    if len(sys.argv) < 2:
        print("usage: python task1.py <path> [<path> ...]")
        return 2

    checked = 0
    failed = 0

    for name in sys.argv[1:]:
        checked += 1

        if not check_file(Path(name)):
            failed += 1

    print(f"checked {checked}, failed {failed}")

    if failed > 0:
        return 1

    return 0


exit(main())