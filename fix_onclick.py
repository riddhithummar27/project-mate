import os

file_path = 'squad-chat.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('data-channel="general"', 'data-channel="general" onclick="window.switchChannel(\'general\', this)"')
content = content.replace('data-channel="design_doubts"', 'data-channel="design_doubts" onclick="window.switchChannel(\'design_doubts\', this)"')
content = content.replace('data-channel="backend_bugs"', 'data-channel="backend_bugs" onclick="window.switchChannel(\'backend_bugs\', this)"')
content = content.replace('data-channel="presentation"', 'data-channel="presentation" onclick="window.switchChannel(\'presentation\', this)"')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed SyntaxError and injected onclick")
