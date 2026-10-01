import re

file_path = 'overview.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

target = '<button type="submit" class="w-full mt-4 bg-primary'

mentor_html = '''
        <!-- Mentor Section -->
        <div>
          <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Mentor Name & GitHub ID</label>
          <div class="flex gap-2">
            <input type="text" id="mentorNameInput" placeholder="Mentor Name (e.g. Dr. Smith)" class="w-1/2 bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
            <input type="text" id="mentorIdInput" placeholder="GitHub ID" class="w-1/2 bg-surface-container-highest border border-white/10 rounded-xl px-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
            <button type="button" id="addMentorBtn" class="px-6 py-3 rounded-xl bg-secondary text-white font-bold transition-transform hover:scale-105 flex items-center gap-2">
              <span class="material-symbols-outlined text-[20px]">school</span> Add
            </button>
          </div>
          <div id="mentorsList" class="flex flex-wrap gap-2 mt-3 empty:hidden"></div>
        </div>
'''

if target in content and 'id="mentorsList"' not in content:
    content = content.replace(target, mentor_html + '\n        ' + target)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Injected Mentor HTML successfully before submit button!")
else:
    print("Could not find the target to inject Mentor HTML! Or it already exists.")

