import os
import re

file_path = 'overview.html'
if os.path.exists(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add a toast container
    toast_html = '''
<!-- Toast Notification System -->
<div id="toastContainer" class="fixed bottom-4 right-4 z-[9999] flex flex-col gap-2"></div>
<style>
  .toast {
      background-color: rgba(20, 18, 24, 0.95);
      backdrop-filter: blur(8px);
      color: #fff;
      padding: 12px 24px;
      border-radius: 99px;
      border: 1px solid rgba(255,255,255,0.1);
      box-shadow: 0 4px 12px rgba(0,0,0,0.5);
      font-size: 14px;
      font-weight: 500;
      transform: translateY(100%);
      opacity: 0;
      transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  }
  .toast.show {
      transform: translateY(0);
      opacity: 1;
  }
</style>
'''
    if 'id="toastContainer"' not in content:
        content = content.replace('</body>', toast_html + '\n</body>')

    script = '''
<script>
  window.showToast = function(msg) {
      const container = document.getElementById('toastContainer');
      const toast = document.createElement('div');
      toast.className = 'toast flex items-center gap-2 text-primary';
      toast.innerHTML = <span class="material-symbols-outlined text-[18px]">info</span> ;
      container.appendChild(toast);
      
      // Animate in
      setTimeout(() => toast.classList.add('show'), 10);
      
      // Animate out and remove
      setTimeout(() => {
          toast.classList.remove('show');
          setTimeout(() => toast.remove(), 300);
      }, 3000);
  };

  document.addEventListener('DOMContentLoaded', () => {
      // Launch Your Squad Button -> Goes to Command Hub
      const launchBtn = document.querySelector('button.btn-3d');
      if (launchBtn && launchBtn.textContent.includes('Launch Your Squad')) {
          launchBtn.addEventListener('click', () => window.location.href = 'command-hub.html');
      }

      // Team Member Cards -> Goes to Team Orbit
      const tiltCards = document.querySelectorAll('.tilt-card');
      tiltCards.forEach(card => {
          card.addEventListener('click', () => window.location.href = 'team-orbit.html');
      });

      // Tasks Cards -> Goes to Task Constellation
      // Task cards usually have the bg-surface-container border etc. Let's target the inner grid items.
      const taskBoxes = document.querySelectorAll('.grid-cols-2 .bg-surface-container, .grid-cols-1 .bg-surface-container');
      taskBoxes.forEach(box => {
          // If it's a specific task or chaos card
          box.style.cursor = 'pointer';
          box.addEventListener('click', (e) => {
              if (e.target.closest('button')) return; // Ignore if they clicked a button inside
              window.location.href = 'task-constellation.html';
          });
      });

      // All unlinked buttons should show a toast!
      const allButtons = document.querySelectorAll('button:not(#openStartProjectBtn):not(#closeProjectModal):not([type="submit"]):not(.profile-logout-btn):not(.btn-3d)');
      allButtons.forEach(btn => {
          if (!btn.hasAttribute('data-has-listener')) {
              btn.setAttribute('data-has-listener', 'true');
              btn.addEventListener('click', (e) => {
                  e.preventDefault();
                  e.stopPropagation();
                  // Check icon to decide message
                  if(btn.textContent.includes('light_mode') || btn.textContent.includes('dark_mode')) {
                      showToast("Theme switched!");
                  } else if (btn.textContent.includes('search')) {
                      showToast("Search command palette opening...");
                  } else if (btn.textContent.includes('notifications')) {
                      showToast("You have 3 new alerts!");
                  } else if (btn.textContent.includes('bolt') || btn.textContent.includes('add')) {
                      showToast("Action triggered!");
                  } else {
                      showToast("Feature coming soon in backend phase!");
                  }
              });
          }
      });
  });
</script>
'''
    if 'window.showToast' not in content:
        content = content.replace('</body>', script + '\n</body>')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
print("Interactive links added to overview!")
