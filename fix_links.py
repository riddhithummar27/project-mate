import os

files = [f for f in os.listdir('.') if f.endswith('.html')]

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original = content
    
    # Fix the command hub button
    content = content.replace('href="#"', 'href="command-hub.html"')
    # But wait, there are multiple href="#"!
    # I should use regex or specific strings.
    
    # 1. Command Hub button
    content = content.replace('data-path="command-hub" href="#"', 'data-path="command-hub" href="command-hub.html"')
    
    # 2. SOS Mode button
    content = content.replace('data-path="emergency-sos" href="#"', 'data-path="emergency-sos" href="emergency-sos.html"')
    
    # 3. Any leftover href="#" in the bottom aside?
    content = content.replace('href="#"', 'href="javascript:void(0);"') # Fallback so they don't jump to top
    
    # 4. Profile icon
    # Replace <div class="w-8 h-8 rounded-full bg-primary flex items-center justify-center ...>...</div>
    # with <a href="login.html" class="w-8 h-8 rounded-full bg-primary flex items-center justify-center ...>...</a>
    # The classes might differ slightly. Let's just find the div containing <span class="material-symbols-outlined text-on-primary text-[18px]">person</span></div>
    # and change it to an a tag.
    
    # Let's just do a targeted string replace for the profile icon.
    profile_icon_start_1 = '<div class="w-8 h-8 rounded-full bg-primary flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(208,188,255,0.35)] tactile-btn cursor-pointer">'
    profile_icon_start_2 = '<div class="w-8 h-8 rounded-full bg-primary flex items-center justify-center shrink-0 shadow-[0_0_16px_rgba(208,188,255,0.5)] cursor-pointer hover:scale-110 transition-transform">'
    
    if profile_icon_start_1 in content:
        content = content.replace(profile_icon_start_1, '<a href="login.html" class="w-8 h-8 rounded-full bg-primary flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(208,188,255,0.35)] tactile-btn cursor-pointer hover:scale-110 transition-transform">')
        content = content.replace('<span class="material-symbols-outlined text-on-primary text-[18px]">person</span></div></div></div></header>', '<span class="material-symbols-outlined text-on-primary text-[18px]">person</span></a></div></div></header>')
        
    if profile_icon_start_2 in content:
        content = content.replace(profile_icon_start_2, '<a href="login.html" class="w-8 h-8 rounded-full bg-primary flex items-center justify-center shrink-0 shadow-[0_0_16px_rgba(208,188,255,0.5)] cursor-pointer hover:scale-110 transition-transform">')
        content = content.replace('<span class="material-symbols-outlined text-on-primary text-[18px]">person</span></div></div></div></header>', '<span class="material-symbols-outlined text-on-primary text-[18px]">person</span></a></div></div></header>')
    
    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed links in {file}")

