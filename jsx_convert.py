import json

for i, name in enumerate(['Dashboard', 'TaskConstellation', 'TeamOrbit']):
    with open(f'raw{i+1}.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Extract body content for safety, or just inject everything
    import re
    body_match = re.search(r'<body[^>]*>(.*?)</body>', html, re.IGNORECASE | re.DOTALL)
    if body_match:
        html = body_match.group(1)
        
    jsx = f'''import HtmlRenderer from '../components/HtmlRenderer';

export default function {name}() {{
  return (
    <HtmlRenderer htmlContent={{`{html.replace("`", "\\`").replace("$", "\\$")}`}} />
  );
}}
'''
    with open(f'src/pages/{name}.tsx', 'w', encoding='utf-8') as f:
        f.write(jsx)
    print(f'Converted {name}')
