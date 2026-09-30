import os
import re

# Read the perfect header from index.html
with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Match the <header>...</header> block
header_match = re.search(r'<header.*?</header>', content, flags=re.DOTALL)
if header_match:
    perfect_header = header_match.group(0)
else:
    print("Could not find header in index.html")
    exit(1)

html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    if file == 'index.html': continue
    
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Find header and replace it
    new_content = re.sub(r'<header.*?</header>', perfect_header, content, count=1, flags=re.DOTALL)
    
    # We must also update the aria-current="page" to the correct link!
    # Strip all aria-current="page" from the perfect_header inside new_content
    # And then add it to the correct href
    
    # Remove existing aria-current="page"
    new_content = new_content.replace('aria-current="page" ', '')
    new_content = new_content.replace('bg-primary-container text-on-primary-container rounded-full shadow-lg', 'text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high rounded-full transition-all')
    
    # Add to current file
    if file == 'command-hub.html':
        new_content = new_content.replace(f'href="{file}"', f'aria-current="page" class="tactile-btn px-3 2xl:px-4 py-1.5 font-label-md transition-all bg-primary-container text-on-primary-container rounded-full shadow-lg" data-path="command-hub" href="{file}"')
    elif file == 'task-constellation.html':
        new_content = new_content.replace(f'href="{file}"', f'aria-current="page" class="tactile-btn px-3 2xl:px-4 py-1.5 font-label-md transition-all bg-primary-container text-on-primary-container rounded-full shadow-lg" data-path="task-constellation" href="{file}"')
    elif file == 'team-orbit.html':
        new_content = new_content.replace(f'href="{file}"', f'aria-current="page" class="tactile-btn px-3 2xl:px-4 py-1.5 font-label-md transition-all bg-primary-container text-on-primary-container rounded-full shadow-lg" data-path="team-orbit" href="{file}"')
    elif file == 'journey.html':
        new_content = new_content.replace(f'href="{file}"', f'aria-current="page" class="tactile-btn px-3 2xl:px-4 py-1.5 font-label-md transition-all bg-primary-container text-on-primary-container rounded-full shadow-lg" data-path="journey" href="{file}"')
    elif file == 'emergency-sos.html':
        new_content = new_content.replace(f'href="{file}"', f'aria-current="page" class="tactile-btn px-3 2xl:px-4 py-1.5 font-label-md transition-all bg-primary-container text-on-primary-container rounded-full shadow-lg" data-path="emergency-sos" href="{file}"')

    # Remove the broken class="tactile-btn px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high rounded-full transition-all" aria-current
    new_content = new_content.replace('class="tactile-btn px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high rounded-full transition-all" aria-current', 'aria-current')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(new_content)
        
    print(f"Updated header in {file}")

