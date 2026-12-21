import os

LINE = "Dad: 'Your mother says hi. Also the Wi-Fi is broken. Also this is your mother, your father lost his phone in the fridge.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
