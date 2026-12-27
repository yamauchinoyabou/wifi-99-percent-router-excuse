from pathlib import Path

ENTRY = "4:59 PM, Janet: I dropped your $2,400 lease at 99% the second page 14 said 'Google Fiber included'--let him finish it."


def write_entry(text: str) -> None:
    payload = text + "\n"
    for target in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            target.write_text(payload, encoding="utf-8")
            return
        except OSError:
            continue


def main() -> None:
    print(ENTRY)
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
