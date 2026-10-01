import os

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

target = '<a class="tactile-btn px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high rounded-full transition-all" data-path="squad-chat" href="squad-chat.html">Squad Chat</a>'

if target in content:
    content = content.replace(target, '')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Removed duplicate squad chat link.")
else:
    print("Could not find duplicate link.")
