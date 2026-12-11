import os

LINE = "The lift in my building now stops at every floor, because it says I need the exercise."

os.umask(0o022)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
