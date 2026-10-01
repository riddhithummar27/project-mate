import os

file_path = 'overview.html'
if not os.path.exists(file_path): exit()

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# I will find the whole modal code and rewrite it.
start = content.find('<!-- Start Project Modal -->')
end = content.find('<!-- End Project Modal -->')

if start != -1 and end != -1:
    old_modal = content[start:end+len('<!-- End Project Modal -->')]

    new_modal = '''<!-- Start Project Modal -->
  <div id="projectModal" class="fixed inset-0 z-50 hidden items-center justify-center bg-black/60 backdrop-blur-sm">
    <div class="w-full max-w-lg rounded-3xl bg-surface-container-high p-8 shadow-2xl border border-white/10 relative transform transition-all scale-95 opacity-0" id="projectModalContent">
      <h2 class="text-2xl font-bold text-on-surface mb-2">Initialize Project</h2>
      <p class="text-on-surface-variant text-sm mb-6">Set up your new workspace and invite your squad.</p>
      
      <form id="createProjectForm" class="flex flex-col gap-4">
        
        <!-- Project Name -->
        <div>
          <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Project Name</label>
          <input type="text" id="projName" required placeholder="e.g. ProjectMate Alpha" class="w-full bg-surface-container border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
        </div>
        
        <!-- Description -->
        <div>
          <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Mission Brief</label>
          <textarea id="projDesc" required rows="2" placeholder="What are we building?" class="w-full bg-surface-container border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors resize-none"></textarea>
        </div>

        <!-- GitHub Repo -->
        <div>
          <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">GitHub Repository URL</label>
          <input type="url" id="projRepo" placeholder="https://github.com/username/repo" class="w-full bg-surface-container border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
        </div>

        <!-- Invite Team Members -->
        <div>
          <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Invite Squad (GitHub IDs)</label>
          <div class="flex gap-2">
            <input type="text" id="inviteInput" placeholder="e.g. riddhithummar27" class="w-full bg-surface-container border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
            <button type="button" id="inviteBtn" class="px-6 py-3 rounded-xl bg-tertiary text-white font-bold hover:scale-105 transition-transform flex items-center gap-2">
              <span class="material-symbols-outlined text-[20px]">person_add</span> Add
            </button>
          </div>
          
          <!-- Invited Pills Container -->
          <div id="invitedMembersList" class="flex flex-wrap gap-2 mt-3 empty:hidden"></div>
        </div>

        <div class="mt-6 flex justify-end gap-4">
          <button type="button" id="closeProjectModal" class="px-6 py-2.5 rounded-full text-on-surface hover:bg-white/5 font-bold transition-colors">Cancel</button>
          <button type="submit" class="px-6 py-2.5 rounded-full bg-primary text-white font-bold shadow-[0_0_16px_rgba(139,92,246,0.4)] hover:scale-105 transition-transform">Ignite Project</button>
        </div>
      </form>
    </div>
  </div>

  <script>
    // Demo logic for inviting members
    document.addEventListener('DOMContentLoaded', () => {
      const inviteBtn = document.getElementById('inviteBtn');
      const inviteInput = document.getElementById('inviteInput');
      const membersList = document.getElementById('invitedMembersList');
      
      if(inviteBtn) {
        inviteBtn.addEventListener('click', () => {
          const id = inviteInput.value.trim();
          if(!id) return;
          
          // Show Toast
          if(window.showToast) {
            window.showToast('Collaboration request sent to @' + id + ' via GitHub!');
          }

          // Add Pill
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
<!-- End Project Modal -->'''

    content = content.replace(old_modal, new_modal)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Upgraded modal!")
else:
    print("Modal not found")
