from pathlib import Path
from datetime import datetime
import sys


NAME = "Vlad Kudryk"
GROUP = "ІТ-32"


def read_file(file):
    try:
        text = file.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: {file} not found", file=sys.stderr)
        return None, []
    except IsADirectoryError:
        print(f"error: {file} is a directory", file=sys.stderr)
        return None, []
    except UnicodeDecodeError:
        print(f"error: {file} is not UTF-8", file=sys.stderr)
        return None, []
    except PermissionError:
        print(f"error: {file} permission denied", file=sys.stderr)
        return None, []

    expenses = []
    bad = []

    for number, line in enumerate(text.splitlines(), 1):
        if not line or line.startswith("#"):
            continue

        parts = line.split(";")

        if len(parts) != 4:
            bad.append(f"line {number}: expected 4 fields")
            continue

        date, category, amount, note = parts

        try:
            datetime.strptime(date, "%Y-%m-%d")
            amount = float(amount)
        except ValueError:
            bad.append(f"line {number}: bad data")
            continue

        if amount <= 0:
            bad.append(f"line {number}: amount must be positive")
            continue

        expenses.append([date, category, amount, note])

    return expenses, bad


def show_bad(bad):
    if bad:
        print(f"skipped {len(bad)} bad line(s):", file=sys.stderr)

        for line in bad:
            print(" ", line, file=sys.stderr)


def add(file):
    if len(sys.argv) < 6:
        print("usage: python task3.py add <date> <category> <amount> <note>")
        return 2

    date = sys.argv[2]
    category = sys.argv[3]
    amount_text = sys.argv[4]
    note = " ".join(sys.argv[5:])

    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(amount_text)
    except ValueError:
        print("error: bad data", file=sys.stderr)
        print("nothing was added", file=sys.stderr)
        return 1

    if amount <= 0:
        print("error: amount must be positive", file=sys.stderr)
        print("nothing was added", file=sys.stderr)
        return 1

    try:
        with file.open("a", encoding="utf-8") as f:
            f.write(f"{date};{category};{amount:.2f};{note}\n")
    except FileNotFoundError:
        print(f"error: {file} not found", file=sys.stderr)
        return 1
    except IsADirectoryError:
        print(f"error: {file} is a directory", file=sys.stderr)
        return 1
    except PermissionError:
        print(f"error: {file} permission denied", file=sys.stderr)
        return 1

    print(f"added: {date} {category} {amount:.2f} ({note})")
    return 0


def list_expenses(file):
    expenses, bad = read_file(file)

    if expenses is None:
        return 1

    print(f"{'date':<12}{'category':<12}{'amount':>8}  note")

    total = 0

    for date, category, amount, note in expenses:
        print(f"{date:<12}{category:<12}{amount:>8.2f}  {note}")
        total += amount

    print(f"{len(expenses)} records, total {total:.2f}")

    show_bad(bad)
    return 0


def report(file):
    expenses, bad = read_file(file)

    if expenses is None:
        return 1

    if not expenses:
        print("error: nothing to report, no valid records",
              file=sys.stderr)
        return 1

    total = sum(x[2] for x in expenses)

    print(f"Expenses report for {NAME} ({GROUP})")
    print(f"Records: {len(expenses)}")
    print(f"Total: {total:.2f}")

    show_bad(bad)
    return 0


def main():
    print(f"{NAME}, {GROUP}")

    file = Path(__file__).resolve().parent / "data" / "expenses.csv"

    if len(sys.argv) < 2:
        print("usage: python task3.py add <date> <category> <amount> <note>",
              file=sys.stderr)
        print("       python task3.py list", file=sys.stderr)
        print("       python task3.py report", file=sys.stderr)
        return 2

    command = sys.argv[1]

    if command == "add":
        return add(file)

    if command == "list":
        return list_expenses(file)

    if command == "report":
        return report(file)

    print(f"error: unknown command {command}", file=sys.stderr)
    return 2


exit(main())