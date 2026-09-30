with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace wrong login link
content = content.replace('href="command-hub.html">Log In</a>', 'href="login.html">Log In</a>')

# Let's also check if "Start a Project" or "Student Sign In" goes to the wrong place
# "Start a Project" -> signup.html
# "Student Sign In" -> login.html

content = content.replace('href="unknown_1.html"', 'href="signup.html"') # in case

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
