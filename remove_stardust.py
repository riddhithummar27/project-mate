import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove the canvas elements
    content = re.sub(r'<canvas[^>]*id="stardust-canvas"[^>]*>.*?</canvas>', '', content, flags=re.DOTALL)
    content = re.sub(r'<canvas[^>]*id="cursorCanvas"[^>]*>.*?</canvas>', '', content, flags=re.DOTALL)
    
    # Remove CSS related to stardust-canvas
    content = re.sub(r'/\* Stardust trail canvas \*/\s*#stardust-canvas \{[^}]*\}\s*', '', content, flags=re.DOTALL)

    # Find the magic stardust script block and rip it out
    # Usually starts with "// 1. CURSOR MAGIC STARDUST TRAIL CANVAS"
    # I'll just remove the whole cursor logic if I can find it
    if "// 1. CURSOR MAGIC STARDUST TRAIL CANVAS" in content:
        # Instead of parsing js, let's just use regex to remove that chunk
        # It's inside a DOMContentLoaded block usually.
        # But wait, there might be other things in that block.
        # Let's just remove the specific snippet.
        pattern = r'// 1\. CURSOR MAGIC STARDUST TRAIL CANVAS.*?// 2\. 3D TILT EFFECT'
        content = re.sub(pattern, '// 2. 3D TILT EFFECT', content, flags=re.DOTALL)
        
        # If it doesn't have 2. 3D TILT EFFECT
        pattern2 = r'// 1\. CURSOR MAGIC STARDUST TRAIL CANVAS.*?(?=</script>)'
        content = re.sub(pattern2, '', content, flags=re.DOTALL)
    
    # Also clean up index.html if it has particle.js logic
    if 'particlesJS' in content:
        content = re.sub(r'<script src="https://cdn.jsdelivr.net/npm/particles.js@2.0.0/particles.min.js"></script>', '', content)
        content = re.sub(r'particlesJS\("particles-js", \{.*?\}\);', '', content, flags=re.DOTALL)
        
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

