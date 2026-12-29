import os

LINE = "Monday ate my alarm, chewed through my snooze button, and still had room for my motivation."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)




