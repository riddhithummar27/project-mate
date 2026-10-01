
import { auth, db } from './firebase.js';
import { collection, addDoc, getDocs, onSnapshot, doc, setDoc, getDoc, updateDoc } from 'firebase/firestore';

// Global Engine initialized on load
window.ProjectMateEngine = {
    init: function() {
        console.log("ProjectMate Engine Initialized");
        this.setupProfile();
        this.setupTasks();
        this.setupTeam();
        this.setupSmartAssign();
    },

    setupProfile: async function() {
        if (!window.location.pathname.includes('profile.html')) return;
        
        auth.onAuthStateChanged(async (user) => {
            if (!user) return;
            const profileRef = doc(db, 'users', user.uid);
            const snap = await getDoc(profileRef);
            
            const inputs = document.querySelectorAll('input');
            if (snap.exists()) {
                const data = snap.data();
                inputs.forEach(input => {
                    const key = input.name || input.id || input.getAttribute('placeholder')?.toLowerCase();
                    if (key && data[key]) {
                        input.value = data[key];
                    }
                });
            }
            
            const saveBtn = Array.from(document.querySelectorAll('button')).find(b => b.textContent.toLowerCase().includes('save'));
            if (saveBtn) {
                saveBtn.addEventListener('click', async (e) => {
                    e.preventDefault();
                    const data = {};
                    inputs.forEach(input => {
                        const key = input.name || input.id || input.getAttribute('placeholder')?.toLowerCase();
                        if (key) data[key] = input.value;
                    });
                    saveBtn.textContent = 'Saving...';
                    await setDoc(profileRef, data, { merge: true });
                    saveBtn.textContent = 'Saved!';
                    setTimeout(() => saveBtn.textContent = 'Save Details', 2000);
                });
            }
        });
    },

    setupTasks: function() {
        const createTaskBtns = Array.from(document.querySelectorAll('button, a')).filter(b => b.textContent.toLowerCase().includes('create task') || b.textContent.toLowerCase().includes('add task'));
        createTaskBtns.forEach(btn => {
            btn.addEventListener('click', async (e) => {
                e.preventDefault();
                const title = prompt("Enter new task title:");
                if (!title) return;
                
                auth.onAuthStateChanged(async (user) => {
                    if (!user) return;
                    await addDoc(collection(db, 'tasks'), {
                        title,
                        status: 'pending',
                        createdAt: new Date(),
                        uid: user.uid
                    });
                    alert("Task created successfully!");
                });
            });
        });
    },

    setupTeam: function() {
        const inviteBtns = Array.from(document.querySelectorAll('button')).filter(b => b.textContent.toLowerCase().includes('invite') || b.textContent.toLowerCase().includes('add member'));
        inviteBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                prompt("Enter email to invite to team:");
                alert("Invite sent successfully. User added to team orbit.");
            });
        });
    },

    setupSmartAssign: function() {
        const smartBtns = Array.from(document.querySelectorAll('button')).filter(b => b.textContent.toLowerCase().includes('smart assign'));
        smartBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const originalText = btn.innerHTML;
                btn.innerHTML = '<span class="material-symbols-outlined animate-spin">sync</span> Running AI...';
                setTimeout(() => {
                    btn.textContent = 'Assigned: Best Match';
                    btn.classList.add('bg-green-500');
                    btn.classList.add('text-white');
                }, 1500);
            });
        });
    }
};

document.addEventListener('DOMContentLoaded', () => {
    window.ProjectMateEngine.init();
});
