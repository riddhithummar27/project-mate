import os
import re

files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    
    # Remove the absolute left-1/2 -translate-x-1/2 from nav pill
    content = content.replace('absolute left-1/2 -translate-x-1/2 hidden xl:flex', 'hidden xl:flex')
    
    # We need to add flex-1 min-w-0 to the left and right containers.
    # Left container: <div class="flex items-center gap-space-sm shrink-0">
    content = content.replace('<div class="flex items-center gap-space-sm shrink-0">', '<div class="flex items-center gap-space-sm flex-1 min-w-0 justify-start">')
    
    # Right container: <div class="flex items-center gap-space-xs shrink-0">
    content = content.replace('<div class="flex items-center gap-space-xs shrink-0">', '<div class="flex items-center gap-space-xs flex-1 min-w-0 justify-end">')
    
    # Make sure we don't accidentally replace something else, but these are very specific classes.
    # Also we should add flex-none to the nav pill container just to be safe.
    content = content.replace('hidden xl:flex items-center bg-surface-container/70', 'hidden xl:flex items-center bg-surface-container/70 flex-none')

    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed header layout in {file}")

