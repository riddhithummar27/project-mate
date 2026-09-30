import os
import re
import json

# Let's write a python script to patch the HTML files.
script = '''
import os
import re
import json

files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw') and not f.startswith('unknown')]

# We need a proper Material 3 Light Theme equivalent for the provided dark theme colors.
light_theme_vars = """
:root.light {
  --md-sys-color-primary: #6750a4;
  --md-sys-color-on-primary: #ffffff;
  --md-sys-color-primary-container: #eaddff;
  --md-sys-color-on-primary-container: #21005d;
  --md-sys-color-secondary: #625b71;
  --md-sys-color-on-secondary: #ffffff;
  --md-sys-color-secondary-container: #e8def8;
  --md-sys-color-on-secondary-container: #1d192b;
  --md-sys-color-tertiary: #7d5260;
  --md-sys-color-on-tertiary: #ffffff;
  --md-sys-color-tertiary-container: #ffd8e4;
  --md-sys-color-on-tertiary-container: #31111d;
  --md-sys-color-error: #b3261e;
  --md-sys-color-on-error: #ffffff;
  --md-sys-color-error-container: #f9dedc;
  --md-sys-color-on-error-container: #410e0b;
  --md-sys-color-background: #fffbff;
  --md-sys-color-on-background: #1c1b1f;
  --md-sys-color-surface: #fffbff;
  --md-sys-color-on-surface: #1c1b1f;
  --md-sys-color-surface-variant: #e7e0ec;
  --md-sys-color-on-surface-variant: #49454f;
  --md-sys-color-outline: #79747e;
  --md-sys-color-outline-variant: #cac4d0;
  --md-sys-color-surface-bright: #fffbff;
  --md-sys-color-surface-dim: #ded8e1;
  --md-sys-color-surface-container: #f3edf7;
  --md-sys-color-surface-container-high: #ece6f0;
  --md-sys-color-surface-container-highest: #e6e0e9;
  --md-sys-color-surface-container-low: #f7f2fa;
  --md-sys-color-surface-container-lowest: #ffffff;
}
"""

dark_theme_vars = """
:root {
  --md-sys-color-primary: #d0bcff;
  --md-sys-color-on-primary: #3c0091;
  --md-sys-color-primary-container: #8b5cf6;
  --md-sys-color-on-primary-container: #23005c;
  --md-sys-color-secondary: #ffb4a9;
  --md-sys-color-on-secondary: #670504;
  --md-sys-color-secondary-container: #8a2219;
  --md-sys-color-on-secondary-container: #ff9f91;
  --md-sys-color-tertiary: #f59e0b;
  --md-sys-color-on-tertiary: #3f2e00;
  --md-sys-color-tertiary-container: #b58a0f;
  --md-sys-color-on-tertiary-container: #372700;
  --md-sys-color-error: #ffb4ab;
  --md-sys-color-on-error: #690005;
  --md-sys-color-error-container: #93000a;
  --md-sys-color-on-error-container: #ffdad6;
  --md-sys-color-background: #0d0b12;
  --md-sys-color-on-background: #e8dff1;
  --md-sys-color-surface: #0d0b12;
  --md-sys-color-on-surface: #e8dff1;
  --md-sys-color-surface-variant: #373340;
  --md-sys-color-on-surface-variant: #cbc3d7;
  --md-sys-color-outline: #958ea0;
  --md-sys-color-outline-variant: #494454;
  --md-sys-color-surface-bright: #3c3744;
  --md-sys-color-surface-dim: #0d0b12;
  --md-sys-color-surface-container: #1e1927;
  --md-sys-color-surface-container-high: #2c2835;
  --md-sys-color-surface-container-highest: #373340;
  --md-sys-color-surface-container-low: #181420;
  --md-sys-color-surface-container-lowest: #08060c;
}
"""

style_block = f"<style>\\n{dark_theme_vars}\\n{light_theme_vars}\\n</style>\\n"

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    
    # 1. We replace the hardcoded hex colors in the tailwind config with var(--md-sys-color-...)
    # We can just do a regex replace for the colors dictionary in the tailwind config.
    def replacer(match):
        colors_json_str = match.group(1)
        
        # Replace hex values with var()
        def hex_to_var(m):
            key = m.group(1)
            # Some keys in tailwind config might not exactly match the md-sys-color name, but they mostly do.
            # We\'ll just map directly.
            return f'"{key}":"var(--md-sys-color-{key})"'
            
        new_colors_json_str = re.sub(r\'"([^"]+)":"#[0-9a-fA-F]{6}"\', hex_to_var, colors_json_str)
        return "colors:{" + new_colors_json_str + "}"

    content = re.sub(r'colors:\{([^}]+)\}', replacer, content)

    # 2. Add the <style> block right before </head> if it\'s not already there.
    if '--md-sys-color-primary' not in content:
        content = content.replace('</head>', f'{style_block}</head>')
        
    # Remove the invert hack if present
    content = re.sub(r'<style>\\s*html\\.light \{ filter: invert\\(1\\) hue-rotate\\(180deg\\); \}\\s*html\\.light img, html\\.light video \{ filter: invert\\(1\\) hue-rotate\\(180deg\\); \}\\s*</style>', '', content)
    
    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Injected proper light theme CSS variables into {file}")

'''

with open('apply_theme.py', 'w', encoding='utf-8') as f:
    f.write(script)

