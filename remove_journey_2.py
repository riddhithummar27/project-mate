import os
import re

file = 'journey.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the particle code with just the Physical 3D click aura line
content = re.sub(
    r'const canvas = document\.getElementById\(\'stardust-canvas\'\);.*?// Physical 3D click aura & burst on all interactive buttons',
    r'// Physical 3D click aura & burst on all interactive buttons',
    content, flags=re.DOTALL
)

with open(file, 'w', encoding='utf-8') as f:
    f.write(content)

