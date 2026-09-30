import os

modal_html = """
<!-- Task Details Modal -->
<div id="taskModal" class="fixed inset-0 z-[100] hidden items-center justify-center pointer-events-none">
  <!-- Backdrop -->
  <div id="taskModalBackdrop" class="absolute inset-0 bg-black/60 backdrop-blur-md opacity-0 transition-opacity duration-300 pointer-events-auto"></div>
  
  <!-- Modal Content -->
  <div id="taskModalContent" class="relative bg-surface-container-high/90 backdrop-blur-2xl border border-white/10 p-space-lg rounded-3xl shadow-2xl max-w-lg w-full mx-4 transform scale-95 opacity-0 transition-all duration-300 pointer-events-auto flex flex-col gap-space-md">
    <div class="flex items-start justify-between">
      <div>
        <span id="modalCategory" class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Category</span>
        <h3 id="modalTitle" class="font-headline-md text-headline-md text-on-surface mt-1 font-bold">Task Title</h3>
      </div>
      <button id="closeModalBtn" class="w-8 h-8 rounded-full bg-surface-container-highest flex items-center justify-center text-on-surface hover:text-primary transition-colors border border-white/10 hover:border-primary/40 cursor-pointer"><span class="material-symbols-outlined text-[18px]">close</span></button>
    </div>
    
    <div class="flex items-center gap-2">
      <span id="modalStatus" class="px-3 py-1 rounded-full bg-secondary-container text-on-secondary-container font-label-sm text-[12px] font-semibold shadow-sm">Status</span>
      <span id="modalTime" class="text-outline font-label-sm text-[12px]">Est. Time</span>
    </div>
    
    <div class="bg-surface-container/50 border border-white/5 rounded-2xl p-space-md mt-2">
      <h4 class="font-label-sm text-label-sm text-outline uppercase tracking-wider mb-2">Description</h4>
      <p id="modalDesc" class="font-body-md text-body-md text-on-surface-variant">Description goes here...</p>
    </div>
    
    <div class="flex items-center justify-end gap-space-sm mt-4">
      <button class="px-6 py-2.5 rounded-full bg-primary/10 text-primary font-label-md hover:bg-primary/20 transition-colors border border-primary/20">Assign to me</button>
      <button class="px-6 py-2.5 rounded-full bg-primary text-on-primary font-label-md shadow-[0_4px_12px_rgba(208,188,255,0.25)] hover:shadow-[0_6px_16px_rgba(208,188,255,0.4)] transition-all">Start Task</button>
    </div>
  </div>
</div>
"""

js_code = """
<script>
document.addEventListener('DOMContentLoaded', () => {
    // Modal Logic
    const modal = document.getElementById('taskModal');
    const backdrop = document.getElementById('taskModalBackdrop');
    const content = document.getElementById('taskModalContent');
    const closeBtn = document.getElementById('closeModalBtn');

    if (modal && backdrop && content && closeBtn) {
        const openModal = (title, category, status, time, desc) => {
            document.getElementById('modalTitle').textContent = title;
            document.getElementById('modalCategory').textContent = category;
            document.getElementById('modalStatus').textContent = status;
            document.getElementById('modalTime').textContent = time;
            document.getElementById('modalDesc').textContent = desc;
            
            modal.classList.remove('hidden');
            modal.classList.add('flex');
            
            setTimeout(() => {
                backdrop.classList.remove('opacity-0');
                content.classList.remove('opacity-0', 'scale-95');
            }, 10);
        };

        const closeModal = () => {
            backdrop.classList.add('opacity-0');
            content.classList.add('opacity-0', 'scale-95');
            setTimeout(() => {
                modal.classList.add('hidden');
                modal.classList.remove('flex');
            }, 300);
        };

        closeBtn.addEventListener('click', closeModal);
        backdrop.addEventListener('click', closeModal);

        document.querySelectorAll('.tilt-card').forEach(card => {
            card.addEventListener('click', () => {
                const title = card.querySelector('h4')?.textContent || 'Task Details';
                const catEl = card.querySelector('span.text-outline');
                const category = catEl ? catEl.textContent : 'Task';
                const statusEl = card.querySelector('span.bg-secondary-container, span.bg-primary-container, span.bg-tertiary-container, span.bg-surface-container-highest');
                const status = statusEl ? statusEl.textContent : 'Pending';
                const desc = card.querySelector('p')?.textContent || 'No description provided.';
                const timeEl = card.querySelector('.mt-space-md > span:last-child');
                const time = timeEl ? timeEl.textContent : '';

                openModal(title, category, status, time, desc);
            });
        });
    }
});
</script>
"""

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Only inject if not already there
if "id=\"taskModal\"" not in html:
    html = html + "\\n" + modal_html + "\\n" + js_code
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Injected modal into index.html")
else:
    print("Modal already exists in index.html")
