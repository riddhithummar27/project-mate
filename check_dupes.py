import os

for file in os.listdir("."):
    if file.endswith(".html"):
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
            count = content.count("navThemeToggle")
            print(f"{file}: {count}")
