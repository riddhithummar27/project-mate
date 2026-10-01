import os

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the script tag without duplicating
idx = content.find('/* =========================================================================\n       3. CONTINUOUS UNDULATING PROJECT PULSE WAVEFORM CANVAS')
if idx != -1:
    before = content[:idx]
    after = content[idx:]
    
    # Let's cleanly inject the <script> tags
    # The block ends before const profileBtns
    end_idx = after.find("const profileBtns = document.querySelectorAll('.profile-logout-btn');")
    if end_idx != -1:
        # Check if it's already inside a script tag
        if '<script' not in before[-50:]:
            fixed_content = before + "\n<script>\n" + after[:end_idx] + "</script>\n<script>\n" + after[end_idx:]
            content = fixed_content
            print("Fixed script tag cleanly.")
        else:
            print("Script tag already present.")

# Add Firebase integration logic
firebase_logic = '''
<script type="module">
    import { getLatestProject } from '/src/firebase.js';
    
    document.addEventListener('DOMContentLoaded', async () => {
        const project = await getLatestProject();
        if(project) {
            const h1 = document.querySelector('h1.font-display-xl');
            if(h1) {
                h1.innerHTML = ACTIVE PROJECT,<br/><span class="text-primary-container"></span>;
            }
        }
    });
</script>
'''
if 'getLatestProject' not in content:
    content = content.replace('</body>', firebase_logic + '\n</body>')
    print("Added firebase logic.")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
