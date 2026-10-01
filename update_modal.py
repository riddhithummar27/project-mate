import re

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Fix the dangling </div>v>
content = content.replace('</div>v>', '</div>')

# 1. First let's inject the new HTML for Mentor
mentor_html = '''
        <div>
          <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Mentor Name & GitHub ID</label>
          <div class="flex gap-2">
            <input type="text" id="mentorNameInput" placeholder="Mentor Name (e.g. Dr. Smith)" class="w-1/2 bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
            <input type="text" id="mentorIdInput" placeholder="GitHub ID" class="w-1/2 bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
            <button type="button" id="addMentorBtn" class="px-6 py-3 rounded-xl bg-secondary text-white font-bold transition-transform hover:scale-105 flex items-center gap-2">
              <span class="material-symbols-outlined text-[20px]">school</span> Add
            </button>
          </div>
          <div id="mentorsList" class="flex flex-wrap gap-2 mt-3 empty:hidden"></div>
        </div>
'''

# Find the Invite Squad div and insert mentor after it
invite_squad_html = '''<div id="invitedMembersList" class="flex flex-wrap gap-2 mt-3 empty:hidden"></div>
        </div>'''

if invite_squad_html in content and 'id="mentorNameInput"' not in content:
    content = content.replace(invite_squad_html, invite_squad_html + '\n' + mentor_html)

# 2. Re-write the JavaScript block for Modal logic to remove duplication and add invite functionality
js_start = content.find('// Start Project Modal Logic')
if js_start != -1:
    js_end = content.find('</script>', js_start)
    if js_end != -1:
        new_js = '''// Start Project Modal Logic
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
        inviteBtn.addEventListener('click', () => {
            const ids = inviteInput.value.split(',').map(s => s.trim()).filter(Boolean);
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
        addMentorBtn.addEventListener('click', () => {
            const name = mentorNameInput.value.trim();
            const id = mentorIdInput.value.trim();
            if(name && id) {
                mentorsList.innerHTML += <div class="flex items-center gap-2 bg-secondary/20 border border-secondary/50 text-secondary px-3 py-1.5 rounded-full text-sm font-bold animate-pulse" data-name="" data-id="">
                  <span class="material-symbols-outlined text-[16px]">school</span>
                   ()
                </div>;
                mentorNameInput.value = '';
                mentorIdInput.value = '';
            }
        });
    }

    if(openProjectBtn && projectModal) {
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
'''
        # We also need to strip out any duplicate // Start Project Modal Logic that might exist before js_start.
        # Actually just replace the block.
        content = content[:js_start] + new_js + content[js_end:]
        
        # Clean up any leftover duplicate declarations from before js_start if they exist.
        pattern_dup = re.compile(r'const openProjectBtn = document\.getElementById\(\'openStartProjectBtn\'\);.*?startProjectForm\.addEventListener\(\'submit\'.*?\}\);', re.DOTALL)
        # We don't want to accidentally wipe out the one we just added. We added it at js_start.
        # So we just replace all, and THEN append new_js at the end of the script tag!
        
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Updated overview.html with squad and mentor logic!")

