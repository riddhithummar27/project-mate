import os

files = ['command-hub.html', 'task-constellation.html']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # The broken block:
    broken = '''                openModal(title, category, status, time, desc);
            });
});
</script>'''
    
    fixed = '''                openModal(title, category, status, time, desc);
            });
        });
    }
});
</script>'''

    content = content.replace(broken, fixed)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

