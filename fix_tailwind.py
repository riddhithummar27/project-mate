import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

# We'll just replace the entire <script id="tailwind-config">... block with one that uses variables.
# We also need to inject the <style> block defining the CSS variables.

style_block = """
  <style>
    :root {
      --md-sys-color-primary: #a078ff;
      --md-sys-color-on-primary: #3c0091;
      --md-sys-color-primary-container: #a078ff;
      --md-sys-color-on-primary-container: #340080;
      --md-sys-color-secondary: #ffb4a9;
      --md-sys-color-on-secondary: #670504;
      --md-sys-color-secondary-container: #8a2219;
      --md-sys-color-on-secondary-container: #ff9f91;
      --md-sys-color-tertiary: #f1c048;
      --md-sys-color-on-tertiary: #3f2e00;
      --md-sys-color-tertiary-container: #b58a0f;
      --md-sys-color-on-tertiary-container: #372700;
      --md-sys-color-error: #ffb4ab;
      --md-sys-color-on-error: #690005;
      --md-sys-color-error-container: #93000a;
      --md-sys-color-on-error-container: #ffdad6;
      --md-sys-color-background: #15111d;
      --md-sys-color-on-background: #e8dff1;
      --md-sys-color-surface: #15111d;
      --md-sys-color-on-surface: #e8dff1;
      --md-sys-color-surface-variant: #373340;
      --md-sys-color-on-surface-variant: #cbc3d7;
      --md-sys-color-outline: #958ea0;
      --md-sys-color-outline-variant: #494454;
      --md-sys-color-inverse-surface: #e8dff1;
      --md-sys-color-inverse-on-surface: #332e3b;
      --md-sys-color-inverse-primary: #6d3bd7;
      --md-sys-color-surface-dim: #15111d;
      --md-sys-color-surface-bright: #3c3744;
      --md-sys-color-surface-container-lowest: #100c18;
      --md-sys-color-surface-container-low: #1e1a26;
      --md-sys-color-surface-container: #221e2a;
      --md-sys-color-surface-container-high: #2c2835;
      --md-sys-color-surface-container-highest: #373340;
    }
    
    .light {
      --md-sys-color-primary: #6d3bd7;
      --md-sys-color-on-primary: #ffffff;
      --md-sys-color-primary-container: #e9ddff;
      --md-sys-color-on-primary-container: #23005c;
      --md-sys-color-secondary: #a9352a;
      --md-sys-color-on-secondary: #ffffff;
      --md-sys-color-secondary-container: #ffdad5;
      --md-sys-color-on-secondary-container: #410001;
      --md-sys-color-tertiary: #785900;
      --md-sys-color-on-tertiary: #ffffff;
      --md-sys-color-tertiary-container: #ffdf9c;
      --md-sys-color-on-tertiary-container: #251a00;
      --md-sys-color-error: #ba1a1a;
      --md-sys-color-on-error: #ffffff;
      --md-sys-color-error-container: #ffdad6;
      --md-sys-color-on-error-container: #410002;
      --md-sys-color-background: #fdf7ff;
      --md-sys-color-on-background: #1c1b20;
      --md-sys-color-surface: #fdf7ff;
      --md-sys-color-on-surface: #1c1b20;
      --md-sys-color-surface-variant: #e8e0eb;
      --md-sys-color-on-surface-variant: #49454e;
      --md-sys-color-outline: #7a757f;
      --md-sys-color-outline-variant: #cbc4cf;
      --md-sys-color-inverse-surface: #313035;
      --md-sys-color-inverse-on-surface: #f4eff6;
      --md-sys-color-inverse-primary: #d0bcff;
      --md-sys-color-surface-dim: #ddd8df;
      --md-sys-color-surface-bright: #fdf7ff;
      --md-sys-color-surface-container-lowest: #ffffff;
      --md-sys-color-surface-container-low: #f7f2f8;
      --md-sys-color-surface-container: #f1ecf3;
      --md-sys-color-surface-container-high: #ebe6ed;
      --md-sys-color-surface-container-highest: #e6e1e7;
    }
  </style>
"""

tailwind_script_block = """
<script id="tailwind-config">
tailwind.config = {
  darkMode: "class",
  theme: {
    extend: {
      colors: {
        "primary": "var(--md-sys-color-primary)",
        "on-primary": "var(--md-sys-color-on-primary)",
        "primary-container": "var(--md-sys-color-primary-container)",
        "on-primary-container": "var(--md-sys-color-on-primary-container)",
        "secondary": "var(--md-sys-color-secondary)",
        "on-secondary": "var(--md-sys-color-on-secondary)",
        "secondary-container": "var(--md-sys-color-secondary-container)",
        "on-secondary-container": "var(--md-sys-color-on-secondary-container)",
        "tertiary": "var(--md-sys-color-tertiary)",
        "on-tertiary": "var(--md-sys-color-on-tertiary)",
        "tertiary-container": "var(--md-sys-color-tertiary-container)",
        "on-tertiary-container": "var(--md-sys-color-on-tertiary-container)",
        "error": "var(--md-sys-color-error)",
        "on-error": "var(--md-sys-color-on-error)",
        "error-container": "var(--md-sys-color-error-container)",
        "on-error-container": "var(--md-sys-color-on-error-container)",
        "background": "var(--md-sys-color-background)",
        "on-background": "var(--md-sys-color-on-background)",
        "surface": "var(--md-sys-color-surface)",
        "on-surface": "var(--md-sys-color-on-surface)",
        "surface-variant": "var(--md-sys-color-surface-variant)",
        "on-surface-variant": "var(--md-sys-color-on-surface-variant)",
        "outline": "var(--md-sys-color-outline)",
        "outline-variant": "var(--md-sys-color-outline-variant)",
        "inverse-surface": "var(--md-sys-color-inverse-surface)",
        "inverse-on-surface": "var(--md-sys-color-inverse-on-surface)",
        "inverse-primary": "var(--md-sys-color-inverse-primary)",
        "surface-dim": "var(--md-sys-color-surface-dim)",
        "surface-bright": "var(--md-sys-color-surface-bright)",
        "surface-container-lowest": "var(--md-sys-color-surface-container-lowest)",
        "surface-container-low": "var(--md-sys-color-surface-container-low)",
        "surface-container": "var(--md-sys-color-surface-container)",
        "surface-container-high": "var(--md-sys-color-surface-container-high)",
        "surface-container-highest": "var(--md-sys-color-surface-container-highest)",
      },
      borderRadius: {
        DEFAULT: "1rem", lg: "2rem", xl: "3rem", full: "9999px"
      },
      spacing: {
        "margin-mobile": "1.25rem", "space-xs": "0.375rem", "space-xl": "3.5rem", "space-lg": "2rem", "gutter-mobile": "1rem", "space-md": "1.25rem", "gutter": "1.75rem", "space-sm": "0.75rem", "margin": "3rem"
      },
      fontFamily: {
        "body-lg": ["Plus Jakarta Sans"], "headline-md": ["Syne"], "display-xl-mobile": ["Syne"], "headline-lg": ["Syne"], "display-lg-mobile": ["Syne"], "body-md": ["Plus Jakarta Sans"], "label-lg": ["Space Grotesk"], "label-md": ["Space Grotesk"], "body-sm": ["Plus Jakarta Sans"], "display-xl": ["Syne"], "display-lg": ["Syne"], "headline-sm": ["Plus Jakarta Sans"], "label-sm": ["Space Grotesk"]
      },
      fontSize: {
        "body-lg": ["1.125rem", { lineHeight: "1.75rem", fontWeight: "400" }],
        "headline-md": ["1.5rem", { lineHeight: "1.875rem", letterSpacing: "-0.01em", fontWeight: "600" }],
        "display-xl-mobile": ["2.75rem", { lineHeight: "3rem", letterSpacing: "-0.03em", fontWeight: "800" }],
        "headline-lg": ["2rem", { lineHeight: "2.375rem", letterSpacing: "-0.02em", fontWeight: "700" }],
        "display-lg-mobile": ["2.25rem", { lineHeight: "2.5rem", letterSpacing: "-0.02em", fontWeight: "700" }],
        "body-md": ["0.9375rem", { lineHeight: "1.5rem", fontWeight: "400" }],
        "label-lg": ["0.875rem", { lineHeight: "1rem", letterSpacing: "0.04em", fontWeight: "600" }],
        "label-md": ["0.75rem", { lineHeight: "0.875rem", letterSpacing: "0.06em", fontWeight: "500" }],
        "body-sm": ["0.8125rem", { lineHeight: "1.375rem", fontWeight: "400" }],
        "display-xl": ["4.5rem", { lineHeight: "4.75rem", letterSpacing: "-0.04em", fontWeight: "800" }],
        "display-lg": ["3.25rem", { lineHeight: "3.5rem", letterSpacing: "-0.03em", fontWeight: "700" }],
        "headline-sm": ["1.25rem", { lineHeight: "1.625rem", fontWeight: "600" }],
        "label-sm": ["0.6875rem", { lineHeight: "0.75rem", letterSpacing: "0.08em", fontWeight: "500" }]
      }
    }
  }
}
</script>
"""

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the <script id="tailwind-config"> block
    # Note: re.sub with DOTALL
    new_content = re.sub(
        r'<script id="tailwind-config">.*?</script>',
        style_block + tailwind_script_block,
        content,
        flags=re.DOTALL
    )

    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated tailwind config in {file}")

