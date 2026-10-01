import os
import re

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the createProject logic in startProjectForm
old_logic = '''
            const name = document.getElementById('newProjectName').value;
            const desc = document.getElementById('newProjectDesc').value;
            if(!name) {
                alert("Project name is required.");
                return;
            }
            try {
                const { createProject } = await import('/src/firebase.js');
                await createProject({ name, description: desc });
                alert("Project created successfully!");
                window.location.reload();
            } catch (error) {
'''

new_logic = '''
            const name = document.getElementById('newProjectName').value;
            const desc = document.getElementById('newProjectDesc').value;
            const repo = document.getElementById('newProjectRepo').value;
            const membersList = document.getElementById('invitedMembersList');
            const members = Array.from(membersList.children).map(child => child.dataset.id).filter(Boolean);
            
            if(!name) {
                alert("Project name is required.");
                return;
            }
            try {
                const { createProject } = await import('/src/firebase.js');
                await createProject({ name, description: desc, repo, members });
                // Instead of reload, go to command-hub
                window.location.href = 'command-hub.html';
            } catch (error) {
'''

if old_logic in content:
    content = content.replace(old_logic, new_logic)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Updated startProjectForm in overview.html")
else:
    print("Could not find old logic in overview.html")

