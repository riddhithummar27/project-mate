import fs from 'fs';

const html1 = fs.readFileSync('raw1.html', 'utf8');
const html2 = fs.readFileSync('raw2.html', 'utf8');
const html3 = fs.readFileSync('raw3.html', 'utf8');

function convertHtmlToReact(htmlStr) {
  let body = htmlStr.match(/<body[^>]*>([\s\S]*?)<\/body>/i)[1];
  
  // Basic replacements
  body = body.replace(/class=/g, 'className=');
  body = body.replace(/for=/g, 'htmlFor=');
  body = body.replace(/<!--[\s\S]*?-->/g, ''); // remove comments
  // Some inline styles might need conversion but let's just leave them or strip them if they cause errors, or just try to replace style="..."
  body = body.replace(/style="([^"]*)"/g, (match, p1) => {
    const styleObj = {};
    p1.split(';').forEach(rule => {
      const parts = rule.split(':');
      if (parts.length === 2) {
        const key = parts[0].trim().replace(/-([a-z])/g, (g) => g[1].toUpperCase());
        const value = parts[1].trim();
        if(key) styleObj[key] = value;
      }
    });
    return `style={${JSON.stringify(styleObj)}}`;
  });
  
  // self closing tags
  const voidTags = ['img', 'br', 'hr', 'input', 'meta', 'link'];
  voidTags.forEach(tag => {
    const regex = new RegExp(`<${tag}([^>]*?)(?<!/)>`, 'gi');
    body = body.replace(regex, `<${tag}$1 />`);
  });

  return `
import React from 'react';

export default function Page() {
  return (
    <>
      ${body}
    </>
  );
}
`;
}

fs.writeFileSync('src/pages/Dashboard.tsx', convertHtmlToReact(html1));
fs.writeFileSync('src/pages/TaskConstellation.tsx', convertHtmlToReact(html2));
fs.writeFileSync('src/pages/TeamOrbit.tsx', convertHtmlToReact(html3));
