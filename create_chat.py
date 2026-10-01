import os
import re
import shutil

# Files to update nav in
html_files = ['overview.html', 'command-hub.html', 'task-constellation.html', 'team-orbit.html', 'journey.html', 'emergency-sos.html', 'index.html', 'login.html', 'signup.html']

# 1. Create squad-chat.html by copying overview.html to retain exact header/theme
if os.path.exists('overview.html'):
    shutil.copy('overview.html', 'squad-chat.html')
    html_files.append('squad-chat.html')

    with open('squad-chat.html', 'r', encoding='utf-8') as f:
        chat_content = f.read()
    
    # Strip out the main content
    head_and_header = chat_content.split('<main')[0]
    tail = '</main>' + chat_content.split('</main>')[-1]

    # Create the chat UI
    new_main = '''<main class="w-full pt-28 pb-0 bg-surface h-screen overflow-hidden">
  <div class="max-w-[1600px] mx-auto px-4 lg:px-8 h-full pb-8">
    <div class="grid grid-cols-1 lg:grid-cols-[280px_1fr] gap-6 h-full">
      
      <!-- Left Sidebar: Channels -->
      <div class="flex flex-col gap-6 h-full bg-surface-container/50 border border-white/5 rounded-3xl p-4 overflow-y-auto">
        <div>
          <h3 class="text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-3 px-2">Project Channels</h3>
          <div class="flex flex-col gap-1">
            <button class="w-full text-left px-4 py-2.5 rounded-xl bg-primary/20 text-primary font-bold transition-all"># general</button>
            <button class="w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all"># design-doubts</button>
            <button class="w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all"># backend-bugs</button>
            <button class="w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all"># presentation</button>
          </div>
        </div>

        <div>
          <h3 class="text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-3 px-2">Direct Messages</h3>
          <div class="flex flex-col gap-1">
            <button class="w-full flex items-center gap-3 px-4 py-2 rounded-xl text-on-surface hover:bg-surface-container-high transition-all">
              <div class="relative">
                <div class="w-8 h-8 rounded-full bg-tertiary flex items-center justify-center text-white font-bold text-sm">A</div>
                <div class="absolute bottom-0 right-0 w-2.5 h-2.5 bg-green-500 rounded-full border-2 border-[#141218]"></div>
              </div>
              <span>Anushka</span>
            </button>
            <button class="w-full flex items-center gap-3 px-4 py-2 rounded-xl text-on-surface hover:bg-surface-container-high transition-all">
              <div class="relative">
                <div class="w-8 h-8 rounded-full bg-secondary flex items-center justify-center text-white font-bold text-sm">O</div>
                <div class="absolute bottom-0 right-0 w-2.5 h-2.5 bg-yellow-500 rounded-full border-2 border-[#141218]"></div>
              </div>
              <span>Om</span>
            </button>
          </div>
        </div>
      </div>

      <!-- Right Side: Chat Interface -->
      <div class="flex flex-col h-full bg-surface-container/50 border border-white/5 rounded-3xl relative overflow-hidden">
        
        <!-- Chat Header -->
        <div class="h-16 border-b border-white/10 flex items-center px-6 shrink-0 bg-surface-container">
          <div class="flex flex-col">
            <h2 class="font-bold text-on-surface flex items-center gap-2"><span class="material-symbols-outlined text-[18px] text-primary">tag</span>general</h2>
            <p class="text-xs text-on-surface-variant">Central hub for project discussions and doubts</p>
          </div>
        </div>

        <!-- Messages Area -->
        <div class="flex-1 overflow-y-auto p-6 flex flex-col gap-6" id="chatMessages">
          
          <div class="flex gap-4">
            <div class="w-10 h-10 shrink-0 rounded-full bg-tertiary flex items-center justify-center text-white font-bold">A</div>
            <div>
              <div class="flex items-baseline gap-2">
                <span class="font-bold text-on-surface">Anushka</span>
                <span class="text-[10px] text-on-surface-variant">10:42 AM</span>
              </div>
              <p class="text-on-surface mt-1 bg-surface-container-high px-4 py-2 rounded-2xl rounded-tl-sm inline-block">Hey team! I have a doubt about the Firebase connection. Does anyone know if we are using Realtime DB or Firestore?</p>
            </div>
          </div>

          <div class="flex gap-4">
            <div class="w-10 h-10 shrink-0 rounded-full bg-secondary flex items-center justify-center text-white font-bold">O</div>
            <div>
              <div class="flex items-baseline gap-2">
                <span class="font-bold text-on-surface">Om</span>
                <span class="text-[10px] text-on-surface-variant">10:45 AM</span>
              </div>
              <p class="text-on-surface mt-1 bg-surface-container-high px-4 py-2 rounded-2xl rounded-tl-sm inline-block">We are using Firestore for this! Riddhi just pushed the config earlier today.</p>
            </div>
          </div>

          <!-- Current User Message (Riddhi) -->
          <div class="flex gap-4 flex-row-reverse">
            <div class="w-10 h-10 shrink-0 rounded-full bg-primary flex items-center justify-center text-white font-bold user-name-display">R</div>
            <div class="flex flex-col items-end">
              <div class="flex items-baseline gap-2 flex-row-reverse">
                <span class="font-bold text-on-surface user-name-display">Riddhi</span>
                <span class="text-[10px] text-on-surface-variant">10:48 AM</span>
              </div>
              <p class="text-white mt-1 bg-primary px-4 py-2 rounded-2xl rounded-tr-sm inline-block shadow-[0_0_12px_rgba(208,188,255,0.3)]">Yep! Firestore is live. Let me know if you need help with the database queries.</p>
            </div>
          </div>

        </div>

        <!-- Input Area -->
        <div class="p-4 shrink-0 bg-surface-container">
          <form id="chatForm" class="relative flex items-center">
            <button type="button" class="absolute left-3 w-8 h-8 flex items-center justify-center text-on-surface-variant hover:text-primary transition-colors">
              <span class="material-symbols-outlined">add_circle</span>
            </button>
            <input type="text" placeholder="Message #general..." class="w-full h-12 bg-surface-container-highest border border-white/10 rounded-full pl-14 pr-16 text-on-surface focus:outline-none focus:border-primary transition-all">
            <button type="submit" class="absolute right-2 w-10 h-10 flex items-center justify-center bg-primary text-on-primary rounded-full hover:scale-105 transition-transform shadow-[0_0_8px_rgba(208,188,255,0.4)]">
              <span class="material-symbols-outlined text-[20px]">send</span>
            </button>
          </form>
        </div>

      </div>
    </div>
  </div>
'''
    with open('squad-chat.html', 'w', encoding='utf-8') as f:
        f.write(head_and_header + new_main + tail)

# 2. Update navigation in all files to include Squad Chat
nav_link = '<a class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full" data-path="squad-chat" href="squad-chat.html">Squad Chat</a>'

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the nav block and insert it before Emergency SOS if it isn't there
    if 'data-path="squad-chat"' not in content:
        content = content.replace('<a class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full" data-path="emergency-sos"', nav_link + '<a class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full" data-path="emergency-sos"')
        
    # If the file is squad-chat.html, we need to set its nav link to active
    if file == 'squad-chat.html':
        content = re.sub(r'data-path="squad-chat"[^>]*>', r'data-path="squad-chat" href="squad-chat.html" class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md transition-all bg-primary-container text-white rounded-full shadow-[0_0_16px_rgba(139,92,246,0.6)]">', content)
        # remove active state from overview
        content = re.sub(r'data-path="overview"\s*href="overview.html"\s*class="[^"]+"', r'data-path="overview" href="overview.html" class="px-3 2xl:px-4 py-1.5 font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full"', content)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Created squad-chat.html and linked it in nav")
