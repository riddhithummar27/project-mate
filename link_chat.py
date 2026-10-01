import os

file_path = 'squad-chat.html'
if not os.path.exists(file_path): exit()

with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add JS script to handle the channels
script = '''
<script>
  const chatData = {
    general: {
      title: "general",
      desc: "Central hub for project discussions and doubts",
      messages: [
        { initial: "A", name: "Anushka", time: "10:42 AM", text: "Hey team! I have a doubt about the Firebase connection. Does anyone know if we are using Realtime DB or Firestore?", color: "tertiary" },
        { initial: "O", name: "Om", time: "10:45 AM", text: "We are using Firestore for this! Riddhi just pushed the config earlier today.", color: "secondary" },
        { initial: "R", name: "Riddhi", time: "10:48 AM", text: "Yep! Firestore is live. Let me know if you need help with the database queries.", color: "primary", me: true }
      ]
    },
    design_doubts: {
      title: "design-doubts",
      desc: "UI/UX, Figma links, and theme discussions",
      messages: [
        { initial: "R", name: "Riddhi", time: "09:12 AM", text: "I just pushed the new Light Mode toggle! What do you guys think of the surface colors?", color: "primary", me: true },
        { initial: "A", name: "Anushka", time: "09:20 AM", text: "It looks super clean! The glassmorphism effect pops really well on the white background.", color: "tertiary" }
      ]
    },
    backend_bugs: {
      title: "backend-bugs",
      desc: "Server, database, and auth troubleshooting",
      messages: [
        { initial: "H", name: "Harshil", time: "Yesterday", text: "Is anyone else getting a 'Missing Permissions' error on the /users collection?", color: "error" },
        { initial: "O", name: "Om", time: "Yesterday", text: "Ah my bad, I forgot to switch the Firestore rules to Test Mode. Just fixed it!", color: "secondary" },
        { initial: "R", name: "Riddhi", time: "Yesterday", text: "Awesome, the login redirect is working perfectly now.", color: "primary", me: true }
      ]
    },
    presentation: {
      title: "presentation",
      desc: "Final review and slide deck prep",
      messages: [
        { initial: "A", name: "Anushka", time: "11:00 AM", text: "Who is doing the demo for the GitHub Integration feature?", color: "tertiary" },
        { initial: "R", name: "Riddhi", time: "11:05 AM", text: "I can take that! I'll show how the green squares and Activity feed update in real-time.", color: "primary", me: true }
      ]
    }
  };

  const channelBtns = document.querySelectorAll('.channel-btn');
  const chatMessages = document.getElementById('chatMessages');
  const chatHeaderTitle = document.getElementById('chatHeaderTitle');
  const chatHeaderDesc = document.getElementById('chatHeaderDesc');
  const chatInput = document.getElementById('chatInput');

  channelBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      // Update Active State
      channelBtns.forEach(b => {
        b.className = "channel-btn w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all";
      });
      btn.className = "channel-btn w-full text-left px-4 py-2.5 rounded-xl bg-primary/20 text-primary font-bold transition-all";

      // Fetch Data
      const channelId = btn.dataset.channel;
      const data = chatData[channelId];
      
      // Update Header
      chatHeaderTitle.innerHTML = <span class="material-symbols-outlined text-[18px] text-primary">tag</span>;
      chatHeaderDesc.innerText = data.desc;
      chatInput.placeholder = Message #...;

      // Update Messages
      chatMessages.innerHTML = '';
      data.messages.forEach(msg => {
        if(msg.me) {
          chatMessages.innerHTML += 
          <div class="flex gap-4 flex-row-reverse">
            <div class="w-10 h-10 shrink-0 rounded-full bg-primary flex items-center justify-center text-white font-bold user-name-display"></div>
            <div class="flex flex-col items-end">
              <div class="flex items-baseline gap-2 flex-row-reverse">
                <span class="font-bold text-on-surface user-name-display"></span>
                <span class="text-[10px] text-on-surface-variant"></span>
              </div>
              <p class="text-white mt-1 bg-primary px-4 py-2 rounded-2xl rounded-tr-sm inline-block shadow-[0_0_12px_rgba(208,188,255,0.3)]"></p>
            </div>
          </div>;
        } else {
          chatMessages.innerHTML += 
          <div class="flex gap-4">
            <div class="w-10 h-10 shrink-0 rounded-full bg- flex items-center justify-center text-white font-bold"></div>
            <div>
              <div class="flex items-baseline gap-2">
                <span class="font-bold text-on-surface"></span>
                <span class="text-[10px] text-on-surface-variant"></span>
              </div>
              <p class="text-on-surface mt-1 bg-surface-container-high px-4 py-2 rounded-2xl rounded-tl-sm inline-block"></p>
            </div>
          </div>;
        }
      });
    });
  });

  // Handle fake sending message
  const chatForm = document.getElementById('chatForm');
  chatForm.addEventListener('submit', (e) => {
    e.preventDefault();
    if(!chatInput.value.trim()) return;
    
    chatMessages.innerHTML += 
      <div class="flex gap-4 flex-row-reverse animate-pulse">
        <div class="w-10 h-10 shrink-0 rounded-full bg-primary flex items-center justify-center text-white font-bold user-name-display">R</div>
        <div class="flex flex-col items-end">
          <div class="flex items-baseline gap-2 flex-row-reverse">
            <span class="font-bold text-on-surface user-name-display">Riddhi</span>
            <span class="text-[10px] text-on-surface-variant">Just now</span>
          </div>
          <p class="text-white mt-1 bg-primary px-4 py-2 rounded-2xl rounded-tr-sm inline-block shadow-[0_0_12px_rgba(208,188,255,0.3)]"></p>
        </div>
      </div>;
      
    chatInput.value = '';
    chatMessages.scrollTop = chatMessages.scrollHeight;
  });
</script>
'''

# Update the HTML to have the right IDs and classes
content = content.replace('<h2 class="font-bold text-on-surface flex items-center gap-2"><span class="material-symbols-outlined text-[18px] text-primary">tag</span>general</h2>', '<h2 id="chatHeaderTitle" class="font-bold text-on-surface flex items-center gap-2"><span class="material-symbols-outlined text-[18px] text-primary">tag</span>general</h2>')
content = content.replace('<p class="text-xs text-on-surface-variant">Central hub for project discussions and doubts</p>', '<p id="chatHeaderDesc" class="text-xs text-on-surface-variant">Central hub for project discussions and doubts</p>')
content = content.replace('placeholder="Message #general..."', 'id="chatInput" placeholder="Message #general..."')

# Update the sidebar buttons
content = content.replace('<button class="w-full text-left px-4 py-2.5 rounded-xl bg-primary/20 text-primary font-bold transition-all"># general</button>', '<button class="channel-btn w-full text-left px-4 py-2.5 rounded-xl bg-primary/20 text-primary font-bold transition-all" data-channel="general"># general</button>')
content = content.replace('<button class="w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all"># design-doubts</button>', '<button class="channel-btn w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all" data-channel="design_doubts"># design-doubts</button>')
content = content.replace('<button class="w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all"># backend-bugs</button>', '<button class="channel-btn w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all" data-channel="backend_bugs"># backend-bugs</button>')
content = content.replace('<button class="w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all"># presentation</button>', '<button class="channel-btn w-full text-left px-4 py-2.5 rounded-xl text-on-surface hover:bg-surface-container-high transition-all" data-channel="presentation"># presentation</button>')

# Inject Script
if 'id="chatHeaderTitle"' in content and 'const chatData' not in content:
    content = content.replace('</body>', script + '\n</body>')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Linked the 4 channels with demo data!")
