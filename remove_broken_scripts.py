import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the broken script block
    broken_1 = '''<script>
document.addEventListener('DOMContentLoaded', () => {
    const htmlEl = document.documentElement;
    
</script>'''
    content = content.replace(broken_1, '')
    
    broken_2 = '''<script>
  (function(){
      const htmlEl = document.documentElement;
      
      });
    })();
  </script>'''
    content = content.replace(broken_2, '')
    
    # Let's also check for any <script> that throws an error using a quick node check?
    # No, I will just find them visually if there are others.
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

