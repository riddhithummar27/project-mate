import os
import re

file = 'emergency-sos.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove <canvas id="cursor-spark-canvas"></canvas>
content = re.sub(r'<canvas[^>]*id="cursor-spark-canvas"[^>]*></canvas>', '', content)

# 2. Remove the associated JS block
# From "// --- 1. Interactive Cursor Magic Stardust & Glowing Sparks Particle Engine ---"
# To "// --- 2. Tilt Card Hover Sheen & Parallax Logic ---" or similar
# Let's see what is after the particles.push(...)... window.addEventListener('click', (e) => { ... }).
# Then card.addEventListener('mousemove', (e) => {
content = re.sub(
    r'// --- 1\. Interactive Cursor Magic Stardust & Glowing Sparks Particle Engine ---.*?const cards = document\.querySelectorAll',
    r'const cards = document.querySelectorAll',
    content, flags=re.DOTALL
)
content = re.sub(
    r'// --- 1\. Interactive Cursor Magic Stardust & Glowing Sparks Particle Engine ---.*?const tiltCards = document\.querySelectorAll',
    r'const tiltCards = document.querySelectorAll',
    content, flags=re.DOTALL
)

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Removed sparks from {file}")

