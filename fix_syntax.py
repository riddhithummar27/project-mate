import os

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('</div>v>\n </div>', '</div>\n')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
