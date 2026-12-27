import os

LINE = (
    "Lovely of you to leave two drops — just enough for the next person "
    "to wash the pot, brew a fresh one, and think of you fondly through both."
)
MAX_CHARS = 180


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= MAX_CHARS, f"{len(LINE)} chars exceeds {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} chars (cap {MAX_CHARS})")
    print(LINE)


if __name__ == "__main__":
    main()
