import os

file_path = 'team-orbit.html'
if not os.path.exists(file_path): exit()

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

repo_link = "https://github.com/riddhithummar27/project-mate"

# Replace data-url attributes
content = content.replace('data-url="https://github.com/riddhithummar27"', f'data-url="{repo_link}"')
content = content.replace('data-url="https://github.com/anushka"', f'data-url="{repo_link}"')
content = content.replace('data-url="https://github.com/om"', f'data-url="{repo_link}"')
content = content.replace('data-url="https://github.com/harshil"', f'data-url="{repo_link}"')

# Replace href attributes
content = content.replace('href="https://github.com/riddhithummar27"', f'href="{repo_link}"')
content = content.replace('href="https://github.com/anushka"', f'href="{repo_link}"')
content = content.replace('href="https://github.com/om"', f'href="{repo_link}"')
content = content.replace('href="https://github.com/harshil"', f'href="{repo_link}"')

# Also, if they click the entire button, it should also just open the link instead of only switching data?
# No, they want to switch data AND open the link. 
# Wait, if they click the tiny icon it opens the link. If they click the button, it switches data. That's perfect for a demo.

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated all GitHub links to the actual repo!")
