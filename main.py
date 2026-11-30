# The Funniest Thing Your Washing Machine Would Say (u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
# Writes the one-line entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 280 UTF-8 characters, not only whitespace.
import os

TEXT = "You put in two socks and expect two socks back? I run a wash, not a miracle service. One sock per load is my fee, and frankly, I have earned it."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
