import os
import re

files = ['task-constellation.html', 'journey.html', 'team-orbit.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    
    # 1. Remove canvases
    content = re.sub(r'<canvas[^>]*id="particle-canvas"[^>]*></canvas>', '', content)
    content = re.sub(r'<canvas[^>]*id="cursorCanvas"[^>]*></canvas>', '', content)
    
    # 2. task-constellation.html
    # Look for "const pCanvas = document.getElementById('particle-canvas');" up to "function init() {" or similar.
    content = re.sub(
        r'const pCanvas = document\.getElementById\(\'particle-canvas\'\);.*?constellationViewport\.addEventListener\(\'mousemove\', \(e\) => \{',
        r'constellationViewport.addEventListener(\'mousemove\', (e) => {',
        content, flags=re.DOTALL
    )

    # 3. journey.html
    content = re.sub(
        r'const pCanvas = document\.getElementById\(\'particle-canvas\'\);.*?const scrollContainer = document\.querySelector',
        r'const scrollContainer = document.querySelector',
        content, flags=re.DOTALL
    )
    
    # 4. team-orbit.html
    content = re.sub(
        r'// 1\. CURSOR MAGIC TRAIL: STARDUST & SPARKS.*?// 2\. ORBITAL PATHS ROTATION',
        r'// 2. ORBITAL PATHS ROTATION',
        content, flags=re.DOTALL
    )

    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Removed sparks from {file}")

