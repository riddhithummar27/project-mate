import os

# 1. Rename files
os.rename('index.html', 'overview.html')
os.rename('unknown_1.html', 'index.html')

# 2. Update navigation links in all html files
html_files = [f for f in os.listdir('.') if f.endswith('.html') and not f.startswith('raw')]

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Replace href="index.html" with href="overview.html" IF IT IS IN THE NAV BAR
    # Wait, the navbar has data-path="overview" href="index.html"
    content = content.replace('href="index.html">Overview</a>', 'href="overview.html">Overview</a>')
    
    # Let's just do a generic replace for href="index.html" but ONLY in the nav bar
    # Actually, in ProjectMate, clicking the Logo or "Overview" went to index.html
    # Let's change Overview to overview.html
    content = content.replace('data-path="overview" href="index.html"', 'data-path="overview" href="overview.html"')
    
    # For the landing page (now index.html), the "Overview" link will point to overview.html
    
    # Are there any links to unknown_1.html that we should change to index.html?
    content = content.replace('href="unknown_1.html"', 'href="index.html"')
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Renamed index.html to overview.html and unknown_1.html to index.html")
