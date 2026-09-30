import { useEffect, useRef } from 'react';

export default function HtmlRenderer({ htmlContent }: { htmlContent: string }) {
  const containerRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!containerRef.current) return;
    
    // Clear old scripts if any (though this component probably only mounts once)
    const oldScripts = document.querySelectorAll('.dynamic-script');
    oldScripts.forEach(s => s.remove());

    const scripts = containerRef.current.querySelectorAll('script');
    scripts.forEach(script => {
      const newScript = document.createElement('script');
      // Copy all attributes (like src, type)
      Array.from(script.attributes).forEach(attr => newScript.setAttribute(attr.name, attr.value));
      // Copy content
      newScript.textContent = script.textContent;
      newScript.className = 'dynamic-script';
      // Append to document to execute
      document.body.appendChild(newScript);
    });

    return () => {
      // Cleanup injected scripts on unmount to avoid duplicates
      const injectedScripts = document.querySelectorAll('.dynamic-script');
      injectedScripts.forEach(s => s.remove());
    };
  }, [htmlContent]);

  return <div ref={containerRef} dangerouslySetInnerHTML={{ __html: htmlContent }} />;
}
