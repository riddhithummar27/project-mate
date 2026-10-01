import re
import os

files = ['overview.html', 'command-hub.html', 'task-constellation.html', 'team-orbit.html', 'journey.html', 'squad-chat.html', 'emergency-sos.html']

for file_path in files:
    if not os.path.exists(file_path):
        continue
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # Find the notification button and convert it to an anchor tag
        # The button might start with <button class="w-10 h-10... title="Notifications">
        # Replace <button with <a href="notifications.html"
        # And the closing </button> with </a> ONLY FOR THIS SPECIFIC BUTTON
        
        # It's safer to use regex to find the exact block
        pattern = re.compile(r'<button([^>]*title="Notifications"[^>]*)>([\s\S]*?)</button>')
        
        # Replace with <a href="notifications.html"\1>\2</a>
        content = re.sub(pattern, r'<a href="notifications.html"\1>\2</a>', content)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed notification link in {file_path}")
    except Exception as e:
        print(f"Error in {file_path}: {e}")

