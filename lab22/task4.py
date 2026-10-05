from pathlib import Path


def main():
    script_dir = Path(__file__).resolve().parent

    folder = script_dir / "my_files"
    folder.mkdir(exist_ok=True)

    texts = [
        "Python is my favorite programming language.",
        "I study information systems and technologies.",
        "I am learning programming.",
        "This is my laboratory work.",
        "Python is simple and useful.",
        "I use VS Code for programming.",
        "Files can store information.",
        "A text file contains useful data.",
        "Programming is an important IT skill.",
        "I want to improve my programming skills."
    ]

    for i in range(10):
        file = folder / f"file{i + 1}.txt"
        file.write_text(texts[i], encoding="utf-8")

    binary_file = folder / "data.bin"

    with binary_file.open("wb") as file:
        file.write(b"Vlad Kudryk - IT-32")

    with binary_file.open("rb") as file:
        data = file.read()

    print("catalog:", folder)
    print()
    print("files:")

    total_size = 0

    for file in sorted(folder.iterdir()):
        if file.is_file():
            size = file.stat().st_size
            total_size += size

            print(file.name, "-", size, "bytes")

    print()
    print("number of files:", 11)
    print("total size:", total_size, "bytes")
    print("binary file data:", data)


main()