import os

# The alarm clock speaks for itself: buried under a pillow, it
# treats the bed like a mine shaft and demands a canary first.
LINE = "I refused to ring because you buried me alive under a pillow, and my union requires a canary before any further mining."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 280, len(LINE)
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.count(".") == 1, "exactly one sentence"
assert LINE.endswith("mining."), "the mining punchline lands last"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
