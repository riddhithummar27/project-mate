import re
import sys

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# I will find all the messy script blocks at the end and replace them.
# The mess starts around `// All unlinked buttons should show a toast!` or just `<!-- Toast Notification System -->`.
# Let's find `<style>` for toast, and then we'll clean everything after it.
toast_idx = content.find('<style>\n  .toast {')
if toast_idx == -1:
    print("Could not find toast styles")
    sys.exit(1)

# Let's find the closing `</style>` for the toast
style_end = content.find('</style>', toast_idx)
if style_end == -1:
    print("Could not find end of style")
    sys.exit(1)

# We will KEEP the toast container and style, but REPLACE everything after `</style>`
clean_content = content[:style_end + 8]

# And now we append the perfect javascript
clean_javascript = """
<script type="module">
  // Toast Logic
  window.showToast = function(message) {
      const container = document.getElementById('toastContainer');
      if(!container) return;
      const toast = document.createElement('div');
      toast.className = 'toast flex items-center gap-3 px-4 py-3 rounded-xl border border-white/10 shadow-lg text-on-surface font-label-md tracking-wider transform translate-y-4 opacity-0 transition-all duration-300';
      toast.innerHTML = `<span class="material-symbols-outlined text-primary">info</span><span>${message}</span>`;
      container.appendChild(toast);
      
      requestAnimationFrame(() => {
          toast.classList.remove('translate-y-4', 'opacity-0');
          toast.classList.add('translate-y-0', 'opacity-100');
      });

      setTimeout(() => {
          toast.classList.remove('translate-y-0', 'opacity-100');
          toast.classList.add('translate-y-4', 'opacity-0');
          setTimeout(() => toast.remove(), 300);
      }, 3000);
  };

  document.addEventListener('DOMContentLoaded', () => {
      // General buttons
      const launchBtn = document.querySelector('button.btn-3d');
      if (launchBtn && launchBtn.textContent.includes('Launch Your Squad')) {
          launchBtn.addEventListener('click', () => window.location.href = 'command-hub.html');
      }

      const tiltCards = document.querySelectorAll('.tilt-card');
      tiltCards.forEach(card => {
          card.addEventListener('click', () => window.location.href = 'team-orbit.html');
      });

      const taskBoxes = document.querySelectorAll('.grid-cols-2 .bg-surface-container, .grid-cols-1 .bg-surface-container');
      taskBoxes.forEach(box => {
          box.style.cursor = 'pointer';
          box.addEventListener('click', (e) => {
              if (e.target.closest('button')) return;
              window.location.href = 'task-constellation.html';
          });
      });

      // Profile Logic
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

      // Start Project Modal Logic
      const openProjectBtn = document.getElementById('openStartProjectBtn');
      const projectModal = document.getElementById('startProjectModal');
      const projectModalInner = document.getElementById('startProjectModalInner');
      const closeProjectModal = document.getElementById('closeProjectModal');
      const startProjectForm = document.getElementById('startProjectForm');
      
      // Squad Logic
      const inviteInput = document.getElementById('inviteInput');
      const inviteBtn = document.getElementById('inviteBtn');
      const invitedMembersList = document.getElementById('invitedMembersList');
      
      if(inviteBtn) {
          inviteBtn.addEventListener('click', (e) => {
              e.preventDefault();
              e.stopPropagation();
              const ids = inviteInput.value.split(',').map(s => s.trim()).filter(Boolean);
              if(ids.length === 0) return;
              
              if(window.showToast) {
                  window.showToast(`Collaboration request sent to ${ids.join(', ')} via GitHub!`);
              }

              ids.forEach(id => {
                  invitedMembersList.innerHTML += `<div class="flex items-center gap-2 bg-primary/20 border border-primary/50 text-primary px-3 py-1.5 rounded-full text-sm font-bold animate-pulse" data-id="${id}">
                    <span class="material-symbols-outlined text-[16px]">check_circle</span>
                    ${id}
                  </div>`;
              });
              inviteInput.value = '';
          });
      }

      // Mentor Logic
      const mentorNameInput = document.getElementById('mentorNameInput');
      const mentorIdInput = document.getElementById('mentorIdInput');
      const addMentorBtn = document.getElementById('addMentorBtn');
      const mentorsList = document.getElementById('mentorsList');

      if(addMentorBtn) {
          addMentorBtn.addEventListener('click', (e) => {
              e.preventDefault();
              e.stopPropagation();
              const name = mentorNameInput.value.trim();
              const id = mentorIdInput.value.trim();
              if(name && id) {
                  if(window.showToast) {
                      window.showToast(`Added Mentor: ${name}`);
                  }
                  mentorsList.innerHTML += `<div class="flex items-center gap-2 bg-secondary/20 border border-secondary/50 text-secondary px-3 py-1.5 rounded-full text-sm font-bold animate-pulse" data-name="${name}" data-id="${id}">
                    <span class="material-symbols-outlined text-[16px]">school</span>
                    ${name} (${id})
                  </div>`;
                  mentorNameInput.value = '';
                  mentorIdInput.value = '';
              }
          });
      }

      if(openProjectBtn && projectModal && startProjectForm) {
          openProjectBtn.addEventListener('click', () => {
              projectModal.classList.remove('hidden');
              setTimeout(() => {
                  projectModalInner.classList.remove('scale-95', 'opacity-0');
                  projectModalInner.classList.add('scale-100', 'opacity-100');
              }, 10);
          });

          closeProjectModal.addEventListener('click', () => {
              projectModalInner.classList.remove('scale-100', 'opacity-100');
              projectModalInner.classList.add('scale-95', 'opacity-0');
              setTimeout(() => projectModal.classList.add('hidden'), 200);
          });

          startProjectForm.addEventListener('submit', async (e) => {
              e.preventDefault();
              const name = document.getElementById('newProjectName').value;
              const desc = document.getElementById('newProjectDesc').value;
              const repo = document.getElementById('newProjectRepo').value;
              
              const members = Array.from(invitedMembersList.children).map(child => child.dataset.id).filter(Boolean);
              
              const mentors = Array.from(mentorsList.children).map(child => ({
                  name: child.dataset.name,
                  id: child.dataset.id
              })).filter(m => m.id);
              
              if(!name) {
                  alert("Project name is required.");
                  return;
              }
              try {
                  const { createProject } = await import('/src/firebase.js');
                  await createProject({ name, description: desc, repo, members, mentors });
                  window.location.href = 'command-hub.html';

              } catch (error) {
                  console.error(error);
                  alert("Failed to create project: " + error.message);
              }
          });
      }

      // Theme logic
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
</body>
</html>
"""

final_html = clean_content + "\n" + clean_javascript

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(final_html)

print("Properly wiped out old script logic and replaced with a single correct one.")

