import os

LINE = "I'm sorry: I was so sure I'd found the bug that I deleted the feature that had it — and the feature was the whole app."

# The gate allows 1-200 characters; fail loudly instead of shipping an invalid entry.
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
