import os
import re
import json

app_dir = r"C:\Users\thumm\.gemini\antigravity\brain\17e19c2a-5bf9-44ac-8d4c-57bb4ca55614\.system_generated\logs\transcript_full.jsonl"
task_html = ""
with open(app_dir, "r", encoding="utf-8") as f:
    for line in f:
        try:
            data = json.loads(line)
            if data.get("source") == "USER_EXPLICIT" and "..sign up page" in data.get("content", ""):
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
            
    github_btn = '''
<button class="w-full mt-space-xs bg-surface-container-high hover:bg-surface-container-highest text-on-surface font-label-lg text-label-lg rounded-DEFAULT py-space-sm transition-all duration-150 active:scale-[0.98] flex items-center justify-center gap-space-xs cursor-pointer" type="button">
<svg aria-hidden="true" class="w-4 h-4 fill-current text-on-surface" viewBox="0 0 24 24"><path d="M12 2C6.477 2 2 6.477 2 12c0 4.42 2.865 8.166 6.839 9.489.5.092.682-.217.682-.482 0-.237-.008-.866-.013-1.699-2.782.603-3.369-1.341-3.369-1.341-.454-1.15-1.11-1.458-1.11-1.458-.908-.62.069-.608.069-.608 1.003.07 1.531 1.03 1.531 1.03.892 1.529 2.341 1.087 2.91.831.092-.646.35-1.086.636-1.336-2.22-.253-4.555-1.11-4.555-4.943 0-1.091.39-1.984 1.029-2.683-.103-.253-.446-1.27.098-2.647 0 0 .84-.268 2.75 1.022A9.606 9.606 0 0112 6.82c.85.004 1.705.114 2.504.336 1.909-1.29 2.747-1.022 2.747-1.022.546 1.377.203 2.394.1 2.647.64.699 1.028 1.592 1.028 2.683 0 3.842-2.339 4.687-4.566 4.935.359.309.678.919.678 1.852 0 1.336-.012 2.415-.012 2.743 0 .267.18.578.688.48C19.138 20.161 22 16.418 22 12c0-5.523-4.477-10-10-10z"></path></svg>
<span>Continue with GitHub</span>
</button>
'''
    
    google_btn_end = '<span>Continue with Google</span>\n</button>'
    if google_btn_end in task_html:
        task_html = task_html.replace(google_btn_end, google_btn_end + github_btn)
        
    task_html = task_html.replace('href="#login"', 'href="login.html"')
    
    theme_btn = '<button id="navThemeToggle" class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(255,255,255,0.1)] border border-white/10 cursor-pointer hover:scale-110 transition-transform text-on-surface ml-4" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>'
    
    header_target = '<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-widest opacity-60">Studio Core</span>'
    if header_target in task_html:
        task_html = task_html.replace(header_target, header_target + theme_btn)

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

    with open(r"d:\ProjectMate\signup.html", "w", encoding="utf-8") as f:
        f.write(task_html)
    print("Wrote and fixed signup.html")
else:
    print("Could not find signup.html in transcript!")

login_file = r"d:\ProjectMate\login.html"
if os.path.exists(login_file):
    with open(login_file, 'r', encoding='utf-8') as f:
        login_html = f.read()
    login_html = login_html.replace('href="#">Sign Up</a>', 'href="signup.html">Sign Up</a>')
    with open(login_file, 'w', encoding='utf-8') as f:
        f.write(login_html)
    print("Updated login.html to link to signup.html")
