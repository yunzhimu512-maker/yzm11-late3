import os

ENTRY = "I left on time, but my front door and I had a staring contest over whether I had locked it, and it won twice."

target = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(target, "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
