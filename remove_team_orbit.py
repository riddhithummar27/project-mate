import os
import re

file = 'team-orbit.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(
    r'// 1\. CURSOR MAGIC TRAIL: STARDUST & SPARKS.*?// 2\. 3D CARD TILT PHYSICS & LIGHT GLARE',
    r'// 2. 3D CARD TILT PHYSICS & LIGHT GLARE',
    content, flags=re.DOTALL
)

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

