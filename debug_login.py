import os

html_files = ['login.html']

error_display_script = '''
<div id="error-box" style="display:none; position:fixed; top:0; left:0; width:100%; background:red; color:white; padding:20px; z-index:99999; font-weight:bold; font-size:16px;"></div>
<script>
  window.addEventListener('error', function(e) {
      document.getElementById('error-box').style.display = 'block';
      document.getElementById('error-box').innerHTML += "ERROR: " + e.message + "<br>At: " + e.filename + ":" + e.lineno + "<br>";
  });
  window.addEventListener('unhandledrejection', function(e) {
      document.getElementById('error-box').style.display = 'block';
      document.getElementById('error-box').innerHTML += "PROMISE ERROR: " + (e.reason && e.reason.message ? e.reason.message : e.reason) + "<br>";
  });
</script>
'''

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'id="error-box"' not in content:
        content = content.replace('<body>', '<body>\n' + error_display_script)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print("Injected visual error logger into login.html")
