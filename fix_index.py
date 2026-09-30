import os

with open(r"d:\ProjectMate\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Removals
removals = [
    '<span class="font-label-sm text-label-sm text-on-surface font-semibold">Team Velocity</span>',
    '<span class="font-label-sm text-[11px] text-tertiary font-bold">+28% vs. sprint mean</span>',
    '<span class="font-label-sm text-label-sm text-on-surface font-medium tracking-wide">AI Attendance System v2.4</span>',
    '<span class="font-label-sm text-[10px] text-outline uppercase tracking-wider">Final Submission</span>',
    '<span class="font-label-md text-label-md text-secondary font-bold">Deadline in 4d 12h</span>',
    '<span class="font-label-sm text-label-sm text-on-surface-variant font-medium">Next Milestone: Testing</span>'
]
for r in removals:
    if r in content:
        # replace with empty span to not break layout
        empty_span = r.split('>')[0] + '></span>'
        content = content.replace(r, empty_span)
    else:
        print(f"Could not find {r[:30]}...")

# Button replacement
btn_old = '''<button class="btn-3d group relative px-7 py-3.5 rounded-full bg-primary text-on-primary font-label-lg text-label-lg tracking-wider uppercase shadow-[0_6px_0_0_#6d3bd7,0_14px_30px_-4px_rgba(139,92,246,0.55)] flex items-center gap-2" type="button">
<span class="relative z-10">Start a Project</span>
<span class="material-symbols-outlined text-[18px] group-hover:translate-x-1.5 transition-transform duration-200 relative z-10">bolt</span>
<div class="absolute inset-0 rounded-full bg-[radial-gradient(circle_at_top,rgba(255,255,255,0.3),transparent_50%)] opacity-0 group-hover:opacity-100 transition-opacity"></div>
</button>'''

# Let's dynamically find the exact start a project button
import re
btn_match = re.search(r'<button[^>]*?bg-primary text-on-primary[^>]*?>[\s\S]*?<span>Start a Project</span>[\s\S]*?</button>', content)
if not btn_match:
    # Alternative format from 8f21640
    btn_match = re.search(r'<button([^>]*?bg-primary text-on-primary[^>]*?)>([\s\S]*?Start a Project[\s\S]*?)<\/button>', content)
    
if btn_match:
    original = btn_match.group(0)
    # Replace button with a, and type="button" with href
    new_btn = original.replace('<button', '<a')
    new_btn = new_btn.replace('</button>', '</a>')
    new_btn = new_btn.replace('type="button"', 'href="command-hub.html"')
    content = content.replace(original, new_btn)
else:
    print("Could not find start project button!")

# Make H1 horizontal
h1_old = 'class="flex flex-col font-display-xl'
h1_new = 'class="flex flex-row flex-wrap gap-x-6 font-display-xl'
if h1_old in content:
    content = content.replace(h1_old, h1_new)
else:
    # alternative
    if 'flex flex-col' in content and 'hero-3d-text' in content:
        pass # we will do regex
    print("Could not find h1 flex flex-col")

# Bottom SOS bar
bar_match = re.search(r'<aside class="fixed bottom-6[\s\S]*?</aside>', content)
if bar_match:
    content = content.replace(bar_match.group(0), '')
else:
    print("SOS bar not found")

# Theme toggle button
theme_btn = '<button id="navThemeToggle" class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(255,255,255,0.1)] border border-white/10 cursor-pointer hover:scale-110 transition-transform text-on-surface ml-2 mr-2" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>'

# Insert before Quick Search button
quick_search = '<button class="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80'
if quick_search in content and theme_btn not in content:
    content = content.replace(quick_search, theme_btn + quick_search)
else:
    print("Could not find quick search or theme btn already present")

# JS script
js_script = '''<script>
document.addEventListener('DOMContentLoaded', () => {
    const htmlEl = document.documentElement;
    const navBtn = document.getElementById('navThemeToggle');
    if (!navBtn) return;
    const currentTheme = localStorage.getItem('theme') || 'dark';
    if (currentTheme === 'light') {
        htmlEl.classList.remove('dark');
        htmlEl.classList.add('light');
    } else {
        htmlEl.classList.add('dark');
        htmlEl.classList.remove('light');
    }
    navBtn.addEventListener('click', () => {
        if (htmlEl.classList.contains('dark')) {
            htmlEl.classList.remove('dark');
            htmlEl.classList.add('light');
            localStorage.setItem('theme', 'light');
        } else {
            htmlEl.classList.add('dark');
            htmlEl.classList.remove('light');
            localStorage.setItem('theme', 'dark');
        }
    });
});
</script>
</body>'''

if 'navThemeToggle' not in content.split('</script>')[-1]:
    content = content.replace('</body>', js_script)

with open(r"d:\ProjectMate\index.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Finished index.html")
