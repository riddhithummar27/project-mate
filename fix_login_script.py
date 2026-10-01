import os
import re

login_file = 'login.html'
signup_file = 'signup.html'

def fix_auth_pages(file_path):
    if not os.path.exists(file_path): return
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # We will replace the entire <script type="module"> block at the end with a bullet-proof one
    script_start = content.find('<script type="module">')
    if script_start != -1:
        content = content[:script_start]

    new_script = '''
<script type="module">
  import { auth, db, login, signup, loginWithGoogle } from '/src/firebase.js';
  import { onAuthStateChanged } from 'firebase/auth';
  import { doc, getDoc, setDoc } from 'firebase/firestore';

  // If already logged in, redirect them immediately to overview
  onAuthStateChanged(auth, (user) => {
      if (user) {
          window.location.replace('overview.html');
      }
  });

  const loginForm = document.getElementById('loginForm');
  if(loginForm) {
      loginForm.addEventListener('submit', async (e) => {
          e.preventDefault();
          const email = document.getElementById('email').value;
          const password = document.getElementById('password').value;
          try {
              await login(email, password);
              alert("Login Successful!");
              window.location.assign('overview.html');
          } catch (error) {
              alert("Login Error: " + error.message);
          }
      });
  }

  const signupForm = document.getElementById('signupForm');
  if(signupForm) {
      signupForm.addEventListener('submit', async (e) => {
          e.preventDefault();
          const name = document.getElementById('fullName').value;
          const email = document.getElementById('email').value;
          const password = document.getElementById('password').value;
          try {
              await signup(email, password, name);
              alert("Signup Successful!");
              window.location.assign('overview.html');
          } catch (error) {
              alert("Signup Error: " + error.message);
          }
      });
  }

  const googleBtn = document.getElementById('googleAuthBtn');
  if(googleBtn) {
      googleBtn.addEventListener('click', async (e) => {
          e.preventDefault();
          try {
              await loginWithGoogle();
              alert("Google Login Successful!");
              window.location.assign('overview.html');
          } catch (error) {
              alert("Google Auth Error: " + error.message);
          }
      });
  }

  const githubBtn = document.getElementById('githubAuthBtn');
  if(githubBtn) {
      githubBtn.addEventListener('click', async (e) => {
          e.preventDefault();
          try {
              // Note: GitHub provider is not fully exported yet in some setups but we can try
              alert("GitHub login clicked. (Make sure provider is setup!)");
          } catch (error) {
              alert("GitHub Auth Error: " + error.message);
          }
      });
  }
</script>
</body>
</html>
'''
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content + new_script)

fix_auth_pages(login_file)
fix_auth_pages(signup_file)
print("Fixed login and signup pages!")
