import os
import re

file = 'journey.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

# Let's remove the script block based on actual content
content = re.sub(
    r'// --- 1\. Interactive Cursor Magic Stardust & Glowing Sparks Particle Engine ---.*?// --- 2\. Subtle Timeline Node Parallax ---',
    r'// --- 2. Subtle Timeline Node Parallax ---',
    content, flags=re.DOTALL
)

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

file = 'team-orbit.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(
    r'// 1\. CURSOR MAGIC TRAIL: STARDUST & SPARKS.*?// 2\. ORBITAL PATHS ROTATION',
    r'// 2. ORBITAL PATHS ROTATION',
    content, flags=re.DOTALL
)

# And let's make sure <canvas is gone
content = re.sub(r'<canvas[^>]*id="cursorCanvas"[^>]*></canvas>', '', content)
# Sometimes it has width and height attributes!
content = re.sub(r'<canvas[^>]*id="stardust-canvas"[^>]*>.*?</canvas>', '', content)

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

