import os

CALL = (
    "BTC closes Sunday at $48,240: thin weekend books let a squeeze "
    "through $48,000 trigger $210M of short liquidations before "
    "Monday's ETF open."
)


ENTRY_NAME = "entry.txt"


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(CALL)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
