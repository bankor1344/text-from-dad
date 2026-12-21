import os

# Text from dad, revised so the mother reveal hits at the end.
LINE = "Dad: 'Your mother says hi. The Wi-Fi is broken. Also, this is your mother — Dad lost his phone in the fridge.'"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE.strip())
print(LINE)
