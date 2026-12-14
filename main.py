import os

TEXT = "Pocket Lint Appreciation Day: rescue the tiny fuzz from your coat pocket, name it, and carry it like a lucky pet."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
