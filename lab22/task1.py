from pathlib import Path


def main():
    script = Path(__file__).resolve()
    script_dir = script.parent

    print("cwd:", Path.cwd())
    print("script:", script)
    print("script dir:", script_dir)
    print("home:", Path.home())

    data = script_dir / "data"
    reports = script_dir / "reports"
    backups = script_dir / "backups"

    data.mkdir(exist_ok=True)
    reports.mkdir(exist_ok=True)
    backups.mkdir(exist_ok=True)

    profile = data / "profile.txt"

    profile.write_text(
        "name: Vlad\n"
        "surname: Kudryk\n"
        "group: ІТ-32\n"
        "year: 2009\n"
        "language: Python\n",
        encoding="utf-8"
    )

    print()
    print("profile path:", profile.resolve())
    print("relative:", profile.relative_to(script_dir))
    print("name:", profile.name)
    print("stem:", profile.stem)
    print("suffix:", profile.suffix)
    print("parent:", profile.parent.name)
    print("size:", profile.stat().st_size, "bytes")

    print()
    print("project tree:")

    for folder in [data, reports, backups]:
        print(" ", folder.name + "/")

    print("   profile.txt")


main()