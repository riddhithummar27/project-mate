import fs from 'fs';

const html1 = fs.readFileSync('raw1.html', 'utf8');
const html2 = fs.readFileSync('raw2.html', 'utf8');
const html3 = fs.readFileSync('raw3.html', 'utf8');

function convertHtmlToReact(htmlStr) {
  let body = htmlStr.match(/<body[^>]*>([\s\S]*?)<\/body>/i)[1];
  
  // Extract scripts to put them back as text so we can run them in a useEffect if needed, but for now we just dump the HTML.
  // Actually, scripts in innerHTML don't run. We might need to run them.
  // We can just dump the HTML and evaluate scripts manually, or we can just ignore scripts for now as the user mentioned React/Firebase.
  
  return `
import React, { useEffect, useRef } from 'react';

export default function Page() {
  const containerRef = useRef<HTMLDivElement>(null);
  
  useEffect(() => {
    if (containerRef.current) {
      const scripts = containerRef.current.querySelectorAll('script');
      scripts.forEach(script => {
        const newScript = document.createElement('script');
        Array.from(script.attributes).forEach(attr => newScript.setAttribute(attr.name, attr.value));
        newScript.appendChild(document.createTextNode(script.innerHTML));
        script.parentNode?.replaceChild(newScript, script);
      });
    }
  }, []);

  return (
    <div ref={containerRef} dangerouslySetInnerHTML={{ __html: ${JSON.stringify(body)} }} />
  );
}
`;
}

fs.writeFileSync('src/pages/Dashboard.tsx', convertHtmlToReact(html1));
fs.writeFileSync('src/pages/TaskConstellation.tsx', convertHtmlToReact(html2));
fs.writeFileSync('src/pages/TeamOrbit.tsx', convertHtmlToReact(html3));
