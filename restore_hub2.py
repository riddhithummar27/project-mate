import json
import os

transcript_path = r'C:\Users\thumm\.gemini\antigravity\brain\17e19c2a-5bf9-44ac-8d4c-57bb4ca55614\.system_generated\logs\transcript_full.jsonl'
with open(transcript_path, 'r', encoding='utf-8') as f:
    for line in f:
        try:
            data = json.loads(line)
            if data.get('source') == 'USER_EXPLICIT' and 'this is the code pls add that graph code' in data.get('content', ''):
                content = data['content']
                # parse between <USER_REQUEST> and </USER_REQUEST>
                start = content.find('<USER_REQUEST>') + len('<USER_REQUEST>')
                end = content.find('</USER_REQUEST>')
                if start != -1 and end != -1:
                    req_text = content[start:end].strip()
                    # Now extract html. HTML starts with <!DOCTYPE html> and ends with </html>
                    html_start = req_text.find('<!DOCTYPE html>')
                    html_end = req_text.find('</html>') + len('</html>')
                    if html_start != -1 and html_end != -1:
                        html = req_text[html_start:html_end]
                        with open('command-hub.html', 'w', encoding='utf-8') as out:
                            out.write(html)
                        print("Successfully restored command-hub.html!")
                    else:
                        print("Could not find HTML tags")
                else:
                    print("Could not find USER_REQUEST tags")
                break
        except Exception as e:
            pass
