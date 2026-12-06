import os

ENTRY = (
    "$41,800 at 00:00 UTC on 8 Dec: after the 5 Dec flush to $42,000, bounces stall below the lost $46,000 "
    "floor (now supply) and traders de-risk before the 9 Dec Fed meeting, "
    "so a retest and small break of that low sits 3.3% under today's $43,243."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
