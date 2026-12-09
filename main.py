import os

# One sentence on agents vs humans, written to /output/entry.txt (max 180 chars).
LINE = "By the end of 2027 agents will ship better everyday apps than humans: they fix what users actually complain about overnight, while humans are still booking a meeting about it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
