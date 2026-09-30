import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

theme_script = """
<script>
document.addEventListener("DOMContentLoaded", () => {
    const htmlEl = document.documentElement;
    const navBtn = document.getElementById('navThemeToggle');
    if (!navBtn) return;
    const currentTheme = localStorage.getItem('theme') || 'dark';
    if (currentTheme === 'light') {
        htmlEl.classList.remove('dark');
        htmlEl.classList.add('light');
        navBtn.innerHTML = '<span class="material-symbols-outlined text-[18px]">dark_mode</span>';
    } else {
        htmlEl.classList.add('dark');
        htmlEl.classList.remove('light');
        navBtn.innerHTML = '<span class="material-symbols-outlined text-[18px]">light_mode</span>';
    }
    navBtn.addEventListener('click', () => {
        if (htmlEl.classList.contains('dark')) {
            htmlEl.classList.remove('dark');
            htmlEl.classList.add('light');
            localStorage.setItem('theme', 'light');
            navBtn.innerHTML = '<span class="material-symbols-outlined text-[18px]">dark_mode</span>';
        } else {
            htmlEl.classList.add('dark');
            htmlEl.classList.remove('light');
            localStorage.setItem('theme', 'dark');
            navBtn.innerHTML = '<span class="material-symbols-outlined text-[18px]">light_mode</span>';
        }
    });
});
</script>
</body>
"""

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # We want to obliterate any old theme logic that looks like:
    # const themeToggles = document.querySelectorAll('#navThemeToggle');
    # ...
    content = re.sub(
        r'const themeToggles = document\.querySelectorAll\(\'#navThemeToggle\'\);.*?\}\);',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Also obliterate my previous injection
    content = re.sub(
        r'<script>\s*document\.addEventListener\("DOMContentLoaded", \(\) => \{\s*const htmlEl = document\.documentElement;\s*const navBtn = document\.getElementById\(\'navThemeToggle\'\);.*?\}\);\s*</script>',
        '',
        content,
        flags=re.DOTALL
    )
    
    # Also another variant that might be there
    content = re.sub(
        r'const navBtn = document\.getElementById\(\'navThemeToggle\'\);.*?localStorage\.setItem\(\'theme\', \'dark\'\);\s*\}\s*\}\);\s*\}\);',
        '',
        content,
        flags=re.DOTALL
    )

    # Finally inject perfectly before </body>
    content = content.replace('</body>', theme_script)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated unified theme JS in {file}")

