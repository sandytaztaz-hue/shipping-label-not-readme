from pathlib import Path

LINE = (
    "I wrote 'works on my machine' because the honest setup — clone the repo, "
    "then my laptop with its 9 uncommitted files, mystery .env, and 2018 "
    "runtime I bonded with — needed a shipping label, not a README."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        local = Path(__file__).parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
