import re

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace href="#" with actual html file names based on data-path
def repl(m):
    data_path = m.group(1)
    if data_path == 'overview':
        return 'href="overview.html"'
    elif data_path == 'command-hub':
        return 'href="command-hub.html"'
    elif data_path == 'task-constellation':
        return 'href="task-constellation.html"'
    elif data_path == 'team-orbit':
        return 'href="team-orbit.html"'
    elif data_path == 'journey':
        return 'href="journey.html"'
    elif data_path == 'emergency-sos':
        return 'href="emergency-sos.html"'
    elif data_path == 'squad-chat':
        return 'href="squad-chat.html"'
    return m.group(0)

# Pattern looks for data-path="..." href="#"
pattern = re.compile(r'data-path="([^"]+)"\s*href="#"')
if pattern.search(content):
    content = pattern.sub(repl, content)
    
    # Also there might be href="#" data-path="..." depending on order
    pattern2 = re.compile(r'href="#"\s*data-path="([^"]+)"')
    content = pattern2.sub(repl, content)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed navigation links in command-hub.html!")
else:
    print("Could not find links to fix.")

