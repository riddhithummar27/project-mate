import os
import re

firebase_js_path = 'src/firebase.js'
with open(firebase_js_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Add GoogleAuthProvider to import
content = content.replace('GithubAuthProvider,', 'GithubAuthProvider, GoogleAuthProvider,')

# Add google provider instantiation
content = content.replace('const githubProvider = new GithubAuthProvider();', 'const githubProvider = new GithubAuthProvider();\nconst googleProvider = new GoogleAuthProvider();')

# Add loginWithGoogle function
google_func = '''
export const loginWithGoogle = async () => {
    try {
        const result = await signInWithPopup(auth, googleProvider);
        const user = result.user;
        const userDocRef = doc(db, 'users', user.uid);
        const userDocSnap = await getDoc(userDocRef);
        if (!userDocSnap.exists()) {
            await setDoc(userDocRef, {
                name: user.displayName || user.email?.split('@')[0] || 'Google User',
                email: user.email,
                role: 'student',
                createdAt: new Date()
            });
        }
        return user;
    } catch (error) {
        throw error;
    }
};
'''
content = content.replace('export const logout = () => signOut(auth);', google_func + '\nexport const logout = () => signOut(auth);')

with open(firebase_js_path, 'w', encoding='utf-8') as f:
    f.write(content)

# Now attach listeners in HTML
html_files = ['login.html', 'signup.html']

google_script_addition = '''
  const googleBtn = document.getElementById('googleAuthBtn');
  if(googleBtn) {
      googleBtn.addEventListener('click', async () => {
          try {
              const { loginWithGoogle } = await import('/src/firebase.js');
              const user = await loginWithGoogle();
              console.log("Google Auth successful:", user);
              window.location.href = '/overview.html';
          } catch (error) {
              console.error(error);
              alert("Google authentication failed: " + error.message);
          }
      });
  }
'''

for file in html_files:
    if not os.path.exists(file): continue
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Add id to google button
    # <button class="w-full h-12 bg-surface-container
    content = re.sub(
        r'<button class="w-full h-12 bg-surface-container hover:bg-surface-container-high text-on-surface font-label-lg text-label-lg rounded-full transition-all duration-150 flex items-center justify-center gap-space-xs cursor-pointer shadow-sm" type="button">',
        r'<button id="googleAuthBtn" class="w-full h-12 bg-surface-container hover:bg-surface-container-high text-on-surface font-label-lg text-label-lg rounded-full transition-all duration-150 flex items-center justify-center gap-space-xs cursor-pointer shadow-sm" type="button">',
        content
    )

    # Insert script
    content = content.replace('const githubBtn', google_script_addition + '\n  const githubBtn')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Added Google Auth logic!")
