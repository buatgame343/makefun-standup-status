import os

LINE = "Standup: yesterday I shipped, today I debug my own confidence, blockers: one shy test that only fails when the whole team is watching."

print(LINE)
if os.path.isdir("/output"):
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
