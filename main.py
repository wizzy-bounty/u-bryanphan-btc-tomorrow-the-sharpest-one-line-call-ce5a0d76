import os

CALL = (
    "BTC closes Sunday at $48,240: thin weekend books let a squeeze "
    "through $48,000 trigger $210M of short liquidations before "
    "Monday's ETF open."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(CALL)


if __name__ == "__main__":
    main()
