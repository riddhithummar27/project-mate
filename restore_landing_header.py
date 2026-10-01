import re

file_path = 'index.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace everything from <header ...> to </header>
pattern = re.compile(r"<header[\s\S]*?</header>")

clean_header = '''<header class="fixed top-0 left-0 right-0 z-50 px-gutter-mobile lg:px-margin pt-space-sm pointer-events-none">
    <div class="h-20 w-full max-w-7xl mx-auto flex items-center justify-between gap-space-sm pointer-events-auto">
        <div class="flex items-center gap-space-sm shrink-0">
            <img alt="ProjectMate Emblem" class="h-8 w-auto object-contain transition-transform duration-300 hover:rotate-12" src="https://lh3.googleusercontent.com/aida/AEtjO1WR7L2-u7mjNh8k0o7Tivl3NXnjQSHm0cSn_R3mlkAWY_eqT5XJmm_4WC7dwcdR0kY6WU-ueXAPxeX7U-hUb59vRJxhFGX_R_7cQ3sxVTU1dbBZ7ZvLgc7WROohwtyCvoJKttx8lRahgvZ05tMfodgBx027JmQD8MFZ092YUhjvX5isnNmhTbbs-HIXGKB1NCVHdospV_IzoJrGbeZIX9q5m_q_oOrzta_7zZyHIv6RVtP0h5bGmKmNyrkE">
            <span class="font-headline-md text-headline-md tracking-tight uppercase text-on-surface select-none">PROJECTMATE</span>
        </div>
        <div class="flex items-center gap-4">
            <button id="navThemeToggle" class="w-10 h-10 rounded-full bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high flex items-center justify-center border border-white/10 transition-all text-on-surface" title="Toggle Theme"><span class="material-symbols-outlined text-[18px]">light_mode</span></button>
            <a href="login.html" class="hidden sm:block font-label-md text-label-md text-on-surface-variant hover:text-on-surface transition-colors px-4 py-2 uppercase tracking-wider font-bold">Log In</a>
            <a href="login.html" class="tactile-btn px-6 py-2.5 rounded-full bg-primary text-on-primary font-bold text-xs uppercase tracking-wider shadow-[0_0_20px_rgba(208,188,255,0.4)]">Sign Up Free</a>
        </div>
    </div>
</header>'''

content = re.sub(pattern, clean_header, content)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Restored clean landing page header.")
