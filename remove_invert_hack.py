import os

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # The block looks like:
    # <style>
    #   html.light { filter: invert(1) hue-rotate(180deg); }
    #   html.light img, html.light video { filter: invert(1) hue-rotate(180deg); }
    # </style>
    
    import re
    content = re.sub(
        r'<style>\s*html\.light \{ filter: invert\(1\) hue-rotate\(180deg\); \}\s*html\.light img, html\.light video \{ filter: invert\(1\) hue-rotate\(180deg\); \}\s*</style>',
        '',
        content,
        flags=re.DOTALL
    )
    
    # In case there's another variant of it
    content = re.sub(
        r'<style>\s*html\.light\s*\{\s*filter:\s*invert.*?</style>',
        '',
        content,
        flags=re.DOTALL
    )
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

