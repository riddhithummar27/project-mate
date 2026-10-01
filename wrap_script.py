import os

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Look for <script> right before // Waveform Node Scrub Interaction
if '<script>' not in content.split('// Waveform Node Scrub Interaction')[0][-50:]:
    idx = content.find('// Waveform Node Scrub Interaction')
    if idx != -1:
        # Check where to end it.
        # It should end before the const profileBtns logic if it's there.
        # Or just right before </body>.
        end_idx = content.find("const profileBtns = document.querySelectorAll('.profile-logout-btn');")
        if end_idx == -1:
            # End before firebase logic or </body>
            end_idx = content.find('<script type="module">')
            if end_idx == -1:
                end_idx = content.rfind('</body>')
                
        fixed = content[:idx] + "\n<script>\n" + content[idx:end_idx] + "\n</script>\n" + content[end_idx:]
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(fixed)
        print("Wrapped all micro-interactions and canvas code in <script> tag.")

