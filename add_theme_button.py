import os

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

button_html = '<button id="navThemeToggle" class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(255,255,255,0.1)] border border-white/10 cursor-pointer hover:scale-110 transition-transform text-on-surface ml-2 mr-2" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>'

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'id="navThemeToggle"' not in content:
        print(f"Missing button in {file}")
        # Insert it before the search button
        # Search for: <button class="tactile-btn flex items-center gap-space-xs px-space-md
        # or <button class="flex items-center gap-space-xs px-space-md
        if '<button class="tactile-btn flex items-center gap-space-xs px-space-md' in content:
            content = content.replace('<button class="tactile-btn flex items-center gap-space-xs px-space-md', button_html + '<button class="tactile-btn flex items-center gap-space-xs px-space-md', 1)
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Added button to {file}")
        elif '<button class="flex items-center gap-space-xs px-space-md' in content:
            content = content.replace('<button class="flex items-center gap-space-xs px-space-md', button_html + '<button class="flex items-center gap-space-xs px-space-md', 1)
            with open(file, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Added button to {file}")
        else:
            print(f"Could not find anchor to inject button in {file}")
    else:
        print(f"Button exists in {file}")

