import re
import os

files = ['overview.html', 'command-hub.html', 'task-constellation.html', 'team-orbit.html', 'squad-chat.html']

for file_path in files:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 1. Remove profile logout logic block
        # Look for something like:
        # const profileBtns = document.querySelectorAll('.profile-logout-btn');
        # ... until }); });
        
        pattern = re.compile(r"// Profile Logic\s+const profileBtns = document\.querySelectorAll\('\.profile-logout-btn'\);[\s\S]*?\}\);\s*\}\);", re.MULTILINE)
        content = re.sub(pattern, "", content)
        
        # 2. Change the actual button href and title
        # Replace: <a href="#" class="... profile-logout-btn" title="Click to Log out">
        # With: <a href="profile.html" class="..." title="Mission Profile">
        
        content = content.replace('href="#" class="pl-1 pr-4 py-1 rounded-full bg-primary flex items-center gap-2 shadow-[0_0_12px_rgba(208,188,255,0.35)] hover:scale-105 transition-transform profile-logout-btn" title="Click to Log out"',
                                  'href="profile.html" class="pl-1 pr-4 py-1 rounded-full bg-primary flex items-center gap-2 shadow-[0_0_12px_rgba(208,188,255,0.35)] hover:scale-105 transition-transform" title="Mission Profile"')
        
        content = content.replace('profile-logout-btn', '')
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated profile button in {file_path}")
    except Exception as e:
        print(f"Failed to update {file_path}: {e}")

