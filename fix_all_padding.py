import os

files = [f for f in os.listdir('.') if f.endswith('.html') and f != 'command-hub.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    original = content
    
    # Remove px-gutter-mobile lg:px-margin from any max-w-[1800px] sections or divs
    # This prevents double padding or inset misalignment
    content = content.replace('max-w-[1800px] mx-auto px-gutter-mobile lg:px-margin', 'max-w-[1800px] mx-auto')
    
    # Also remove it if they are separated differently
    # But wait, there might be other permutations. 
    # Just replacing the known ones is safer.
    
    # Now, add it to the wrapper right after <main>
    if 'w-full pt-20' in content:
        # e.g., <main class="w-full pt-20 pb-32 bg-surface"><div class="flex flex-col w-full overflow-hidden">
        # we can just add px-gutter-mobile lg:px-margin to the flex flex-col w-full wrapper!
        if '<div class="flex flex-col w-full overflow-hidden">' in content:
            content = content.replace('<div class="flex flex-col w-full overflow-hidden">', '<div class="flex flex-col w-full overflow-hidden px-gutter-mobile lg:px-margin">')
        elif '<div class="flex flex-col w-full">' in content:
            content = content.replace('<div class="flex flex-col w-full">', '<div class="flex flex-col w-full px-gutter-mobile lg:px-margin">')
            
    if content != original:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Fixed padding in {file}")

