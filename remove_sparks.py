import os
import re

files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw') and not f.startswith('unknown')]

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    original = content
    
    # 1. Remove the cursor-aura div
    content = re.sub(r'<div[^>]*id="cursor-aura"[^>]*></div>', '', content)
    
    # 2. Remove the particle-canvas canvas
    content = re.sub(r'<canvas[^>]*id="particle-canvas"[^>]*></canvas>', '', content)
    
    # 3. For team-orbit.html, it has: <!-- Interactive Canvas for Stardust & Glowing Particle Cursor Sparks -->
    # and <canvas id="cursorCanvas" class="fixed inset-0 pointer-events-none z-50 w-full h-full"></canvas>
    content = re.sub(r'<canvas[^>]*id="cursorCanvas"[^>]*></canvas>', '', content)
    
    # To disable the JS without writing complex regex, I can just inject a JS override at the start of the script block
    # OR I can carefully strip the mousemove listener.
    # Actually, if I just replace window.addEventListener('mousemove', ...) with window.addEventListener('mousemove', (e) => {}); //
    # Let's replace the canvas IDs with a dummy so JS just fails gracefully?
    # No, getElementById will return null and throw error.
    
    # Let's write regex to remove the block starting with "const aura = document.getElementById('cursor-aura');"
    # or "const pCanvas = document.getElementById('particle-canvas');" up to the tiltCards logic.
    # In command-hub.html:
    content = re.sub(
        r'const aura = document\.getElementById\(\'cursor-aura\'\);.*?const tiltCards = document\.querySelectorAll', 
        r'const tiltCards = document.querySelectorAll', 
        content, flags=re.DOTALL
    )
    
    content = re.sub(
        r'const pCanvas = document\.getElementById\(\'particle-canvas\'\);.*?const tiltCards = document\.querySelectorAll', 
        r'const tiltCards = document.querySelectorAll', 
        content, flags=re.DOTALL
    )
    
    # team-orbit.html has: "// 1. CURSOR MAGIC TRAIL: STARDUST & SPARKS"
    # up to "// 2. ORBITAL PATHS ROTATION"
    content = re.sub(
        r'// 1\. CURSOR MAGIC TRAIL: STARDUST & SPARKS.*?// 2\. ORBITAL PATHS ROTATION', 
        r'// 2. ORBITAL PATHS ROTATION', 
        content, flags=re.DOTALL
    )

    # emergency-sos.html:
    # const canvas = document.getElementById('particle-canvas');
    # const ctx = canvas.getContext('2d');
    # up to const cards = document.querySelectorAll('.tilt-card');
    content = re.sub(
        r'const canvas = document\.getElementById\(\'particle-canvas\'\);.*?const cards = document\.querySelectorAll', 
        r'const cards = document.querySelectorAll', 
        content, flags=re.DOTALL
    )

    # task-constellation.html:
    # const pCanvas = document.getElementById('particle-canvas');
    # up to const constellationViewport = document.getElementById('constellationViewport');
    content = re.sub(
        r'const pCanvas = document\.getElementById\(\'particle-canvas\'\);.*?const constellationViewport = document\.getElementById', 
        r'const constellationViewport = document.getElementById', 
        content, flags=re.DOTALL
    )
    
    # journey.html:
    # const pCanvas = document.getElementById('particle-canvas');
    # up to const cards = document.querySelectorAll('.tilt-card');
    content = re.sub(
        r'const pCanvas = document\.getElementById\(\'particle-canvas\'\);.*?const cards = document\.querySelectorAll', 
        r'const cards = document.querySelectorAll', 
        content, flags=re.DOTALL
    )
    
    # Sometimes tilt cards is const tiltCards or const cards. Let's be generic.
    
    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Removed sparkles from {file}")

