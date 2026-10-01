import json
import re
import os

transcript_path = r'C:\Users\thumm\.gemini\antigravity\brain\17e19c2a-5bf9-44ac-8d4c-57bb4ca55614\.system_generated\logs\transcript_full.jsonl'
with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        try:
            data = json.loads(line)
            if data.get('source') == 'USER_EXPLICIT' and 'this is the code pls add that graph code' in data.get('content', ''):
                content = data['content']
                # extract everything between <USER_REQUEST> and </USER_REQUEST>
                match = re.search(r'<USER_REQUEST>\n(.*?)\n\.\.this is the code', content, re.DOTALL)
                if match:
                    html = match.group(1).strip()
                    with open('command-hub.html', 'w', encoding='utf-8') as out:
                        out.write(html)
                    print("Successfully restored command-hub.html from user message!")
                else:
                    print("Could not parse out the HTML from the message.")
                break
        except Exception as e:
            pass
