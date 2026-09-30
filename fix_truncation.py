import os

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

# Let's remove the modal we just injected because it's in the middle of a broken tag
start_modal = html.find('<!-- Task Details Modal -->')
if start_modal != -1:
    html = html[:start_modal]

# The HTML currently ends somewhere near placeholder="Smart Assign command (/task @lead)\n
# Let's cleanly replace that broken end with the full proper end.
broken_end = 'placeholder="Smart Assign command (/task @lead)'
if broken_end in html:
    html = html[:html.rfind(broken_end)] + broken_end + '..." type="text"/><button class="absolute right-1.5 top-1/2 -translate-y-1/2 text-on-surface-variant hover:text-primary transition-colors btn-3d" type="button"><span class="material-symbols-outlined text-[18px]">arrow_forward</span></button></div></div></div></aside><footer class="w-full bg-surface-container-lowest py-space-lg mb-20"><div class="max-w-[1800px] mx-auto px-gutter-mobile lg:px-margin flex flex-col md:flex-row items-center justify-between gap-space-sm text-on-surface-variant font-label-sm text-label-sm tracking-wider uppercase"><p>PROJECTMATE 2025</p><div class="flex items-center gap-space-md"><span class="hover:text-on-surface transition-colors cursor-pointer">Documentation</span></div></div></footer></body></html>'

# Write it out
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
