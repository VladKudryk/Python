from pathlib import Path
import sys
import shutil


def main():
    print("Vlad Kudryk, ІТ-32")

    args = sys.argv[1:]
    force = False

    if "--force" in args:
        force = True
        args.remove("--force")

    if len(args) != 2:
        print("usage: python task2.py [--force] <source> <destination>")
        return 2

    source = Path(args[0])
    destination = Path(args[1])

    try:
        if not source.exists():
            raise FileNotFoundError

        if source.is_dir():
            raise IsADirectoryError

        if destination.exists() and destination.is_dir():
            raise IsADirectoryError

        if destination.exists() and not force:
            print(
                f"error: {destination} already exists, "
                f"use --force to overwrite",
                file=sys.stderr
            )
            return 1

        if source.resolve() == destination.resolve():
            print(
                "error: source and destination are the same file",
                file=sys.stderr
            )
            return 1

        if not destination.parent.exists():
            print(
                f"error: destination folder {destination.parent} not found",
                file=sys.stderr
            )
            return 1

        shutil.copyfile(source, destination)

        print(f"copied: {source} -> {destination}")
        return 0

    except FileNotFoundError:
        print(
            f"error: source {source} not found",
            file=sys.stderr
        )
        return 1

    except IsADirectoryError:
        if source.is_dir():
            print(
                f"error: source {source} is a directory, not a file",
                file=sys.stderr
            )
        else:
            print(
                f"error: destination {destination} is a directory, not a file",
                file=sys.stderr
            )
        return 1


exit(main())