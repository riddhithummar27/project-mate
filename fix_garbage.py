import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the first </html> and truncate everything after it!
    idx = content.find('</html>')
    if idx != -1:
        # Check if there is garbage
        tail = content[idx + len('</html>'):].strip()
        if tail:
            print(f"Removing garbage from {file}: {tail[:50]}")
            content = content[:idx + len('</html>')] + '\n'
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)

