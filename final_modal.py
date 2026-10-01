import os

file_path = 'overview.html'
if not os.path.exists(file_path): exit()

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

old_modal = '''<!-- Start Project Modal -->
<div id="startProjectModal" class="fixed inset-0 z-50 hidden bg-black/60 backdrop-blur-sm flex items-center justify-center">
  <div class="bg-surface-container w-full max-w-md rounded-3xl border border-white/10 p-6 shadow-2xl transform transition-all scale-95 opacity-0" id="startProjectModalInner">
    <div class="flex justify-between items-center mb-6">
      <h3 class="text-xl font-bold text-on-surface">Start a New Project</h3>
      <button id="closeProjectModal" class="text-on-surface-variant hover:text-on-surface transition-colors">
        <span class="material-symbols-outlined">close</span>
      </button>
    </div>
    <form id="startProjectForm" class="flex flex-col gap-4">
      <div>
        <label class="block text-sm font-medium text-on-surface-variant mb-1">Project Name</label>
        <input type="text" id="newProjectName" required class="w-full bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors" placeholder="e.g. Hyperion Pavilion">
      </div>
      <div>
        <label class="block text-sm font-medium text-on-surface-variant mb-1">Description</label>
        <textarea id="newProjectDesc" required rows="3" class="w-full bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors" placeholder="Briefly describe the project goals..."></textarea>
      </div>
      <button type="submit" class="w-full mt-4 bg-primary text-on-primary py-3 rounded-full font-bold hover:bg-primary-fixed transition-colors">
        Create Project
      </button>
    </form>
  </div>
</div>'''

new_modal = '''<!-- Start Project Modal -->
<div id="startProjectModal" class="fixed inset-0 z-50 hidden bg-black/60 backdrop-blur-sm flex items-center justify-center">
  <div class="bg-surface-container w-full max-w-lg rounded-3xl border border-white/10 p-8 shadow-2xl transform transition-all scale-95 opacity-0" id="startProjectModalInner">
    
    <div class="flex justify-between items-center mb-6">
      <div>
        <h3 class="text-2xl font-bold text-on-surface">Start a New Project</h3>
        <p class="text-sm text-on-surface-variant mt-1">Initialize your mission control center.</p>
      </div>
      <button id="closeProjectModal" class="text-on-surface-variant hover:text-on-surface transition-colors">
        <span class="material-symbols-outlined">close</span>
      </button>
    </div>
    
    <form id="startProjectForm" class="flex flex-col gap-4">
      
      <div>
        <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Project Name</label>
        <input type="text" id="newProjectName" required class="w-full bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors" placeholder="e.g. ProjectMate Alpha">
      </div>
      
      <div>
        <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Description</label>
        <textarea id="newProjectDesc" required rows="2" class="w-full bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors" placeholder="Briefly describe the project goals..."></textarea>
      </div>

      <div>
        <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">GitHub Repository URL</label>
        <input type="url" id="newProjectRepo" placeholder="https://github.com/riddhithummar27/project-mate" class="w-full bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
      </div>

      <div>
        <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Invite Squad (GitHub IDs)</label>
        <div class="flex gap-2">
          <input type="text" id="inviteInput" placeholder="e.g. anushka, om, harshil" class="w-full bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
          <button type="button" id="inviteBtn" class="px-6 py-3 rounded-xl bg-tertiary text-white font-bold transition-transform hover:scale-105 flex items-center gap-2">
            <span class="material-symbols-outlined text-[20px]">person_add</span> Add
          </button>
        </div>
        <div id="invitedMembersList" class="flex flex-wrap gap-2 mt-3 empty:hidden"></div>
      </div>

      <button type="submit" class="w-full mt-4 bg-primary text-white py-3 rounded-xl font-bold shadow-[0_0_16px_rgba(139,92,246,0.4)] hover:scale-[1.02] transition-transform">
        Ignite Project
      </button>
    </form>
  </div>
</div>'''

if old_modal in content:
    content = content.replace(old_modal, new_modal)
    print("Replaced old modal!")
else:
    # Use regex as fallback to match whitespace differences
    import re
    pattern = re.compile(r'<!-- Start Project Modal -->.*?</form>\s*</div>\s*</div>', re.DOTALL)
    if pattern.search(content):
        content = pattern.sub(new_modal, content)
        print("Replaced using regex!")
    else:
        print("Could not find modal at all!")

# Inject invite button logic
script = '''
<script id="modalInviteLogic">
  document.addEventListener('DOMContentLoaded', () => {
    const inviteBtn = document.getElementById('inviteBtn');
    const inviteInput = document.getElementById('inviteInput');
    const membersList = document.getElementById('invitedMembersList');
    
    if(inviteBtn) {
      inviteBtn.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        
        const id = inviteInput.value.trim();
        if(!id) return;
        
        if(window.showToast) {
          window.showToast('Collaboration request sent to @' + id + ' via GitHub!');
        }

        membersList.innerHTML += 
          <div class="flex items-center gap-2 bg-primary/20 border border-primary/50 text-primary px-3 py-1.5 rounded-full text-sm font-bold animate-pulse">
            <span class="material-symbols-outlined text-[16px]">check_circle</span>
            
          </div>
        ;
        
        inviteInput.value = '';
      });
    }
  });
</script>
'''

if 'id="modalInviteLogic"' not in content:
    content = content.replace('</body>', script + '\n</body>')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
