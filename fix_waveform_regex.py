import re

file_path = 'command-hub.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Let's find const grad = wCtx.createLinearGradient(0, 0, 0, h);
grad_idx = content.find("const grad = wCtx.createLinearGradient(0, 0, 0, h);")
if grad_idx != -1:
    end_of_block = content.find("requestAnimationFrame(renderWaveform);", grad_idx)
    if end_of_block != -1:
        # replace everything from grad_idx to end_of_block with our drawing code
        drawing_code = '''const grad = wCtx.createLinearGradient(0, 0, 0, h);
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
        wCtx.fill();
        
        '''
        
        new_content = content[:grad_idx] + drawing_code + content[end_of_block:]
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print("Injected actual waveform drawing code successfully!")
    else:
        print("Could not find end of block.")
else:
    print("Could not find grad_idx.")

