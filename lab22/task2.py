from pathlib import Path
from datetime import datetime


def count_runs(path):
    if not path.exists():
        return 0

    lines = path.read_text(encoding="utf-8").splitlines()

    count = 0

    for line in lines:
        if line.strip():
            count += 1

    return count


def add_run(path, number):
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with path.open("a", encoding="utf-8") as file:
        file.write(f"{number};{stamp};Vlad Kudryk\n")


def show_history(path, last=3):
    lines = path.read_text(encoding="utf-8").splitlines()

    print("runs so far:", len(lines))
    print("last runs:")

    for line in lines[-last:]:
        number, stamp, name = line.split(";")
        print(f"  #{number}  {stamp}  {name}")

    first = lines[0].split(";")
    print("first run was at", first[1])


def main():
    script_dir = Path(__file__).resolve().parent
    data = script_dir / "data"
    data.mkdir(exist_ok=True)

    path = data / "runs.log"

    number = count_runs(path) + 1

    if number == 1:
        print("File runs.log was just created.")

    add_run(path, number)

    print(f"Hello, Vlad Kudryk! This is run number {number}.")
    show_history(path)


main()