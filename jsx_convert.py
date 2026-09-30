import re
import os

def to_camel_case(snake_str):
    components = snake_str.split('-')
    return components[0] + ''.join(x.title() for x in components[1:])

def style_to_object(style_str):
    # Convert 'color: red; margin-top: 10px;' to '{color: "red", marginTop: "10px"}'
    rules = [r.strip() for r in style_str.split(';') if r.strip()]
    obj_str = []
    for rule in rules:
        parts = rule.split(':', 1)
        if len(parts) == 2:
            key = to_camel_case(parts[0].strip())
            val = parts[1].strip().replace('"', "'")
            obj_str.append(f'{key}: "{val}"')
    return "{" + ", ".join(obj_str) + "}"

def convert_html_to_jsx(html_content):
    # Extract body content
    body_match = re.search(r'<body[^>]*>(.*?)</body>', html_content, re.IGNORECASE | re.DOTALL)
    if body_match:
        content = body_match.group(1)
    else:
        content = html_content
        
    # Remove scripts
    content = re.sub(r'<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>', '', content, flags=re.IGNORECASE)
    # Remove styles
    content = re.sub(r'<style\b[^<]*(?:(?!<\/style>)<[^<]*)*<\/style>', '', content, flags=re.IGNORECASE)
    # Remove comments
    content = re.sub(r'<!--.*?-->', '', content, flags=re.DOTALL)
    
    # Replace class with className
    content = re.sub(r'\bclass=', 'className=', content)
    # Replace for with htmlFor
    content = re.sub(r'\bfor=', 'htmlFor=', content)
    
    # SVG attributes to camelCase
    svg_attrs = [
        'stroke-width', 'stroke-dasharray', 'stroke-dashoffset', 'stroke-linecap',
        'fill-rule', 'clip-rule', 'stroke-linejoin', 'fill-opacity', 'stroke-opacity'
    ]
    for attr in svg_attrs:
        camel = to_camel_case(attr)
        content = re.sub(rf'\b{attr}=', f'{camel}=', content)
        
    content = re.sub(r'\bviewbox=', 'viewBox=', content, flags=re.IGNORECASE)
    content = re.sub(r'\bpreserveaspectratio=', 'preserveAspectRatio=', content, flags=re.IGNORECASE)
    
    # Convert inline styles
    def style_replacer(match):
        return 'style={{' + style_to_object(match.group(1))[1:-1] + '}}'
    
    content = re.sub(r'style="([^"]*)"', style_replacer, content)
    
    # Close void elements properly
    void_elements = ['img', 'br', 'hr', 'input', 'meta', 'link', 'path', 'circle', 'line', 'stop', 'use', 'polygon', 'rect']
    for tag in void_elements:
        # Regex to find <tag ... > and replace with <tag ... /> if not already self-closed
        # We need to be careful not to match closing tags or already self-closed tags
        pattern = re.compile(rf'<{tag}\b([^>]*?)(?<!/)>', re.IGNORECASE)
        content = pattern.sub(rf'<{tag}\1 />', content)
        
    return content

for i, name in enumerate(['Dashboard', 'TaskConstellation', 'TeamOrbit']):
    try:
        with open(f'raw{i+1}.html', 'r', encoding='utf-8') as f:
            html = f.read()
        jsx = convert_html_to_jsx(html)
        
        # Add React wrapper
        jsx = f'''import React from 'react';
import {{ Link }} from 'react-router-dom';

export default function {name}() {{
  return (
    <>
{jsx}
    </>
  );
}}
'''
        # Quick replace for standard links
        jsx = re.sub(r'<a[^>]*href="#"[^>]*data-path="overview"[^>]*>(.*?)</a>', r'<Link to="/" className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full">\1</Link>', jsx)
        jsx = re.sub(r'<a[^>]*href="#"[^>]*data-path="task-constellation"[^>]*>(.*?)</a>', r'<Link to="/task-constellation" className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full">\1</Link>', jsx)
        jsx = re.sub(r'<a[^>]*href="#"[^>]*data-path="team-orbit"[^>]*>(.*?)</a>', r'<Link to="/team-orbit" className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all rounded-full">\1</Link>', jsx)

        with open(f'src/pages/{name}.tsx', 'w', encoding='utf-8') as f:
            f.write(jsx)
        print(f'Converted {name}')
    except Exception as e:
        print(f"Error processing raw{i+1}.html: {e}")
