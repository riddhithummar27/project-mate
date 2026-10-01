import re

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

target = '''        // Gradient under the active continuous wave
        const grad = wCtx.createLinearGradient(0, 0, 0, h);
        grad.addColorStop(0, 'rgba(160, 120, 255, 0.35)');
        grad.addColorStop(1, 'rgba(160, 120, 255, 0)');'''

drawing_code = '''        // Gradient under the active continuous wave
        const grad = wCtx.createLinearGradient(0, 0, 0, h);
        grad.addColorStop(0, 'rgba(160, 120, 255, 0.35)');
        grad.addColorStop(1, 'rgba(160, 120, 255, 0)');
        
        wCtx.beginPath();
        wCtx.moveTo(0, h / 2);
        for(let x = 0; x < w; x++) {
            // Complex waveform (fundamental + harmonic)
            const freq = 0.005;
            const amp = 30;
            const y = (h / 2) + Math.sin(x * freq + waveOffset) * amp + Math.sin(x * freq * 2.5 + waveOffset * 1.5) * (amp * 0.4);
            wCtx.lineTo(x, y);
        }
        wCtx.lineWidth = 3;
        wCtx.strokeStyle = 'rgba(208, 188, 255, 0.9)'; // Neon primary
        wCtx.stroke();
        
        // Fill area under the wave
        wCtx.lineTo(w, h);
        wCtx.lineTo(0, h);
        wCtx.fillStyle = grad;
        wCtx.fill();'''

if target in content:
    content = content.replace(target, drawing_code)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Injected actual waveform drawing code!")
else:
    print("Could not find the target for waveform drawing!")

