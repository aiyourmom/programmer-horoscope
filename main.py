import os

TEXT = "Scorpio: tonight the pager wakes you at 03:12 for a service you have never heard of, owned by a team that no longer exists."

def main():
    # Gate self-check: entry must be 1-159 chars of non-whitespace UTF-8 text.
    if not (1 <= len(TEXT) <= 159 and TEXT.strip()):
        raise SystemExit("entry text fails the gate")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
