import re

files = ['overview.html', 'command-hub.html', 'task-constellation.html', 'team-orbit.html', 'squad-chat.html']

for file_path in files:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # Find the script block and inject notifications listener
        if 'DOMContentLoaded' in content:
            notif_script = '''
      // Notifications Link
      const notifBtns = document.querySelectorAll('button');
      notifBtns.forEach(btn => {
          if (btn.textContent.includes('notifications') && btn.innerHTML.includes('material-symbols')) {
              btn.addEventListener('click', (e) => {
                  e.preventDefault();
                  window.location.href = 'notifications.html';
              });
          }
      });
'''
            if '// Notifications Link' not in content:
                # insert after DOMContentLoaded
                idx = content.find("document.addEventListener('DOMContentLoaded',")
                if idx != -1:
                    bracket_idx = content.find("{", idx)
                    if bracket_idx != -1:
                        content = content[:bracket_idx+1] + notif_script + content[bracket_idx+1:]
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(content)
                        print(f"Added notifications link script to {file_path}")
    except Exception as e:
        print(f"Skipping {file_path}: {e}")

