import os
import re

file_path = 'team-orbit.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# We need to replace the entire GitHub Integration Section with an improved one.
# Let's find the start of the GitHub section.
start_str = '<!-- GitHub Integration Section -->'
if start_str in content:
    content_before = content.split(start_str)[0]
    # The end is right before </main>
    # Wait, the script is at the end too. Let's just rewrite from start_str to </main>
    
    new_github_html = '''
<!-- GitHub Integration Section -->
<div class="mt-16 border-t border-white/10 pt-16">
  <div class="flex items-center justify-between mb-8">
    <div>
      <h2 class="font-headline-md text-on-surface font-bold">GitHub Intelligence</h2>
      <p class="text-on-surface-variant mt-1">Real-time code contributions and stats</p>
    </div>
    
    <!-- Member Selector -->
    <div class="flex gap-2 bg-surface-container rounded-full p-1 border border-white/5" id="github-member-selector">
      <button class="px-4 py-2 rounded-full bg-primary text-white font-bold text-sm transition-all flex items-center gap-2" data-member="riddhi" data-url="https://github.com/riddhithummar27">
        Riddhi
        <a href="https://github.com/riddhithummar27" target="_blank" class="w-5 h-5 rounded-full bg-white/20 flex items-center justify-center hover:bg-white/40"><span class="material-symbols-outlined text-[12px]">open_in_new</span></a>
      </button>
      <button class="px-4 py-2 rounded-full text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high font-bold text-sm transition-all flex items-center gap-2" data-member="anushka" data-url="https://github.com/anushka">
        Anushka
        <a href="https://github.com/anushka" target="_blank" class="w-5 h-5 rounded-full bg-white/10 flex items-center justify-center hover:bg-white/30"><span class="material-symbols-outlined text-[12px]">open_in_new</span></a>
      </button>
      <button class="px-4 py-2 rounded-full text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high font-bold text-sm transition-all flex items-center gap-2" data-member="om" data-url="https://github.com/om">
        Om
        <a href="https://github.com/om" target="_blank" class="w-5 h-5 rounded-full bg-white/10 flex items-center justify-center hover:bg-white/30"><span class="material-symbols-outlined text-[12px]">open_in_new</span></a>
      </button>
      <button class="px-4 py-2 rounded-full text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high font-bold text-sm transition-all flex items-center gap-2" data-member="harshil" data-url="https://github.com/harshil">
        Harshil
        <a href="https://github.com/harshil" target="_blank" class="w-5 h-5 rounded-full bg-white/10 flex items-center justify-center hover:bg-white/30"><span class="material-symbols-outlined text-[12px]">open_in_new</span></a>
      </button>
    </div>
  </div>

  <div class="flex flex-col gap-8">
    
    <!-- Top Stats Row -->
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
      <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg">
        <div class="flex items-center gap-3 text-on-surface-variant mb-2">
          <span class="material-symbols-outlined">commit</span>
          <span class="text-sm font-bold uppercase tracking-wider">Commits</span>
        </div>
        <p class="text-4xl font-black text-on-surface" id="github-stat-commits">342</p>
      </div>
      
      <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg">
        <div class="flex items-center gap-3 text-on-surface-variant mb-2">
          <span class="material-symbols-outlined">merge_type</span>
          <span class="text-sm font-bold uppercase tracking-wider">PRs</span>
        </div>
        <p class="text-4xl font-black text-on-surface" id="github-stat-prs">28</p>
      </div>

      <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg">
        <div class="flex items-center gap-3 text-on-surface-variant mb-2">
          <span class="material-symbols-outlined">health_and_safety</span>
          <span class="text-sm font-bold uppercase tracking-wider">Health</span>
        </div>
        <p class="text-4xl font-black text-on-surface" id="github-stat-health">98%</p>
      </div>

      <div class="p-6 rounded-3xl bg-primary/20 border border-primary/50 shadow-lg flex flex-col justify-center items-center text-center">
        <span class="material-symbols-outlined text-4xl text-primary mb-2">code_blocks</span>
        <a href="https://github.com/riddhithummar27/project-mate" target="_blank" id="repo-link" class="text-sm font-bold text-primary hover:underline uppercase tracking-wider">View Project Repo</a>
      </div>
    </div>

    <!-- Main Content: Graph & Timeline side by side -->
    <div class="grid grid-cols-1 lg:grid-cols-[1fr_400px] gap-8">
      
      <!-- Graph -->
      <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg w-full overflow-x-auto">
        <div class="flex justify-between items-center mb-6">
          <h3 class="text-xl font-bold text-on-surface flex items-center gap-2">
            <svg viewBox="0 0 24 24" class="w-6 h-6 fill-current text-on-surface"><path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/></svg>
            Contributions
          </h3>
          <span class="text-sm font-medium text-on-surface-variant" id="github-total-contribs">42 contributions this month</span>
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

      <!-- Timeline -->
      <div class="p-6 rounded-3xl bg-surface-container border border-white/5 shadow-lg h-full max-h-[300px] overflow-y-auto">
        <h3 class="text-lg font-bold text-on-surface mb-6 sticky top-0 bg-surface-container z-20 pb-2 border-b border-white/10">Activity Feed</h3>
        <div class="flex flex-col gap-6 relative before:absolute before:inset-y-0 before:left-[15px] before:w-px before:bg-white/10" id="github-timeline">
          
          <!-- Hardcoded initial data so it's never empty! -->
          <div class="relative flex gap-4">
            <div class="w-8 h-8 shrink-0 rounded-full bg-green-500/20 border border-green-500/50 flex items-center justify-center z-10 text-green-400">
              <span class="material-symbols-outlined text-[16px]">commit</span>
            </div>
            <div>
              <p class="text-sm text-on-surface"><span class="font-bold text-primary">Riddhi</span> pushed to <span class="font-mono bg-white/5 px-1 rounded text-xs">master</span></p>
              <p class="text-xs text-on-surface-variant mt-1">"fix: restore 3D team radar and integrate GitHub UI"</p>
              <p class="text-[10px] text-on-surface-variant opacity-50 mt-1">2 mins ago</p>
            </div>
          </div>
          
          <div class="relative flex gap-4">
            <div class="w-8 h-8 shrink-0 rounded-full bg-tertiary/20 border border-tertiary/50 flex items-center justify-center z-10 text-tertiary">
              <span class="material-symbols-outlined text-[16px]">merge_type</span>
            </div>
            <div>
              <p class="text-sm text-on-surface"><span class="font-bold text-primary">Riddhi</span> opened Pull Request <span class="font-mono text-tertiary">#45</span></p>
              <p class="text-xs text-on-surface-variant mt-1">"feat: GitHub UI Switcher"</p>
              <p class="text-[10px] text-on-surface-variant opacity-50 mt-1">1 hour ago</p>
            </div>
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
    for week in range(40):
        weeks_html += '<div class="flex flex-col gap-1">'
        for day in range(7):
            intensity = random.choice(['bg-surface-container-highest', 'bg-surface-container-highest', 'bg-surface-container-highest', 'bg-green-900', 'bg-green-700', 'bg-green-500', 'bg-green-400'])
            weeks_html += f'<div class="w-3 h-3 rounded-sm {intensity} hover:scale-125 hover:border hover:border-white transition-all cursor-pointer"></div>'
        weeks_html += '</div>'

    new_github_html = new_github_html.replace('<!-- Python will dynamically generate this below -->', weeks_html)

    script_logic = '''
<script>
  const memberData = {
    riddhi: {
      contribs: "42 contributions this month",
      commits: "342",
      prs: "28",
      health: "98%",
      events: [
        { type: 'commit', color: 'green', text: '<span class="font-bold text-primary">Riddhi</span> pushed to <span class="font-mono bg-white/5 px-1 rounded text-xs">master</span>', sub: '"fix: restore 3D team radar and integrate GitHub UI"', time: '2 mins ago' },
        { type: 'merge_type', color: 'tertiary', text: '<span class="font-bold text-primary">Riddhi</span> opened Pull Request <span class="font-mono text-tertiary">#45</span>', sub: '"feat: GitHub UI Switcher"', time: '1 hour ago' }
      ]
    },
    anushka: {
      contribs: "15 contributions this month",
      commits: "128",
      prs: "12",
      health: "92%",
      events: [
        { type: 'commit', color: 'green', text: '<span class="font-bold text-primary">Anushka</span> pushed to <span class="font-mono bg-white/5 px-1 rounded text-xs">frontend-fixes</span>', sub: '"style: update navbar padding"', time: 'Yesterday' }
      ]
    },
    om: {
      contribs: "84 contributions this month",
      commits: "512",
      prs: "40",
      health: "99%",
      events: [
        { type: 'comment', color: 'blue', text: '<span class="font-bold text-primary">Om</span> reviewed Pull Request <span class="font-mono text-tertiary">#45</span>', sub: '"Looks amazing! Approved."', time: '15 mins ago' },
        { type: 'commit', color: 'green', text: '<span class="font-bold text-primary">Om</span> pushed to <span class="font-mono bg-white/5 px-1 rounded text-xs">backend-auth</span>', sub: '"feat: Firebase Auth secure redirect logic"', time: '3 hours ago' }
      ]
    },
    harshil: {
      contribs: "5 contributions this month",
      commits: "45",
      prs: "5",
      health: "100%",
      events: [
        { type: 'cloud', color: 'purple', text: '<span class="font-bold text-primary">Harshil</span> deployed to <span class="font-mono bg-white/5 px-1 rounded text-xs">production</span>', sub: 'Deployment successful in 45s', time: '2 days ago' }
      ]
    }
  };

  const selectorBtns = document.querySelectorAll('#github-member-selector button');
  const repoLink = document.getElementById('repo-link');

  selectorBtns.forEach(btn => {
    // When the button itself is clicked, swap data
    btn.addEventListener('click', (e) => {
      // Don't trigger if they clicked the a tag inside
      if(e.target.closest('a')) return;

      // Update Active State (keep the anchor tags visible)
      selectorBtns.forEach(b => {
        b.className = "px-4 py-2 rounded-full text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high font-bold text-sm transition-all flex items-center gap-2";
        b.querySelector('a').className = "w-5 h-5 rounded-full bg-white/10 flex items-center justify-center hover:bg-white/30";
      });
      btn.className = "px-4 py-2 rounded-full bg-primary text-white font-bold text-sm transition-all flex items-center gap-2";
      btn.querySelector('a').className = "w-5 h-5 rounded-full bg-white/20 flex items-center justify-center hover:bg-white/40";

      // Fetch Data
      const data = memberData[btn.dataset.member];
      
      // Update DOM
      document.getElementById('github-total-contribs').innerText = data.contribs;
      document.getElementById('github-stat-commits').innerText = data.commits;
      document.getElementById('github-stat-prs').innerText = data.prs;
      document.getElementById('github-stat-health').innerText = data.health;

      // Update Timeline
      const timeline = document.getElementById('github-timeline');
      timeline.innerHTML = '';
      data.events.forEach(ev => {
        timeline.innerHTML += 
          <div class="relative flex gap-4">
            <div class="w-8 h-8 shrink-0 rounded-full bg--500/20 border border--500/50 flex items-center justify-center z-10 text--400">
              <span class="material-symbols-outlined text-[16px]"></span>
            </div>
            <div>
              <p class="text-sm text-on-surface"></p>
              <p class="text-xs text-on-surface-variant mt-1"></p>
              <p class="text-[10px] text-on-surface-variant opacity-50 mt-1"></p>
            </div>
          </div>
        ;
      });

      // Update the repo link URL to point to their profile
      repoLink.href = btn.dataset.url;
      repoLink.innerText = "View " + btn.dataset.member.charAt(0).toUpperCase() + btn.dataset.member.slice(1) + "'s GitHub";

      // Randomize graph for effect
      const squares = document.querySelectorAll('#github-grid > div > div');
      const classes = ['bg-surface-container-highest', 'bg-surface-container-highest', 'bg-green-900', 'bg-green-700', 'bg-green-500', 'bg-green-400'];
      squares.forEach(sq => {
        sq.className = w-3 h-3 rounded-sm hover:scale-125 hover:border hover:border-white transition-all cursor-pointer ;
      });
    });
  });
</script>
</main>
'''

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content_before + new_github_html + script_logic)

print("Revamped Team Orbit GitHub layout!")
