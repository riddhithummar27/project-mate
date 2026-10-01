import os
import re

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

pattern = re.compile(r"const name = document\.getElementById\('newProjectName'\)\.value;\s*const desc = document\.getElementById\('newProjectDesc'\)\.value;.*?await createProject\(\{ name, description: desc \}\);\s*(?:alert\(\"Project created successfully!\"\);\s*)?window\.location\.reload\(\);", re.DOTALL)

def repl(m):
    return '''const name = document.getElementById('newProjectName').value;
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
                window.location.href = 'command-hub.html';
'''

if pattern.search(content):
    content = pattern.sub(repl, content)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Replaced with regex in overview.html")
else:
    print("Could not find pattern")

