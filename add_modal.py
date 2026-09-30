import os
import re

# We will extract the taskModal HTML and JS from index.html
with open('index.html', 'r', encoding='utf-8') as f:
    index_content = f.read()

# Extract modal HTML
modal_match = re.search(r'<!-- Task Details Modal -->.*?</div>\s*</div>\s*</div>', index_content, re.DOTALL)
if modal_match:
    modal_html = modal_match.group(0)
else:
    print("Modal HTML not found")
    exit()

# Extract modal JS
js_match = re.search(r'// Modal Logic.*?\}\);', index_content, re.DOTALL)
if js_match:
    modal_js = js_match.group(0)
    # The JS in index.html has an event listener for DOMContentLoaded. We just need the inner logic,
    # or we can just append it. Actually, the index.html JS is:
    # const modal = document.getElementById('taskModal'); ...
else:
    print("Modal JS not found")
    exit()

# We want to add this to command-hub.html and task-constellation.html
files = ['command-hub.html', 'task-constellation.html']
for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Inject HTML right before </main>
    if '<!-- Task Details Modal -->' not in content:
        content = content.replace('</main>', f'\n{modal_html}\n</main>')
    
    # Inject JS right before </script></body>
    # Wait, in command-hub, there are multiple script tags. The last one is usually right before </body>
    if 'const modal = document.getElementById(\'taskModal\');' not in content:
        # Find the last <script> tag content or create a new one
        if '<script>' in content:
            # We'll just insert a new script block before </body>
            content = content.replace('</body>', f'<script>\ndocument.addEventListener("DOMContentLoaded", () => {{\n{modal_js}\n}});\n</script>\n</body>')
        else:
            content = content.replace('</body>', f'<script>\ndocument.addEventListener("DOMContentLoaded", () => {{\n{modal_js}\n}});\n</script>\n</body>')
            
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Added modal to {file}")

