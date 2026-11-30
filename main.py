import os
import sys

LINE = "fix: prod broke Monday morning because Friday's 'temporary' hotfix expired over the weekend and took the database down with it"


def main():
    sys.stdout.write(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
