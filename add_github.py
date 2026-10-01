import os
import re

html_files = ['login.html', 'signup.html']

github_button_html = '''
<button id="githubAuthBtn" class="w-full h-12 bg-surface-container hover:bg-surface-container-high text-on-surface font-label-lg text-label-lg rounded-full transition-all duration-150 flex items-center justify-center gap-space-xs cursor-pointer shadow-sm mt-3" type="button">
  <svg aria-hidden="true" class="w-4 h-4 shrink-0 fill-current" viewBox="0 0 24 24">
    <path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0 0 24 12c0-6.63-5.37-12-12-12z"></path>
  </svg>
  <span>Continue with GitHub</span>
</button>
'''

auth_script_addition = '''
  const githubBtn = document.getElementById('githubAuthBtn');
  if(githubBtn) {
      githubBtn.addEventListener('click', async () => {
          try {
              // we need to import loginWithGithub
              const { loginWithGithub } = await import('/src/firebase.js');
              const user = await loginWithGithub();
              console.log("GitHub Auth successful:", user);
              window.location.href = '/overview.html';
          } catch (error) {
              console.error(error);
              alert("GitHub authentication failed: " + error.message);
          }
      });
  }
'''

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Append github button after google button
    content = re.sub(
        r'(<span>Continue with Google</span>\s*</button>)',
        r'\1' + '\n' + github_button_html,
        content
    )

    # Append script to the module
    content = re.sub(
        r'(</script>\s*</body>)',
        auth_script_addition + r'\1',
        content
    )

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("GitHub button and logic added to auth pages")
