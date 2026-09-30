import json
import re

transcript_path = r'C:\Users\thumm\.gemini\antigravity\brain\17e19c2a-5bf9-44ac-8d4c-57bb4ca55614\.system_generated\logs\transcript_full.jsonl'

html_blocks = []
with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        try:
            data = json.loads(line)
            if data.get('type') == 'USER_INPUT' and 'content' in data:
                content = data['content']
                # find all html blocks
                blocks = re.findall(r'<!DOCTYPE html>.*?</html>', content, re.IGNORECASE | re.DOTALL)
                for b in blocks:
                    html_blocks.append(b)
        except:
            pass

for i, block in enumerate(html_blocks):
    with open(f'raw{i+1}.html', 'w', encoding='utf-8') as out:
        out.write(block)
    print(f'Wrote raw{i+1}.html')
