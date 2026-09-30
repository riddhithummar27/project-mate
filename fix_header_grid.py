import os
import re

files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw') and not f.startswith('unknown')]

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    
    # We will replace the flex header with a grid header for PERFECT centering without the flex-1 overflow issue.
    # First, let's find the header wrapper:
    # <div class="h-20 w-full max-w-[1800px] mx-auto px-gutter-mobile lg:px-margin flex items-center justify-between gap-space-sm">
    content = content.replace(
        '<div class="h-20 w-full max-w-[1800px] mx-auto px-gutter-mobile lg:px-margin flex items-center justify-between gap-space-sm">',
        '<div class="h-20 w-full max-w-[1800px] mx-auto px-gutter-mobile lg:px-margin grid grid-cols-[minmax(0,1fr)_auto_minmax(0,1fr)] items-center gap-4">'
    )
    # Just in case the px-margin is on the outside (we fixed it earlier, but let's be safe):
    content = content.replace(
        '<div class="h-20 w-full max-w-[1800px] mx-auto flex items-center justify-between gap-space-sm">',
        '<div class="h-20 w-full max-w-[1800px] mx-auto grid grid-cols-[minmax(0,1fr)_auto_minmax(0,1fr)] items-center gap-4">'
    )

    # Left column:
    # <div class="flex items-center gap-space-sm flex-1 min-w-0 justify-start">
    content = content.replace('<div class="flex items-center gap-space-sm flex-1 min-w-0 justify-start">', '<div class="flex items-center gap-space-sm justify-start overflow-hidden">')
    # Or if they were shrink-0 (from older backup)
    content = content.replace('<div class="flex items-center gap-space-sm shrink-0">', '<div class="flex items-center gap-space-sm justify-start overflow-hidden">')

    # Right column:
    # <div class="flex items-center gap-space-xs flex-1 min-w-0 justify-end">
    content = content.replace('<div class="flex items-center gap-space-xs flex-1 min-w-0 justify-end">', '<div class="flex items-center gap-space-xs justify-end">')
    # older
    content = content.replace('<div class="flex items-center gap-space-xs shrink-0">', '<div class="flex items-center gap-space-xs justify-end">')

    # Now we need to hide the text on right icons on xl (so they don't cause overflow on 1280px screens)
    # Quick Search text:
    content = content.replace('<span class="hidden sm:inline font-label-sm', '<span class="hidden 2xl:inline font-label-sm')
    
    # 82% Healthy text:
    # <span class="font-label-sm text-label-sm tracking-wider uppercase text-on-surface-variant font-medium">82% Healthy</span>
    # Wait, the exact class might vary slightly. Let's use regex.
    content = re.sub(
        r'<span class="([^"]*text-on-surface-variant[^"]*)">(\d+% Healthy)</span>',
        r'<span class="\1 hidden 2xl:inline">\2</span>',
        content
    )
    
    # Let's also reduce the padding on the nav pills to save space!
    # <a class="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full" data-path="command-hub" href="command-hub.html">
    # Replace px-space-md with px-3 xl:px-4
    content = content.replace('px-space-md py-space-xs font-label-md', 'px-3 2xl:px-4 py-1.5 font-label-md')
    content = content.replace('px-space-md py-space-xs font-label-md text-label-md', 'px-3 2xl:px-4 py-1.5 font-label-md text-label-md')

    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed grid and reduced header width on {file}")

