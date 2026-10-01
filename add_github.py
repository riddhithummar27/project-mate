import os

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Let's add a "Live GitHub Commits" section. 
# We'll put it in the grid column, below "Today's Focus"
target_html = '<!-- END FOCUS LIST -->'

github_html = '''
        <!-- LIVE GITHUB COMMITS -->
        <div class="mt-8">
            <div class="flex items-center justify-between mb-space-md">
                <div class="flex items-center gap-2">
                    <span class="material-symbols-outlined text-primary text-[24px]">terminal</span>
                    <h2 class="font-headline-md text-headline-md text-on-surface uppercase tracking-tight">Live Commits</h2>
                </div>
                <div class="flex items-center gap-2">
                    <span class="w-2 h-2 rounded-full bg-green-500 animate-pulse"></span>
                    <span class="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Syncing Repo</span>
                </div>
            </div>
            
            <div id="githubCommitsContainer" class="flex flex-col gap-3">
                <div class="flex items-center justify-center p-6 bg-surface-container/30 border border-white/5 rounded-2xl">
                    <span class="material-symbols-outlined animate-spin text-primary opacity-50">sync</span>
                </div>
            </div>
        </div>
'''

if target_html in content:
    content = content.replace(target_html, target_html + '\n' + github_html)
else:
    # Let's find "Launch Sequence" and put it before it
    launch_target = '<h2 class="font-headline-md text-headline-md text-on-surface uppercase tracking-tight">Launch Sequence</h2>'
    if launch_target in content:
        content = content.replace(launch_target, github_html + '\n' + launch_target)


# Now add the script to fetch the commits
github_script = '''
<script>
document.addEventListener('DOMContentLoaded', async () => {
    const container = document.getElementById('githubCommitsContainer');
    if(!container) return;
    
    try {
        const response = await fetch('https://api.github.com/repos/riddhithummar27/project-mate/commits?per_page=3');
        if(!response.ok) throw new Error("GitHub API rate limit or error");
        
        const commits = await response.json();
        
        container.innerHTML = '';
        
        commits.forEach(commitObj => {
            const msg = commitObj.commit.message.split('\\n')[0];
            const author = commitObj.commit.author.name;
            const date = new Date(commitObj.commit.author.date).toLocaleDateString(undefined, { month: 'short', day: 'numeric', hour: '2-digit', minute:'2-digit' });
            const url = commitObj.html_url;
            const sha = commitObj.sha.substring(0, 7);
            
            container.innerHTML += 
                <a href="" target="_blank" class="tactile-btn flex flex-col gap-2 p-4 bg-surface-container/40 border border-white/10 rounded-2xl hover:bg-surface-container-high transition-colors cursor-pointer group">
                    <div class="flex items-center justify-between">
                        <span class="font-label-md text-primary bg-primary/10 px-2 py-0.5 rounded text-xs uppercase tracking-wider font-mono"></span>
                        <span class="font-label-sm text-on-surface-variant opacity-70"></span>
                    </div>
                    <p class="font-headline-sm text-sm font-bold text-on-surface group-hover:text-primary transition-colors"></p>
                    <div class="flex items-center gap-2 mt-1">
                        <span class="material-symbols-outlined text-[14px] text-on-surface-variant">person</span>
                        <span class="font-label-sm text-on-surface-variant"></span>
                    </div>
                </a>
            ;
        });
        
    } catch (err) {
        console.error(err);
        container.innerHTML = <div class="p-4 bg-error-container/20 border border-error/50 rounded-2xl text-error text-sm font-bold flex items-center gap-2"><span class="material-symbols-outlined">warning</span> Failed to load live commits. Check API limits.</div>;
    }
});
</script>
'''

content = content.replace('</body>', github_script + '\n</body>')

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Added GitHub API integration to command-hub.html!")
