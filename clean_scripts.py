import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Clean up the broken script blocks from my bad regex
    # Variant 1:
    content = re.sub(
        r'<script>\s*\(function\(\)\{\s*const htmlEl = document\.documentElement;\s*\}\);\s*\)\(\);\s*</script>',
        '',
        content,
        flags=re.DOTALL
    )

    # Variant 2 (maybe some files have the full old script)
    content = re.sub(
        r'<script>\s*\(function\(\)\{\s*const htmlEl = document\.documentElement;\s*const themeToggles.*?\)\(\);\s*</script>',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Check if there are any other broken theme scripts
    # I'll just remove all <script>...navThemeToggle...</script> blocks EXCEPT the last one!
    scripts = re.findall(r'<script.*?</script>', content, flags=re.DOTALL)
    
    theme_scripts = [s for s in scripts if 'navThemeToggle' in s]
    
    # If there are multiple theme scripts, remove all but the last one (which is my good one)
    if len(theme_scripts) > 1:
        for s in theme_scripts[:-1]:
            content = content.replace(s, '')
            
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Cleaned up {file}")

