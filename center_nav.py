import os
import re

for file in os.listdir("."):
    if file.endswith(".html"):
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
            
        original_content = content
        
        # Look for the nav container:
        # <div class="hidden xl:flex items-center bg-surface-container/70 ...
        # and add 'absolute left-1/2 -translate-x-1/2' so it centers perfectly.
        
        # Note: sometimes it might already have it or we need to be careful with exact replacement.
        nav_container_pattern = r'(<div class=")(hidden xl:flex items-center bg-surface-container/70)'
        replacement = r'\1absolute left-1/2 -translate-x-1/2 \2'
        
        if 'absolute left-1/2 -translate-x-1/2 hidden xl:flex' not in content:
            content = re.sub(nav_container_pattern, replacement, content)
            
        if content != original_content:
            with open(file, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Centered nav bar in {file}")
