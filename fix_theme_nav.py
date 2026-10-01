import os
import re

html_files = ['overview.html', 'command-hub.html', 'task-constellation.html', 'team-orbit.html', 'journey.html', 'emergency-sos.html', 'index.html', 'login.html', 'signup.html', 'squad-chat.html']

light_theme_css = '''
<style id="light-theme-vars">
  html.light-mode {
    --c-surface: 250 248 255;
    --c-background: 250 248 255;
    --c-surface-container-highest: 235 230 245;
    --c-surface-container-high: 240 235 250;
    --c-surface-container: 245 242 255;
    --c-surface-container-low: 248 245 255;
    --c-surface-container-lowest: 255 255 255;
    --c-on-surface: 20 15 30;
    --c-on-surface-variant: 80 75 90;
    --c-on-background: 20 15 30;
    --c-primary: 100 50 220;
    --c-primary-container: 220 200 255;
    --c-on-primary-container: 40 10 100;
  }
  html.light-mode body {
    color: rgb(20, 15, 30);
  }
  html.light-mode .text-on-surface {
    color: rgb(20, 15, 30);
  }
  html.light-mode .text-on-surface-variant {
    color: rgb(80, 75, 90);
  }
  html.light-mode .border-white\\/10, html.light-mode .border-white\\/5 {
    border-color: rgba(0,0,0,0.1);
  }
</style>
'''

theme_script = '''
<script id="theme-logic">
  document.addEventListener('DOMContentLoaded', () => {
    const themeBtn = document.getElementById('navThemeToggle');
    if(themeBtn) {
      themeBtn.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        document.documentElement.classList.toggle('light-mode');
        const icon = themeBtn.querySelector('span');
        if(document.documentElement.classList.contains('light-mode')) {
          icon.textContent = 'dark_mode';
          if(window.showToast) window.showToast('Switched to Light Mode!');
        } else {
          icon.textContent = 'light_mode';
          if(window.showToast) window.showToast('Switched to Dark Mode!');
        }
      });
    }
  });
</script>
'''

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Inject light theme CSS
    if 'id="light-theme-vars"' not in content:
        content = content.replace('</head>', light_theme_css + '\n</head>')

    # 2. Inject theme toggle logic
    if 'id="theme-logic"' not in content:
        content = content.replace('</body>', theme_script + '\n</body>')

    # 3. Fix nav highlight in squad-chat
    if file == 'squad-chat.html':
        # Remove active from Overview
        content = re.sub(
            r'<a class="px-3 2xl:px-4 py-1\.5 font-label-md text-label-md transition-all bg-primary-container text-white rounded-full shadow-\[0_0_16px_rgba\(139,92,246,0\.6\)\]" data-path="overview" href="overview\.html">Overview</a>',
            r'<a class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full" data-path="overview" href="overview.html">Overview</a>',
            content
        )
        # Add active to Squad Chat
        content = re.sub(
            r'<a class="px-3 2xl:px-4 py-1\.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full" data-path="squad-chat" href="squad-chat\.html">Squad Chat</a>',
            r'<a class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md transition-all bg-primary-container text-white rounded-full shadow-[0_0_16px_rgba(139,92,246,0.6)]" data-path="squad-chat" href="squad-chat.html">Squad Chat</a>',
            content
        )

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Added Light Theme toggle and fixed squad-chat nav!")
