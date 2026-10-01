import re

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# We need to completely wipe out any block starting with // Start Project Modal Logic
# First, let's find the FIRST occurrence of // Start Project Modal Logic
# Or better yet, we can find const openProjectBtn = document.getElementById('openStartProjectBtn');

pattern = re.compile(r'// Start Project Modal Logic.*?(?=</script>)', re.DOTALL)
content = re.sub(pattern, '', content)

pattern2 = re.compile(r'const openProjectBtn = document\.getElementById\(\'openStartProjectBtn\'\);.*?startProjectForm\.addEventListener.*?\}\);', re.DOTALL)
content = re.sub(pattern2, '', content)

# Remove any lingering "const startProjectForm = document.getElementById('startProjectForm');"
content = re.sub(r'const startProjectForm = document\.getElementById\(\'startProjectForm\'\);', '', content)

# Clean up empty script tags
content = re.sub(r'<script>\s*</script>', '', content)

new_script = '''
<script type="module">
  document.addEventListener('DOMContentLoaded', () => {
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
                window.showToast(Collaboration request sent to  via GitHub!);
            }

            ids.forEach(id => {
                invitedMembersList.innerHTML += <div class="flex items-center gap-2 bg-primary/20 border border-primary/50 text-primary px-3 py-1.5 rounded-full text-sm font-bold animate-pulse" data-id="">
                  <span class="material-symbols-outlined text-[16px]">check_circle</span>
                  
                </div>;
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
                    window.showToast(Added Mentor: );
                }
                mentorsList.innerHTML += <div class="flex items-center gap-2 bg-secondary/20 border border-secondary/50 text-secondary px-3 py-1.5 rounded-full text-sm font-bold animate-pulse" data-name="" data-id="">
                  <span class="material-symbols-outlined text-[16px]">school</span>
                   ()
                </div>;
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
            
            // Get Squad
            const members = Array.from(invitedMembersList.children).map(child => child.dataset.id).filter(Boolean);
            
            // Get Mentors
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
  });
</script>
'''

# Find the end of body and inject the new script
content = content.replace('</body>', new_script + '\n</body>')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Applied final clean script!")
