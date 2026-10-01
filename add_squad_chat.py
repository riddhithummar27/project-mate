import os

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

squad_chat_link = '<a class="tactile-btn px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high rounded-full transition-all" data-path="squad-chat" href="squad-chat.html">Squad Chat</a>'

# Find the end of the navigation in command-hub.html and insert Squad Chat
# Look for <a class="tactile-btn px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high rounded-full transition-all" data-path="emergency-sos" href="emergency-sos.html">Emergency SOS</a>
target_str = '<a class="tactile-btn px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high rounded-full transition-all" data-path="emergency-sos"'

if target_str in content:
    content = content.replace(target_str, squad_chat_link + '\n' + target_str)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Added Squad Chat link to command-hub.html!")
else:
    print("Could not find emergency sos link. Trying regex.")
    import re
    pattern = re.compile(r'(<a[^>]+data-path="emergency-sos"[^>]*>Emergency SOS</a>)', re.DOTALL)
    if pattern.search(content):
        content = pattern.sub(squad_chat_link + r'\n\1', content)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Added Squad Chat link using regex!")
    else:
        print("Still couldn't find the nav bar.")
