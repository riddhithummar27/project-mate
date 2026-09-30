import os
import re

files = {
    'raw1.html': 'index.html',
    'raw2.html': 'task-constellation.html',
    'raw3.html': 'team-orbit.html'
}

for src, dst in files.items():
    if os.path.exists(src):
        with open(src, 'r', encoding='utf-8') as f:
            html = f.read()
        
        # Update links
        html = re.sub(r'href="#"[^>]*data-path="overview"', 'href="index.html"', html)
        html = re.sub(r'href="#"[^>]*data-path="task-constellation"', 'href="task-constellation.html"', html)
        html = re.sub(r'href="#"[^>]*data-path="team-orbit"', 'href="team-orbit.html"', html)
        
        # Ensure tailwind script is present for v3 via CDN since we're using static HTML now
        # But wait, we can just let Vite handle it if we have a <link rel="stylesheet" href="style.css">
        # or we just inject tailwind CDN for foolproof hackathon rendering
        if 'cdn.tailwindcss.com' not in html:
            html = html.replace('</head>', '<script src="https://cdn.tailwindcss.com"></script>\n</head>')
        
        with open(dst, 'w', encoding='utf-8') as f:
            f.write(html)
        print(f'Wrote {dst}')

# Create a login.html that matches the theme
login_html = """<!DOCTYPE html>
<html class="dark" lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Login - ProjectMate</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: "class",
      theme: {
        extend: {
          colors: {
            "surface": "#15111d",
            "surface-container": "#221e2a",
            "surface-container-high": "#2c2835",
            "primary": "#d0bcff",
            "on-primary": "#3c0091",
            "on-surface": "#e8dff1",
            "on-surface-variant": "#cbc3d7"
          },
          fontFamily: {
            "display-xl": ["Syne", "sans-serif"],
            "body-md": ["Plus Jakarta Sans", "sans-serif"]
          }
        }
      }
    }
  </script>
</head>
<body class="bg-surface text-on-surface min-h-screen flex items-center justify-center p-4">
  <div class="max-w-md w-full bg-surface-container p-8 rounded-3xl shadow-xl border border-surface-container-high">
    <div class="text-center mb-8">
      <h1 class="text-3xl font-display-xl text-primary font-bold mb-2">ProjectMate</h1>
      <p class="text-on-surface-variant font-body-md">Because group projects shouldn't depend on one person.</p>
    </div>
    <form class="space-y-4" action="index.html">
      <div>
        <label class="block text-sm text-on-surface-variant mb-1">Email</label>
        <input type="email" required class="w-full bg-surface-container-high border border-gray-700 rounded-xl px-4 py-3 text-on-surface outline-none" placeholder="student@university.edu">
      </div>
      <div>
        <label class="block text-sm text-on-surface-variant mb-1">Password</label>
        <input type="password" required class="w-full bg-surface-container-high border border-gray-700 rounded-xl px-4 py-3 text-on-surface outline-none" placeholder="••••••••">
      </div>
      <button type="submit" class="w-full bg-primary text-on-primary font-bold py-3.5 rounded-full mt-4">ACTIVATE MISSION CONTROL</button>
    </form>
    <div class="mt-6 text-center">
      <a href="index.html" class="text-primary text-sm hover:underline">Back to Landing</a>
    </div>
  </div>
</body>
</html>
"""

with open('login.html', 'w', encoding='utf-8') as f:
    f.write(login_html)
print('Wrote login.html')
