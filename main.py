import os
from pathlib import Path

LINE = "Fixed: rain no longer falls upwards in Scotland. Regression: it now falls sideways. Known issue: the sun still has no off switch."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

main()

# Gate self-check: fix + regression + known issue, all three beats.
assert LINE.startswith("Fixed:") and "Regression:" in LINE and "Known issue:" in LINE
