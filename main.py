from pathlib import Path

# Under 25 words, fired off to the boss two hours late:
# Grandma escalated to the church ladies, prayers included.
LINE = (
    "Boss, Grandma told the church ladies I'm 'very busy.' "
    "They prayed by name. I slept through it. There in 20."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("line must be 1 to 180 characters")
    if len(LINE.split()) >= 25:
        raise ValueError("message must stay under 25 words")
    if "church ladies" not in LINE or "prayed by name" not in LINE:
        raise ValueError("the escalation is the excuse")
    if not LINE.endswith("There in 20."):
        raise ValueError("boss needs the ETA")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
