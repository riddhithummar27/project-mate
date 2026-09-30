import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

new_right_nav = '''<div class="flex items-center gap-2 justify-end">
  <button id="navThemeToggle" class="w-10 h-10 rounded-full bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high flex items-center justify-center border border-white/10 transition-all text-on-surface" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>
  <button class="flex items-center gap-2 px-3 py-2 bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high rounded-full transition-all text-on-surface-variant hover:text-on-surface border border-white/10" type="button"><span class="material-symbols-outlined text-[18px]">search</span><span class="font-label-sm font-medium">Search</span><kbd class="hidden md:inline font-mono text-[10px] text-on-surface opacity-60">⌘K</kbd></button>
  <button class="w-10 h-10 flex items-center justify-center bg-surface-container/80 backdrop-blur-xl rounded-full border border-white/10 relative hover:bg-surface-container-high transition-all text-on-surface" title="Notifications">
    <span class="material-symbols-outlined text-[18px]">notifications</span>
    <span class="absolute top-2 right-2 flex h-2 w-2">
      <span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-tertiary opacity-75"></span>
      <span class="relative inline-flex rounded-full h-2 w-2 bg-tertiary"></span>
    </span>
  </button>
  <a href="login.html" class="pl-1 pr-4 py-1 rounded-full bg-primary flex items-center gap-2 shadow-[0_0_12px_rgba(208,188,255,0.35)] hover:scale-105 transition-transform">
    <div class="w-8 h-8 rounded-full bg-on-primary/20 flex items-center justify-center">
      <span class="material-symbols-outlined text-on-primary text-[16px]">person</span>
    </div>
    <span class="font-label-sm text-on-primary font-bold tracking-wide">Riddhi</span>
  </a>
</div>'''

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the right nav div
    # It starts with <div class="flex items-center gap-2 justify-end">
    # and ends at </div></div></header>
    pattern = r'<div class="flex items-center gap-2 justify-end">.*?</div></div></header>'
    replacement = new_right_nav + '</div></header>'
    
    content = re.sub(pattern, replacement, content, flags=re.DOTALL)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated right side of header!")
