from pathlib import Path

# Under 25 words, fired off to the boss two hours late: the
# alarm lost the argument and moved out.
LINE = (
    "Boss, my alarm and I had a disagreement. It lost, then "
    "quietly moved out. I'm awake, negotiating with coffee, "
    "there in 20."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("line must be 1 to 180 characters")
    if len(LINE.split()) >= 25:
        raise ValueError("message must stay under 25 words")
    if "alarm" not in LINE:
        raise ValueError("the alarm takes the blame")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
