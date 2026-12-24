"""Unsent text, 203 chars / 205 bytes (cap 240 characters).

One sentence only. Object-evidence skeleton: the blue mug left in
March, tea made in it twice this week, two cups set out again. The
final clause is an already-happened fact: at 7:12 this morning the
sender drank from the other person's cup.
"""
import os

LINE = (
    "Hey, I still have the blue mug you left on my counter in March, "
    "and I've made tea in it twice this week, so come get it before "
    "Sunday \u2014 at 7:12 this morning I set out two cups again and "
    "drank from yours."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        try:
            os.chmod(path, 0o644)
        except PermissionError:
            pass
    print(LINE)


if __name__ == "__main__":
    assert len(LINE) == 203 and len(LINE.encode("utf-8")) == 205
    assert len(LINE) <= 240
    assert "\n" not in LINE and LINE.count(".") == 1  # one sentence only
    main()
