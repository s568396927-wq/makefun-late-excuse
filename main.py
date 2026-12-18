# One-line entry: writes the line to /output/entry.txt
import os
TEXT = 'My GPS and I had a disagreement about which one of us was lost, and it took two hours to settle it in court.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
