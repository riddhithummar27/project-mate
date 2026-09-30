import os

with open('command-hub.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We need to make sure the main content aligns with the header.
# Let's just remove px-gutter-mobile lg:px-margin from the max-w-[1800px] div,
# and instead wrap the max-w-[1800px] div in a div that has px-gutter-mobile lg:px-margin.
# Actually, the header has px-gutter on the outside, and max-w inside.

old_str = '<div class="relative w-full max-w-[1800px] mx-auto px-gutter-mobile lg:px-margin space-y-space-xl">'
new_str = '<div class="w-full px-gutter-mobile lg:px-margin"><div class="relative w-full max-w-[1800px] mx-auto space-y-space-xl">'

content = content.replace(old_str, new_str)

# Don't forget to add an extra closing div before </main>
content = content.replace('</div></main>', '</div></div></main>')

with open('command-hub.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Updated command-hub.html")
