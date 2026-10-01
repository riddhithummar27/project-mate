import os
import re

html_files = ['login.html', 'signup.html']
for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # In login.html, find <form> and add id="loginForm"
    if file == 'login.html':
        content = re.sub(r'<form class="(.*?)" onsubmit="event.preventDefault\(\);"', r'<form id="loginForm" class="\1"', content)
        # Add script tag before </body>
        script = '''
<script type="module">
  import { login } from '/src/firebase.js';
  const loginForm = document.getElementById('loginForm');
  if(loginForm) {
      loginForm.addEventListener('submit', async (e) => {
          e.preventDefault();
          const email = document.getElementById('email').value;
          const password = document.getElementById('password').value;
          try {
              const user = await login(email, password);
              console.log("Logged in:", user);
              window.location.href = '/overview.html';
          } catch (error) {
              console.error(error);
              alert("Login failed: " + error.message);
          }
      });
  }
</script>
'''
        content = content.replace('</body>', script + '\n</body>')
    
    elif file == 'signup.html':
        content = re.sub(r'<form class="(.*?)" onsubmit="event.preventDefault\(\);"', r'<form id="signupForm" class="\1"', content)
        script = '''
<script type="module">
  import { signup } from '/src/firebase.js';
  const signupForm = document.getElementById('signupForm');
  if(signupForm) {
      signupForm.addEventListener('submit', async (e) => {
          e.preventDefault();
          const name = document.getElementById('fullName').value;
          const email = document.getElementById('email').value;
          const password = document.getElementById('password').value;
          try {
              const user = await signup(email, password, name);
              console.log("Signed up:", user);
              window.location.href = '/overview.html';
          } catch (error) {
              console.error(error);
              alert("Signup failed: " + error.message);
          }
      });
  }
</script>
'''
        content = content.replace('</body>', script + '\n</body>')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
print("Auth scripts injected into login and signup")
