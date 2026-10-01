import os

file_path = 'squad-chat.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Let's remove the global button interceptor entirely from squad-chat.html since it's breaking our custom buttons
start = content.find('// All unlinked buttons should show a toast!')
end = content.find('</script>', start)

if start != -1 and end != -1:
    to_remove = content[start:end]
    content = content.replace(to_remove, '')
    print("Removed global interceptor from squad-chat.html!")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
