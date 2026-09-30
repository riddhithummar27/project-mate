import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

def hex_to_rgb(hex_code):
    hex_code = hex_code.lstrip('#')
    return f"{int(hex_code[0:2], 16)} {int(hex_code[2:4], 16)} {int(hex_code[4:6], 16)}"

dark_colors = {
    "on-secondary-container": "#ff9f91", "inverse-on-surface": "#332e3b", "on-secondary-fixed": "#410001",
    "surface": "#15111d", "on-surface-variant": "#cbc3d7", "background": "#15111d", "tertiary-fixed-dim": "#f1c048",
    "surface-container-high": "#2c2835", "on-secondary": "#670504", "tertiary-container": "#b58a0f",
    "on-primary": "#3c0091", "surface-container-lowest": "#100c18", "secondary-container": "#8a2219",
    "tertiary-fixed": "#ffdf9c", "on-tertiary-fixed-variant": "#5b4300", "primary-fixed": "#e9ddff",
    "outline-variant": "#494454", "on-error": "#690005", "surface-dim": "#15111d", "primary-container": "#a078ff",
    "secondary-fixed-dim": "#ffb4a9", "on-tertiary": "#3f2e00", "primary": "#d0bcff", "secondary-fixed": "#ffdad5",
    "surface-tint": "#d0bcff", "inverse-surface": "#e8dff1", "error-container": "#93000a",
    "primary-fixed-dim": "#d0bcff", "on-primary-container": "#340080", "on-background": "#e8dff1",
    "inverse-primary": "#6d3bd7", "on-primary-fixed": "#23005c", "on-secondary-fixed-variant": "#872017",
    "tertiary": "#f1c048", "on-primary-fixed-variant": "#5516be", "surface-container-low": "#1e1a26",
    "on-tertiary-fixed": "#251a00", "on-surface": "#e8dff1", "outline": "#958ea0",
    "surface-container-highest": "#373340", "surface-container": "#221e2a", "error": "#ffb4ab",
    "surface-variant": "#373340", "surface-bright": "#3c3744", "secondary": "#ffb4a9",
    "on-error-container": "#ffdad6", "on-tertiary-container": "#372700"
}

light_colors = {
    "primary": "#6d3bd7", "on-primary": "#ffffff", "primary-container": "#e9ddff", "on-primary-container": "#23005c",
    "secondary": "#a9352a", "on-secondary": "#ffffff", "secondary-container": "#ffdad5", "on-secondary-container": "#410001",
    "tertiary": "#785900", "on-tertiary": "#ffffff", "tertiary-container": "#ffdf9c", "on-tertiary-container": "#251a00",
    "error": "#ba1a1a", "on-error": "#ffffff", "error-container": "#ffdad6", "on-error-container": "#410002",
    "background": "#fdf7ff", "on-background": "#1c1b20", "surface": "#fdf7ff", "on-surface": "#1c1b20",
    "surface-variant": "#e8e0eb", "on-surface-variant": "#49454e", "outline": "#7a757f", "outline-variant": "#cbc4cf",
    "inverse-surface": "#313035", "inverse-on-surface": "#f4eff6", "inverse-primary": "#d0bcff",
    "surface-dim": "#ddd8df", "surface-bright": "#fdf7ff", "surface-container-lowest": "#ffffff",
    "surface-container-low": "#f7f2f8", "surface-container": "#f1ecf3", "surface-container-high": "#ebe6ed",
    "surface-container-highest": "#e6e1e7"
}

# The colors that are missing in light_colors but present in dark_colors should just fallback to light versions or keep dark.
# Let's populate the missing ones using dark_colors to avoid errors.
for key in dark_colors:
    if key not in light_colors:
        light_colors[key] = dark_colors[key]

# Generate CSS
css = "<style>\n:root {\n"
for key, hex_val in dark_colors.items():
    css += f"  --c-{key}: {hex_to_rgb(hex_val)};\n"
css += "}\n.light {\n"
for key, hex_val in light_colors.items():
    css += f"  --c-{key}: {hex_to_rgb(hex_val)};\n"
css += "}\n</style>\n"

# Generate tailwind config script
tw_config = '<script id="tailwind-config">\ntailwind.config = {\n  darkMode: "class",\n  theme: {\n    extend: {\n      colors: {\n'
for key in dark_colors:
    tw_config += f'        "{key}": "rgb(var(--c-{key}) / <alpha-value>)",\n'

tw_config += """
      },
      borderRadius: { DEFAULT: "1rem", lg: "2rem", xl: "3rem", full: "9999px" },
      spacing: { "margin-mobile": "1.25rem", "space-xs": "0.375rem", "space-xl": "3.5rem", "space-lg": "2rem", "gutter-mobile": "1rem", "space-md": "1.25rem", "gutter": "1.75rem", "space-sm": "0.75rem", "margin": "3rem" },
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

# Now replace
for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = re.sub(
        r'<script id="tailwind-config">.*?</script>',
        css + tw_config,
        content,
        flags=re.DOTALL
    )

    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated tailwind config with alpha support in {file}")

