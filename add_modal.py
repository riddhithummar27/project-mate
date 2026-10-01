import os
import re

file_path = 'overview.html'
if os.path.exists(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Create the modal HTML
    modal_html = '''
<!-- Start Project Modal -->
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
</div>
'''

    # Insert modal before closing body
    if 'id="startProjectModal"' not in content:
        content = content.replace('</body>', modal_html + '\n</body>')
    
    # We need to give the 'Start a Project' button an ID
    content = re.sub(r'(<button)([^>]*?)(>[\s\n]*<span>Start a Project</span>)', r'\1 id="openStartProjectBtn"\2\3', content)

    # Now add the script logic
    script_logic = '''
  // Start Project Modal Logic
  const openProjectBtn = document.getElementById('openStartProjectBtn');
  const projectModal = document.getElementById('startProjectModal');
  const projectModalInner = document.getElementById('startProjectModalInner');
  const closeProjectModal = document.getElementById('closeProjectModal');
  const startProjectForm = document.getElementById('startProjectForm');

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
          try {
              const { createProject } = await import('/src/firebase.js');
              await createProject({ name, description: desc });
              alert("Project created successfully!");
              window.location.reload();
          } catch (error) {
              console.error(error);
              alert("Failed to create project: " + error.message);
          }
      });
  }
'''
    content = content.replace('</script>', script_logic + '\n</script>')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
print("Project Modal created!")
