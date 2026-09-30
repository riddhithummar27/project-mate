import os
import re

html_files = ['overview.html', 'index.html']

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # The exact span to remove
    target = r'<span class="font-label-md text-label-md uppercase tracking-wider text-on-surface font-bold mt-4">Arch 402 / Hyperion Pavilion</span>'
    content = re.sub(target, '', content)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Removed 'Arch 402 / Hyperion Pavilion' text!")
