import os

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# The broken line is:
# h1.innerHTML = ACTIVE PROJECT,<br/><span class="text-primary-container"></span>;

bad_line = 'h1.innerHTML = ACTIVE PROJECT,<br/><span class="text-primary-container"></span>;'
good_line = 'h1.innerHTML = ACTIVE PROJECT,<br/><span class="text-primary-container"></span>;'

if bad_line in content:
    content = content.replace(bad_line, good_line)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed backticks!")
else:
    print("Could not find exact bad line, trying regex...")
    import re
    # Try to find something like: h1.innerHTML = ACTIVE PROJECT...
    pattern = re.compile(r'h1\.innerHTML = ACTIVE PROJECT,<br/><span class="text-primary-container">.*?</span>;')
    
    def repl(m):
        return 'h1.innerHTML = ACTIVE PROJECT,<br/><span class="text-primary-container"></span>;'
        
    if pattern.search(content):
        content = pattern.sub(repl, content)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Fixed backticks using regex!")
    else:
        print("Still couldn't find the line!")
