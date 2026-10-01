import os
import re

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# We need to find where the raw javascript starts.
# It starts around: /* =========================================================================
#        3. CONTINUOUS UNDULATING PROJECT PULSE WAVEFORM CANVAS

start_str = "/* =========================================================================\n\n       3. CONTINUOUS UNDULATING PROJECT PULSE WAVEFORM CANVAS"
if start_str not in content:
    start_str = "/* ========================================================================="

# Let's just find the start of the JS block.
idx = content.find("/* =========================================================================")
if idx != -1:
    # See if there's a <script> before it
    before = content[idx-50:idx]
    if "<script" not in before:
        print("Missing script tag detected!")
        # We need to insert <script> before it, and </script> after the requestAnimationFrame(renderWaveform); } block.
        
        # Where does it end?
        end_idx = content.find("const profileBtns = document.querySelectorAll('.profile-logout-btn');")
        if end_idx != -1:
            # We can insert <script> at idx, and </script> before end_idx
            new_content = content[:idx] + "\n<script>\n" + content[idx:end_idx] + "\n</script>\n<script>\n" + content[end_idx:]
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
            print("Fixed script tags in command-hub.html!")
        else:
            print("Could not find end of block.")
    else:
        print("Script tag already exists before it.")
else:
    print("Could not find the comment block.")
