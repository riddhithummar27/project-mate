import os
import re

btn_regex = re.compile(r'<button[^>]*id="navThemeToggle"[^>]*>.*?</button>', re.DOTALL)

for file in os.listdir("."):
    if file.endswith(".html"):
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Count current toggles
        count = len(btn_regex.findall(content))
        
        if count > 0:
            # Remove all of them
            content = btn_regex.sub('', content)
            
            # Re-inject just ONE
            theme_btn = '<button id="navThemeToggle" class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(255,255,255,0.1)] border border-white/10 cursor-pointer hover:scale-110 transition-transform text-on-surface ml-2 mr-2" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>'
            
            # Look for quick search
            quick_search_idx = content.find('<button class="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high')
            if quick_search_idx != -1:
                content = content[:quick_search_idx] + theme_btn + content[quick_search_idx:]
            else:
                # Fallback for login/signup
                studio_core = '<span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-widest opacity-60">Studio Core</span>'
                if studio_core in content:
                    content = content.replace(studio_core, studio_core + theme_btn)
            
            with open(file, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Cleaned up {file}")
