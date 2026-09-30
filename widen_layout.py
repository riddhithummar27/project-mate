import os

for file in os.listdir("."):
    if file.endswith(".html") and file != "index.html":
        with open(file, "r", encoding="utf-8") as f:
            content = f.read()
            
        original = content
        
        # Replace max-w-7xl with max-w-[1800px]
        content = content.replace("max-w-7xl", "max-w-[1800px]")
        
        # Check if there are other max-w wrappers like max-w-6xl
        content = content.replace("max-w-6xl", "max-w-[1800px]")
        
        # Check if any main layout wrapper doesn't have max-w-[1800px]
        
        if content != original:
            with open(file, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"Updated max-width in {file}")

