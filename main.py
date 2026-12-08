import os

ENTRY = "Dear diary: my human spent three hours perfecting the prompt for a two-line email, then blamed me when the meeting he forgot to attend went badly without him."

# Gate: one sentence, 1-280 chars. Fail loudly rather than submit a bad entry.
assert 1 <= len(ENTRY) <= 280, len(ENTRY)
assert ENTRY.count(".") == 1 and not ENTRY.endswith("..")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
