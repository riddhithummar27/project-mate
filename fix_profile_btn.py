import os
import re

html_files = ['overview.html', 'command-hub.html', 'team-orbit.html', 'task-constellation.html', 'emergency-sos.html', 'journey.html', 'index.html']

logout_script = '''
  const profileBtns = document.querySelectorAll('.profile-logout-btn');
  profileBtns.forEach(btn => {
      btn.addEventListener('click', async (e) => {
          e.preventDefault();
          if(confirm("Are you sure you want to log out?")) {
              try {
                  const { logout } = await import('/src/firebase.js');
                  await logout();
                  window.location.replace('login.html');
              } catch (err) {
                  alert("Error logging out!");
              }
          }
      });
  });
'''

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the href="login.html" on the profile pill
    # It looks like: <a href="login.html" class="flex items-center gap-space-sm pl-2 pr-4 py-1.5 bg-primary/20 hover:bg-primary/30 rounded-full transition-all border border-primary/30 cursor-pointer text-decoration-none">
    # We will just replace href="login.html" with href="#" class="... profile-logout-btn"
    content = re.sub(
        r'<a href="login\.html"\s+class="([^"]+)"',
        r'<a href="#" class="\1 profile-logout-btn" title="Click to Log out"',
        content
    )

    # Insert the logout script logic right before </script> in the auth guard
    if 'profile-logout-btn' in logout_script and 'profileBtns.forEach' not in content:
        content = content.replace('</script>', logout_script + '\n</script>')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Fixed profile button loop!")
