import os
import re

file = 'emergency-sos.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove <canvas id="cursor-spark-canvas"></canvas>
content = re.sub(r'<canvas[^>]*id="cursor-spark-canvas"[^>]*></canvas>', '', content)

# 2. Remove the associated JS block
# Just delete everything between "// --- 1. Interactive Cursor Magic Stardust" and "// --- 2."
content = re.sub(
    r'// --- 1\. Interactive Cursor Magic Stardust & Glowing Sparks Particle Engine ---.*?// --- 2\.',
    r'// --- 2.',
    content, flags=re.DOTALL
)

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

print(f"Removed sparks from {file}")

