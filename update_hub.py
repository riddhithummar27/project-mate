import os
import re

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# We want to change the h1 title dynamically when command-hub loads.
# Let's add a script tag at the bottom before </body>.
script_to_add = '''
<script type="module">
    import { getLatestProject } from '/src/firebase.js';
    
    document.addEventListener('DOMContentLoaded', async () => {
        const project = await getLatestProject();
        if(project) {
            // Update the main header
            const h1 = document.querySelector('h1.font-display-xl');
            if(h1) {
                h1.innerHTML = ACTIVE PROJECT,<br/><span class="text-primary-container"></span>;
            }
            
            // Optionally update the subtitle if we want to show description or something, but let's stick to title for now.
        }
    });
</script>
'''

if 'getLatestProject' not in content:
    content = content.replace('</body>', script_to_add + '\n</body>')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Added getLatestProject to command-hub.html")
