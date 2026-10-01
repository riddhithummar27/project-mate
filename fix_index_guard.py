import os

if os.path.exists('index.html'):
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'onAuthStateChanged' not in content:
        auth_guard = '''
<script type="module">
  import { auth } from '/src/firebase.js';
  import { onAuthStateChanged } from 'firebase/auth';
  onAuthStateChanged(auth, (user) => {
    if (!user) {
      window.location.replace('login.html');
    }
  });
</script>
'''
        content = content.replace('</body>', auth_guard + '</body>')
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(content)
        print("Added auth guard to index.html")
