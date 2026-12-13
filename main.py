"""Write the one-line Yelp review entry."""

import os

LINE = (
    "★☆☆☆☆ Left me AFK in the boss arena 3 hours; "
    "I learned his coffee order, his divorce and his weak spot — "
    "then died when my player finally returned. Would not respawn."
)


def main() -> None:
    assert len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
