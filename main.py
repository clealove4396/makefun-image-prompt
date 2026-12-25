"""Write a reusable two-line image prompt entry (at most 140 characters)."""

import os

LINE_1 = (
    "[subject] off-center, eye-level, soft side light, "
    "one long cast shadow, visible texture, muted colors"
)
LINE_2 = "Detail: one long cast shadow."
ENTRY = f"{LINE_1}\n{LINE_2}\n"

BANNED = (
    "stunning",
    "beautiful",
    "realistic",
    "8k",
    "masterpiece",
    "highly detailed",
)


def validate(entry: str) -> None:
    lines = entry.splitlines()
    assert len(lines) == 2, "entry must be exactly two lines"
    assert "[subject]" in lines[0], "line 1 must keep the [subject] placeholder"
    assert lines[1].startswith("Detail:"), "line 2 must start with 'Detail:'"
    assert entry.endswith("\n"), "entry must end with a newline"
    assert len(entry) <= 140, f"entry is {len(entry)} characters, over the 140 limit"
    lowered = entry.lower()
    for word in BANNED:
        assert word not in lowered, f"banned hype word present: {word}"


def write_entry(entry: str) -> str:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(entry)
        return path
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(entry)
        return path


def main() -> None:
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY, end="")
    print(f"Wrote {len(ENTRY)} characters (limit 140) to {path}")


if __name__ == "__main__":
    main()
