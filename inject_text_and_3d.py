import os
import re

html_files = ['overview.html', 'index.html']

node1_text = '''<span class="font-label-xs font-label-sm text-label-sm text-on-surface font-semibold">Team Velocity</span>
  <span class="font-label-sm text-[11px] text-tertiary font-bold">+28% vs. sprint mean</span>'''

node2_text = '''<span class="font-label-sm text-label-sm text-on-surface font-medium tracking-wide">AI Attendance System v2.4</span>'''

node3_text = '''<span class="font-label-sm text-[10px] text-outline uppercase tracking-wider">Final Submission</span>
  <span class="font-label-md text-label-md text-secondary font-bold">Deadline in 4d 12h</span>'''

node4_text = '''<span class="font-label-sm text-label-sm text-on-surface-variant font-medium">Next Milestone: Testing</span>'''

# We also inject the 3D element in place of the view_in_ar span.
# We'll use a Three.js 3D node network or a cool CSS 3D object.
# Let's use a pure CSS 3D rotating isometric cube that fits the "Node" theme perfectly.

css_3d_cube = '''
<div class="group relative w-32 h-32 flex items-center justify-center perspective-[800px]">
  <div class="w-full h-full absolute animate-[spin_10s_linear_infinite] [transform-style:preserve-3d]">
    <!-- Core glowing center -->
    <div class="absolute inset-0 m-auto w-8 h-8 bg-primary rounded-full blur-xl opacity-70"></div>
    
    <!-- Outer ring 1 -->
    <div class="absolute inset-0 border-2 border-primary/30 rounded-full [transform:rotateX(60deg)_rotateY(0deg)] group-hover:border-primary/60 transition-colors duration-500"></div>
    <!-- Outer ring 2 -->
    <div class="absolute inset-0 border-2 border-secondary/30 rounded-full [transform:rotateX(60deg)_rotateY(60deg)] group-hover:border-secondary/60 transition-colors duration-500"></div>
    <!-- Outer ring 3 -->
    <div class="absolute inset-0 border-2 border-tertiary/30 rounded-full [transform:rotateX(60deg)_rotateY(120deg)] group-hover:border-tertiary/60 transition-colors duration-500"></div>
    
    <!-- Floating Node Cube -->
    <div class="absolute inset-0 m-auto w-12 h-12 [transform-style:preserve-3d] animate-[bounce_3s_ease-in-out_infinite]">
      <div class="absolute inset-0 border border-primary/50 bg-primary/10 [transform:translateZ(24px)] backdrop-blur-sm"></div>
      <div class="absolute inset-0 border border-primary/50 bg-primary/10 [transform:translateZ(-24px)_rotateY(180deg)] backdrop-blur-sm"></div>
      <div class="absolute inset-0 border border-primary/50 bg-primary/10 [transform:translateX(24px)_rotateY(90deg)] backdrop-blur-sm"></div>
      <div class="absolute inset-0 border border-primary/50 bg-primary/10 [transform:translateX(-24px)_rotateY(-90deg)] backdrop-blur-sm"></div>
      <div class="absolute inset-0 border border-primary/50 bg-primary/10 [transform:translateY(24px)_rotateX(90deg)] backdrop-blur-sm"></div>
      <div class="absolute inset-0 border border-primary/50 bg-primary/10 [transform:translateY(-24px)_rotateX(-90deg)] backdrop-blur-sm"></div>
    </div>
  </div>
</div>
'''

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace node 1
    content = re.sub(r'<span class="font-label-sm text-label-sm text-on-surface font-semibold"></span>\s*<span class="font-label-sm text-\[11px\] text-tertiary font-bold"></span>', node1_text, content)
    # Replace node 2
    content = re.sub(r'<span class="font-label-sm text-label-sm text-on-surface font-medium tracking-wide"></span>', node2_text, content)
    # Replace node 3
    content = re.sub(r'<span class="font-label-sm text-\[10px\] text-outline uppercase tracking-wider"></span>\s*<span class="font-label-md text-label-md text-secondary font-bold"></span>', node3_text, content)
    # Replace node 4
    content = re.sub(r'<span class="font-label-sm text-label-sm text-on-surface-variant font-medium"></span>', node4_text, content)

    # Replace view_in_ar with 3D css
    old_center = r'<div class="w-28 h-28 rounded-full border-2 border-primary/40 flex items-center justify-center relative shadow-\[0_0_32px_rgba\(208,188,255,0\.3\)\] bg-surface/50 backdrop-blur-md">\s*<span class="material-symbols-outlined text-\[48px\] text-primary">view_in_ar</span>\s*</div>'
    content = re.sub(old_center, css_3d_cube, content)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Injected text and 3D CSS into overview and index")
