import os

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # We want to remove this exact syntax error block:
    # <script>
    #   (function(){
    #     const htmlEl = document.documentElement;
    #     
    #     });
    #   })();
    # </script>
    import re
    # Match <script> \s* (function(){ \s* const htmlEl = document.documentElement; \s* }); \s* })(); \s* </script>
    content = re.sub(
        r'<script>\s*\(function\(\)\{\s*const htmlEl = document\.documentElement;\s*\}\);\s*\)\(\);\s*</script>',
        '',
        content,
        flags=re.DOTALL
    )
    # Actually let's just match the exact text:
    bad_script_1 = '''<script>
  (function(){
    const htmlEl = document.documentElement;
    
    });
  })();
</script>'''
    content = content.replace(bad_script_1, '')
    
    bad_script_2 = '''<script>
  (function(){
      const htmlEl = document.documentElement;
      
      });
    })();
  </script>'''
    content = content.replace(bad_script_2, '')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

