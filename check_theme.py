import os

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if "navThemeToggle" in content and "addEventListener" not in content[content.find("navThemeToggle"):]:
        print(f"Missing JS listener for navThemeToggle in {file}")
    elif "navThemeToggle" in content:
        print(f"Found listener in {file}")
    else:
        print(f"No navThemeToggle in {file}")
