import os
import re

files = ['task-constellation.html', 'journey.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    content = re.sub(r'<canvas[^>]*id="stardust-canvas"[^>]*></canvas>', '', content)
    
    # In task-constellation and journey, let's look for "const canvas = document.getElementById('stardust-canvas');"
    # or similar and rip it out.
    content = re.sub(
        r'// --- [0-9]+\. Interactive Cursor Magic Stardust & Glowing Sparks Particle Engine ---.*?// --- [0-9]+\.',
        r'// --- 2.', 
        content, flags=re.DOTALL
    )
    
    # Just in case the comment is different
    content = re.sub(
        r'const canvas = document\.getElementById\(\'stardust-canvas\'\);.*?const constellationViewport = document\.getElementById',
        r'const constellationViewport = document.getElementById',
        content, flags=re.DOTALL
    )
    
    content = re.sub(
        r'const canvas = document\.getElementById\(\'stardust-canvas\'\);.*?const scrollContainer = document\.querySelector',
        r'const scrollContainer = document.querySelector',
        content, flags=re.DOTALL
    )
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f"Removed stardust from {file}")

# team-orbit.html
file = 'team-orbit.html'
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()
    
content = re.sub(r'<canvas[^>]*id="cursorCanvas"[^>]*></canvas>', '', content)
content = re.sub(
    r'// 1\. CURSOR MAGIC TRAIL: STARDUST & SPARKS.*?// 2\. ORBITAL PATHS ROTATION',
    r'// 2. ORBITAL PATHS ROTATION',
    content, flags=re.DOTALL
)
with open(file, 'w', encoding='utf-8') as f:
    f.write(content)
print("Removed cursorCanvas from team-orbit.html")

