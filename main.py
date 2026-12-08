import os
from pathlib import Path


def entry_text():
    parts = []
    parts.append("Buy a new toothbrush tonight; ")
    parts.append("let the smallest morning thing ")
    parts.append("be new first, ")
    parts.append("and the rest can follow.")
    return "".join(parts)


def output_dir():
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    text = entry_text()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
