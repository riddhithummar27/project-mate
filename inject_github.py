import os
import re

file_path = 'team-orbit.html'
if not os.path.exists(file_path): exit()

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Extract everything before <main
head_and_header = content.split('<main')[0]

# Extract everything after </main>
tail = '</main>' + content.split('</main>')[-1]

new_main = '''<main class="w-full pt-28 pb-32 bg-surface min-h-screen">
  <div class="max-w-[1400px] mx-auto px-4 lg:px-8 grid grid-cols-1 lg:grid-cols-[300px_1fr] gap-8">
    
    <!-- Left Sidebar: Team Roster -->
    <div class="flex flex-col gap-4">
      <h2 class="font-headline-sm text-on-surface font-bold mb-2">Squad Orbit</h2>
      
      <button class="flex items-center gap-4 p-4 rounded-2xl bg-primary/10 border border-primary/50 text-left transition-all hover:bg-primary/20">
        <div class="w-12 h-12 rounded-full bg-primary flex items-center justify-center text-on-primary font-bold text-lg">R</div>
        <div>
          <h3 class="font-bold text-on-surface">Riddhi S.</h3>
          <p class="text-xs text-primary font-medium">Design Lead</p>
        </div>
      </button>

      <button class="flex items-center gap-4 p-4 rounded-2xl bg-surface-container border border-white/5 text-left transition-all hover:bg-surface-container-high opacity-70">
        <div class="w-12 h-12 rounded-full bg-tertiary flex items-center justify-center text-white font-bold text-lg">A</div>
        <div>
          <h3 class="font-bold text-on-surface">Anushka</h3>
          <p class="text-xs text-on-surface-variant font-medium">Frontend Eng</p>
        </div>
      </button>

      <button class="flex items-center gap-4 p-4 rounded-2xl bg-surface-container border border-white/5 text-left transition-all hover:bg-surface-container-high opacity-70">
        <div class="w-12 h-12 rounded-full bg-secondary flex items-center justify-center text-white font-bold text-lg">O</div>
        <div>
          <h3 class="font-bold text-on-surface">Om</h3>
          <p class="text-xs text-on-surface-variant font-medium">Backend Eng</p>
        </div>
      </button>

      <button class="flex items-center gap-4 p-4 rounded-2xl bg-surface-container border border-white/5 text-left transition-all hover:bg-surface-container-high opacity-70">
        <div class="w-12 h-12 rounded-full bg-error flex items-center justify-center text-white font-bold text-lg">H</div>
        <div>
          <h3 class="font-bold text-on-surface">Harshil</h3>
          <p class="text-xs text-on-surface-variant font-medium">DevOps</p>
        </div>
      </button>
      
      <div class="mt-4 p-4 rounded-2xl border border-dashed border-white/20 flex flex-col items-center justify-center text-center opacity-60">
        <span class="material-symbols-outlined text-3xl mb-2">group_add</span>
        <p class="text-sm font-medium">Invite Member</p>
      </div>
    </div>

    <!-- Right Side: GitHub Intelligence -->
    <div class="flex flex-col gap-6">
      
      <!-- Top Stats -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg">
          <div class="flex items-center gap-3 text-on-surface-variant mb-2">
            <span class="material-symbols-outlined">commit</span>
            <span class="text-sm font-bold uppercase tracking-wider">Total Commits</span>
          </div>
          <p class="text-4xl font-black text-on-surface">342</p>
          <p class="text-xs text-primary mt-2">+12 this week</p>
        </div>
        
        <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg">
          <div class="flex items-center gap-3 text-on-surface-variant mb-2">
            <span class="material-symbols-outlined">merge_type</span>
            <span class="text-sm font-bold uppercase tracking-wider">Pull Requests</span>
          </div>
          <p class="text-4xl font-black text-on-surface">28</p>
          <p class="text-xs text-tertiary mt-2">4 awaiting review</p>
        </div>
        
        <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg">
          <div class="flex items-center gap-3 text-on-surface-variant mb-2">
            <span class="material-symbols-outlined">health_and_safety</span>
            <span class="text-sm font-bold uppercase tracking-wider">Code Health</span>
          </div>
          <p class="text-4xl font-black text-on-surface">98%</p>
          <p class="text-xs text-green-400 mt-2">Passing all checks</p>
        </div>
      </div>

      <!-- GitHub Contribution Graph -->
      <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg w-full overflow-x-auto">
        <div class="flex justify-between items-center mb-6">
          <h3 class="text-xl font-bold text-on-surface flex items-center gap-2">
            <svg viewBox="0 0 24 24" class="w-6 h-6 fill-current text-on-surface"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
            GitHub Intelligence
          </h3>
          <span class="text-sm font-medium text-on-surface-variant">42 contributions in the last month</span>
        </div>
        
        <div class="flex gap-1 overflow-x-auto pb-2" id="github-grid">
          <!-- Python will dynamically generate this below -->
        </div>
        
        <div class="flex justify-end items-center gap-2 mt-4 text-xs text-on-surface-variant">
          <span>Less</span>
          <div class="w-3 h-3 rounded-sm bg-surface-container-highest"></div>
          <div class="w-3 h-3 rounded-sm bg-green-900"></div>
          <div class="w-3 h-3 rounded-sm bg-green-700"></div>
          <div class="w-3 h-3 rounded-sm bg-green-500"></div>
          <div class="w-3 h-3 rounded-sm bg-green-400"></div>
          <span>More</span>
        </div>
      </div>

      <!-- Recent Activity -->
      <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg">
        <h3 class="text-xl font-bold text-on-surface mb-6">Recent Activity Timeline</h3>
        
        <div class="flex flex-col gap-6 relative before:absolute before:inset-y-0 before:left-[15px] before:w-px before:bg-white/10">
          
          <div class="relative flex gap-4">
            <div class="w-8 h-8 shrink-0 rounded-full bg-green-500/20 border border-green-500/50 flex items-center justify-center z-10 text-green-400">
              <span class="material-symbols-outlined text-[16px]">commit</span>
            </div>
            <div>
              <p class="text-sm text-on-surface"><span class="font-bold text-primary">Riddhi</span> pushed to <span class="font-mono bg-white/5 px-1 rounded text-xs">master</span></p>
              <p class="text-xs text-on-surface-variant mt-1">"fix(auth): redirect infinite loop and update Google btn"</p>
              <p class="text-[10px] text-on-surface-variant opacity-50 mt-1">12 mins ago</p>
            </div>
          </div>

          <div class="relative flex gap-4">
            <div class="w-8 h-8 shrink-0 rounded-full bg-tertiary/20 border border-tertiary/50 flex items-center justify-center z-10 text-tertiary">
              <span class="material-symbols-outlined text-[16px]">merge_type</span>
            </div>
            <div>
              <p class="text-sm text-on-surface"><span class="font-bold text-primary">Riddhi</span> opened Pull Request <span class="font-mono text-tertiary">#42</span></p>
              <p class="text-xs text-on-surface-variant mt-1">"feat: Add Start Project Modal and Firestore hooks"</p>
              <p class="text-[10px] text-on-surface-variant opacity-50 mt-1">2 hours ago</p>
            </div>
          </div>

          <div class="relative flex gap-4">
            <div class="w-8 h-8 shrink-0 rounded-full bg-blue-500/20 border border-blue-500/50 flex items-center justify-center z-10 text-blue-400">
              <span class="material-symbols-outlined text-[16px]">comment</span>
            </div>
            <div>
              <p class="text-sm text-on-surface"><span class="font-bold text-primary">Om</span> reviewed Pull Request <span class="font-mono text-tertiary">#41</span></p>
              <p class="text-xs text-on-surface-variant mt-1">"Looks good, but check the theme variables in CSS."</p>
              <p class="text-[10px] text-on-surface-variant opacity-50 mt-1">Yesterday</p>
            </div>
          </div>

        </div>
      </div>
      
    </div>
  </div>
'''

# Generate GitHub grid squares in Python and inject
import random
weeks_html = ""
for week in range(25):
    weeks_html += '<div class="flex flex-col gap-1">'
    for day in range(7):
        intensity = random.choice(['bg-surface-container-highest', 'bg-surface-container-highest', 'bg-surface-container-highest', 'bg-green-900', 'bg-green-700', 'bg-green-500', 'bg-green-400'])
        weeks_html += f'<div class="w-3 h-3 rounded-sm {intensity} hover:scale-125 hover:border hover:border-white transition-all cursor-pointer" title="Contributions on this day"></div>'
    weeks_html += '</div>'

new_main = new_main.replace('<!-- Python will dynamically generate this below -->', weeks_html)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(head_and_header + new_main + tail)
print("Injected GitHub integration UI into team-orbit.html")
