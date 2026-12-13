import os

LINE = "My neighbor's rooster learned my alarm tone and now sits on my windowsill negotiating snooze terms at 5 a.m."


def main():
    # Write exactly one late excuse line to entry.txt in the harness output dir.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
