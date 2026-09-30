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
"""

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Check if this exact logic is already there
    if "navThemeToggle" in content and "htmlEl.classList.add('light')" not in content:
        # It has the toggle button but no logic to change the class
        content = content.replace('</body>', f'{theme_script}</body>')
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Added theme toggle logic to {file}")
    elif "navThemeToggle" in content:
        print(f"Theme toggle logic already present in {file}")

