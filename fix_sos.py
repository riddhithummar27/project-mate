import os
import re
import json

app_dir = r"C:\Users\thumm\.gemini\antigravity\brain\17e19c2a-5bf9-44ac-8d4c-57bb4ca55614\.system_generated\logs\transcript_full.jsonl"
task_html = ""
with open(app_dir, "r", encoding="utf-8") as f:
    for line in f:
        try:
            data = json.loads(line)
            if data.get("source") == "USER_EXPLICIT" and "..emergancy sos" in data.get("content", ""):
                task_html = data["content"]
        except Exception:
            pass

if task_html:
    start_idx = task_html.find("<!DOCTYPE html>")
    if start_idx != -1:
        task_html = task_html[start_idx:]
        end_idx = task_html.rfind("</html>")
        if end_idx != -1:
            task_html = task_html[:end_idx+7]
            
    # Fix Nav Links
    task_html = task_html.replace('href="#">Overview</a>', 'href="index.html">Overview</a>')
    task_html = task_html.replace('href="#">Command Hub</a>', 'href="command-hub.html">Command Hub</a>')
    task_html = task_html.replace('href="#">Task Constellation</a>', 'href="task-constellation.html">Task Constellation</a>')
    task_html = task_html.replace('href="#">Team Orbit</a>', 'href="team-orbit.html">Team Orbit</a>')
    task_html = task_html.replace('href="#">Journey</a>', 'href="journey.html">Journey</a>')
    task_html = task_html.replace('href="#">Emergency SOS</a>', 'href="emergency-sos.html">Emergency SOS</a>')
    
    # Bottom SOS link fix
    task_html = task_html.replace('href="#" onclick="createRipple(event)"', 'href="emergency-sos.html" onclick="createRipple(event)"')

    # Add Theme Toggle Button
    theme_btn = '<button id="navThemeToggle" class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(255,255,255,0.1)] border border-white/10 cursor-pointer hover:scale-110 transition-transform text-on-surface ml-2 mr-2" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>'
    
    quick_search = '<button class="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high'
    if quick_search in task_html and 'navThemeToggle' not in task_html:
        task_html = task_html.replace(quick_search, theme_btn + quick_search)
    else:
        alt_search = '<button class="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80'
        if alt_search in task_html and 'navThemeToggle' not in task_html:
            task_html = task_html.replace(alt_search, theme_btn + alt_search)

    # Add JS Logic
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

    if 'navThemeToggle' not in task_html.split('</script>')[-1]:
        task_html = task_html.replace('</body>', js_script)

    with open(r"d:\ProjectMate\emergency-sos.html", "w", encoding="utf-8") as f:
        f.write(task_html)
    print("Wrote and fixed emergency-sos.html")
else:
    print("Could not find emergency-sos.html in transcript!")
