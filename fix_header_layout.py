import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # The right side of the header currently looks like:
    # <div class="flex items-center gap-space-xs justify-end"><button id="navThemeToggle" ...><span class="material-symbols-outlined text-[18px]">light_mode</span></button><button class="tactile-btn flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high rounded-full transition-all text-on-surface-variant hover:text-on-surface shadow-[0_2px_8px_rgba(0,0,0,0.25)] border border-outline-variant/20" type="button"><span class="material-symbols-outlined text-[18px]">search</span><span class="hidden 2xl:inline font-label-sm text-label-sm tracking-wider uppercase">Quick Search</span><kbd class="hidden md:inline px-1.5 py-0.5 rounded bg-surface-container-highest text-on-surface text-[10px] font-label-sm">⌘K</kbd></button><div class="flex items-center gap-2 px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl rounded-full shadow-[0_2px_8px_rgba(0,0,0,0.25)] border border-outline-variant/20"><span class="relative flex h-2 w-2"><span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-tertiary opacity-75"></span><span class="relative inline-flex rounded-full h-2 w-2 bg-tertiary"></span></span><span class="font-label-sm text-label-sm tracking-wider uppercase text-on-surface-variant hidden 2xl:inline">82% Healthy</span></div><a href="login.html" ...>
    
    # We want to replace the right section to be sleek and compact like the design:
    new_right_section = '''<div class="flex items-center gap-2 justify-end">
<button id="navThemeToggle" class="w-10 h-10 rounded-full bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high flex items-center justify-center border border-white/10 transition-all text-on-surface" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>
<button class="flex items-center gap-2 px-3 py-2 bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high rounded-full transition-all text-on-surface-variant hover:text-on-surface border border-white/10" type="button"><span class="material-symbols-outlined text-[18px]">search</span><kbd class="hidden md:inline font-mono text-[10px] text-on-surface">⌘K</kbd></button>
<div class="w-10 h-10 flex items-center justify-center bg-surface-container/80 backdrop-blur-xl rounded-full border border-white/10"><span class="relative flex h-2 w-2"><span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-tertiary opacity-75"></span><span class="relative inline-flex rounded-full h-2 w-2 bg-tertiary"></span></span></div>
<a href="login.html" class="w-10 h-10 rounded-full bg-primary flex items-center justify-center shadow-[0_0_12px_rgba(208,188,255,0.35)] hover:scale-105 transition-transform"><span class="material-symbols-outlined text-on-primary text-[18px]">person</span></a>
</div></div></header>'''

    # Use regex to find the start of the right section and replace to the end of header
    pattern = r'<div class="flex items-center gap-space-xs justify-end">.*?</header>'
    content = re.sub(pattern, new_right_section, content, flags=re.DOTALL)
    
    # Also add whitespace-nowrap to the nav container so items don't wrap to multiple lines!
    content = content.replace('<nav class="flex items-center gap-1"', '<nav class="flex items-center gap-1 whitespace-nowrap"')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

