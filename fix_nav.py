import os

html_files = ['login.html', 'signup.html']

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Let's change window.location.href = '/overview.html'; to window.location.href = 'overview.html';
    content = content.replace("window.location.href = '/overview.html';", "window.location.href = 'overview.html';")
    
    # Let's ensure the alert is visible
    content = content.replace('alert("Google authentication failed: " + error.message);', 'alert("Google Auth Error: " + error.message); console.error(error);')
    content = content.replace('alert("GitHub authentication failed: " + error.message);', 'alert("GitHub Auth Error: " + error.message); console.error(error);')
    content = content.replace('alert("Login failed: " + error.message);', 'alert("Login Error: " + error.message); console.error(error);')

    # Add a global error listener just in case
    if 'window.onerror' not in content:
        global_err = '''
<script>
  window.onerror = function(message, source, lineno, colno, error) {
      console.error("Global Error:", message, error);
  };
</script>
'''
        content = content.replace('</head>', global_err + '</head>')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Updated navigation logic")
