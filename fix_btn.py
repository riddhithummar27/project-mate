import os

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the specific a tag that says Start a Project
old_btn = '''<a class="btn-3d group relative px-7 py-3.5 rounded-full bg-primary text-on-primary font-label-lg text-label-lg tracking-wider uppercase shadow-[0_6px_0_0_#6d3bd7,0_14px_30px_-4px_rgba(139,92,246,0.55)] flex items-center gap-2" href="command-hub.html">

<span>Start a Project</span>'''

new_btn = '''<button id="openStartProjectBtn" class="btn-3d group relative px-7 py-3.5 rounded-full bg-primary text-on-primary font-label-lg text-label-lg tracking-wider uppercase shadow-[0_6px_0_0_#6d3bd7,0_14px_30px_-4px_rgba(139,92,246,0.55)] flex items-center gap-2 border-none cursor-pointer">

<span>Start a Project</span>'''

if old_btn in content:
    content = content.replace(old_btn, new_btn)
    # Also need to find the closing </a> and change to </button>
    content = content.replace('<span>Start a Project</span>\n\n<span class="material-symbols-outlined text-[18px] group-hover:translate-x-1.5 transition-transform duration-200">bolt</span>\n\n</a>', '<span>Start a Project</span>\n\n<span class="material-symbols-outlined text-[18px] group-hover:translate-x-1.5 transition-transform duration-200">bolt</span>\n\n</button>')
    print("Fixed Start Project button!")
else:
    print("Could not find exact button string, trying regex...")
    import re
    pattern = re.compile(r'<a[^>]+href="command-hub\.html"[^>]*>\s*<span>Start a Project</span>\s*<span[^>]*>bolt</span>\s*</a>', re.DOTALL)
    
    def repl(m):
        match_str = m.group(0)
        res = match_str.replace('<a', '<button id="openStartProjectBtn"')
        res = res.replace('href="command-hub.html"', 'type="button"')
        res = res.replace('</a>', '</button>')
        return res
        
    content = pattern.sub(repl, content)
    print("Used regex replacement!")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
