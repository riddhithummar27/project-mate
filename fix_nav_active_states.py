import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Base attributes for the links
    pages = {
        'overview.html': ('Overview', 'overview'),
        'command-hub.html': ('Command Hub', 'command-hub'),
        'task-constellation.html': ('Task Constellation', 'task-constellation'),
        'team-orbit.html': ('Team Orbit', 'team-orbit'),
        'journey.html': ('Journey', 'journey'),
        'emergency-sos.html': ('Emergency SOS', 'emergency-sos')
    }

    # Rebuild nav block
    nav_inner = ""
    for target_file, (label, data_path) in pages.items():
        if file == target_file:
            # Active
            nav_inner += f'<a class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md transition-all bg-primary-container text-white rounded-full shadow-[0_0_16px_rgba(139,92,246,0.6)]" data-path="{data_path}" href="{target_file}">{label}</a>'
        else:
            # Inactive
            nav_inner += f'<a class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full" data-path="{data_path}" href="{target_file}">{label}</a>'

    nav_full = f'<nav class="flex items-center gap-1 whitespace-nowrap" data-active-classes="bg-primary-container text-white rounded-full">{nav_inner}</nav>'

    # Find the current nav block and replace it
    content = re.sub(r'<nav.*?</nav>', nav_full, content, flags=re.DOTALL)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Rebuilt nav links with correct active states!")
