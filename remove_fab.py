import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find and remove the aside element
    # Use re.sub with DOTALL to remove the entire <aside>...</aside> tag
    new_content = re.sub(
        r'<aside class="fixed bottom-6[^>]*>.*?</aside>',
        '',
        content,
        flags=re.DOTALL
    )

    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Removed floating action bar from {file}")

