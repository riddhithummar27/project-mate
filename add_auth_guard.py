import os
import re

html_files = ['overview.html', 'command-hub.html', 'team-orbit.html', 'task-constellation.html', 'emergency-sos.html', 'journey.html']

auth_guard_script = '''
<script type="module">
  import { auth, db } from '/src/firebase.js';
  import { onAuthStateChanged } from 'firebase/auth';
  import { doc, getDoc } from 'firebase/firestore';

  onAuthStateChanged(auth, async (user) => {
    if (!user) {
      window.location.href = '/login.html';
    } else {
      // Fetch user data from firestore to update header
      const userDoc = await getDoc(doc(db, 'users', user.uid));
      if(userDoc.exists()) {
         const userData = userDoc.data();
         const nameEls = document.querySelectorAll('.user-name-display');
         nameEls.forEach(el => el.textContent = userData.name);
      }
    }
  });
</script>
'''

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Add auth guard script before closing body
    if 'import { auth, db } from' not in content:
        content = content.replace('</body>', auth_guard_script + '\n</body>')
    
    # Update the header name span to have class 'user-name-display'
    content = re.sub(r'<span class="font-label-sm text-on-primary font-bold tracking-wide">Riddhi</span>', r'<span class="font-label-sm text-on-primary font-bold tracking-wide user-name-display">Riddhi</span>', content)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Auth guard added to dashboards")
