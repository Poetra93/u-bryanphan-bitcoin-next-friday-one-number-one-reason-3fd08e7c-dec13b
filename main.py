import os

ENTRY = (
    "BTC $45,850 next Friday, Dec 18: a short-covering bounce on "
    "halved spot volume, with Dec 11 ETFs shedding $197m, leaves "
    "no spot bid underneath."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
