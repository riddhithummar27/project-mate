import os

# FIX INDEX.HTML H1
with open(r"d:\ProjectMate\index.html", "r", encoding="utf-8") as f:
    idx = f.read()

idx = idx.replace('select-none flex flex-col cursor-default', 'select-none flex flex-row flex-wrap gap-x-6 cursor-default')

with open(r"d:\ProjectMate\index.html", "w", encoding="utf-8") as f:
    f.write(idx)

# FIX TASK-CONSTELLATION.HTML
with open(r"d:\ProjectMate\task-constellation.html", "r", encoding="utf-8") as f:
    tc = f.read()

# Fix Nav links
tc = tc.replace('href="#">Overview</a>', 'href="index.html">Overview</a>')
tc = tc.replace('href="#">Command Hub</a>', 'href="command-hub.html">Command Hub</a>')
tc = tc.replace('href="#">Task Constellation</a>', 'href="task-constellation.html">Task Constellation</a>')
tc = tc.replace('href="#">Team Orbit</a>', 'href="team-orbit.html">Team Orbit</a>')
tc = tc.replace('href="#">Journey</a>', 'href="journey.html">Journey</a>')
tc = tc.replace('href="#">Emergency SOS</a>', 'href="emergency-sos.html">Emergency SOS</a>')

# Add theme toggle button
theme_btn = '<button id="navThemeToggle" class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(255,255,255,0.1)] border border-white/10 cursor-pointer hover:scale-110 transition-transform text-on-surface ml-2 mr-2" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>'

quick_search = '<button class="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high'
if quick_search in tc and 'navThemeToggle' not in tc:
    tc = tc.replace(quick_search, theme_btn + quick_search)

# Add JS logic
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

if 'navThemeToggle' not in tc.split('</script>')[-1]:
    tc = tc.replace('</body>', js_script)

with open(r"d:\ProjectMate\task-constellation.html", "w", encoding="utf-8") as f:
    f.write(tc)

print("Fixed task-constellation.html")
