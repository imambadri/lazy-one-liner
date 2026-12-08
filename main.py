import os

LINE = "I planned to do nothing today, but that felt like too much commitment, so I postponed it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
