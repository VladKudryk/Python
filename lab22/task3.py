from pathlib import Path
import sys


NAME = "Vlad Kudryk"
GROUP = "ІТ-32"


def get_file():
    folder = Path(__file__).resolve().parent / "data"
    folder.mkdir(exist_ok=True)

    file = folder / "expenses.csv"

    if not file.exists():
        file.write_text("# date;category;amount;note\n", encoding="utf-8")

    return file


def read_expenses(file):
    expenses = []

    lines = file.read_text(encoding="utf-8").splitlines()

    for line in lines:
        if not line or line.startswith("#"):
            continue

        parts = line.split(";")

        if len(parts) == 4:
            expenses.append([
                parts[0],
                parts[1],
                float(parts[2]),
                parts[3]
            ])

    return expenses


def usage():
    print("usage: python task3.py add <date> <category> <amount> <note>")
    print("       python task3.py list")
    print("       python task3.py report")


def add_expense(file):
    if len(sys.argv) < 6:
        print("error: add needs date, category, amount and note")
        usage()
        return

    date = sys.argv[2]
    category = sys.argv[3]
    amount = float(sys.argv[4])
    note = " ".join(sys.argv[5:])

    with file.open("a", encoding="utf-8") as f:
        f.write(f"{date};{category};{amount:.2f};{note}\n")

    print(f"added: {date} {category} {amount:.2f} ({note})")


def list_expenses(file):
    expenses = read_expenses(file)

    if not expenses:
        print("no expenses")
        return

    print(f"{'date':<12}{'category':<12}{'amount':>8}  note")

    total = 0

    for date, category, amount, note in expenses:
        print(f"{date:<12}{category:<12}{amount:>8.2f}  {note}")
        total += amount

    print()
    print(f"{len(expenses)} records, total {total:.2f}")


def make_report(expenses):
    total = sum(x[2] for x in expenses)

    categories = {}
    days = {}

    for date, category, amount, note in expenses:
        if category not in categories:
            categories[category] = [0, 0]

        categories[category][0] += 1
        categories[category][1] += amount

        if date not in days:
            days[date] = 0

        days[date] += amount

    first_date = min(x[0] for x in expenses)
    last_date = max(x[0] for x in expenses)

    lines = []

    lines.append(f"Expenses report for {NAME} ({GROUP})")
    lines.append(f"Period: {first_date} .. {last_date}")
    lines.append(f"Records: {len(expenses)}")
    lines.append("")

    lines.append(
        f"{'category':<12}{'count':>6}{'total':>12}{'share':>9}  chart"
    )
    lines.append("-" * 55)

    sorted_categories = sorted(
        categories.items(),
        key=lambda x: x[1][1],
        reverse=True
    )

    for category, data in sorted_categories:
        count = data[0]
        category_total = data[1]
        share = category_total / total * 100
        chart = "#" * int(share / 5)

        lines.append(
            f"{category:<12}{count:>6}{category_total:>12.2f}"
            f"{share:>8.1f}%  {chart}"
        )

    lines.append("-" * 55)
    lines.append(
        f"{'total':<12}{len(expenses):>6}{total:>12.2f}{100:>8.1f}%"
    )
    lines.append("")

    top_day = max(days, key=days.get)
    expensive = max(expenses, key=lambda x: x[2])
    average = total / len(days)

    lines.append(f"Top day: {top_day} ({days[top_day]:.2f})")
    lines.append(
        f"Most expensive: {expensive[1]} "
        f"{expensive[2]:.2f} ({expensive[3]})"
    )
    lines.append(f"Average per day: {average:.2f}")

    return "\n".join(lines)


def report(file):
    expenses = read_expenses(file)

    if not expenses:
        print("no expenses")
        return

    report = make_report(expenses)

    folder = Path(__file__).resolve().parent / "reports"
    folder.mkdir(exist_ok=True)

    report_file = folder / "expenses_report.txt"
    report_file.write_text(report, encoding="utf-8")

    print(report)
    print()
    print(f"report saved to: {report_file}")


def main():
    file = get_file()

    if len(sys.argv) < 2:
        usage()
        return

    command = sys.argv[1]

    if command == "add":
        add_expense(file)
    elif command == "list":
        list_expenses(file)
    elif command == "report":
        report(file)
    else:
        print(f"error: unknown command {command}")
        usage()


main()