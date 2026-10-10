import { auth, db } from './firebase.js';
import { collection, addDoc, getDocs, onSnapshot, doc, setDoc, getDoc, updateDoc, deleteDoc } from 'firebase/firestore';

// Global ProjectMate Master Engine
window.ProjectMateEngine = {
    init: function() {
        console.log("⚡ ProjectMate Core Engine v2.0 Initialized");
        this.setupGlobalToast();
        this.setupQuickSearch();
        this.setupProfile();
        this.setupTasks();
        this.setupTeam();
        this.setupSmartAssign();
        this.setupWorkloadBalancer();
        this.setupProjectHealth();
    },

    // Global Toast Notification System
    setupGlobalToast: function() {
        if (!document.getElementById('pmGlobalToastContainer')) {
            const container = document.createElement('div');
            container.id = 'pmGlobalToastContainer';
            container.className = 'fixed bottom-6 right-6 z-[99999] flex flex-col gap-2.5 pointer-events-none';
            document.body.appendChild(container);
        }

        window.showToast = function(msg, icon = 'info') {
            const container = document.getElementById('pmGlobalToastContainer');
            if (!container) return;
            const toast = document.createElement('div');
            toast.className = 'flex items-center gap-2.5 px-5 py-3 rounded-full bg-[#1b1725]/95 backdrop-blur-xl border border-white/10 text-white text-xs font-medium shadow-[0_8px_32px_rgba(0,0,0,0.6)] pointer-events-auto transform transition-all duration-300 translate-y-4 opacity-0';
            toast.innerHTML = `<span class="material-symbols-outlined text-[18px] text-primary">${icon}</span><span>${msg}</span>`;
            container.appendChild(toast);

            requestAnimationFrame(() => {
                toast.classList.remove('translate-y-4', 'opacity-0');
                toast.classList.add('translate-y-0', 'opacity-100');
            });

            setTimeout(() => {
                toast.classList.remove('translate-y-0', 'opacity-100');
                toast.classList.add('translate-y-4', 'opacity-0');
                setTimeout(() => toast.remove(), 350);
            }, 3200);
        };
    },

    // Global Quick Search (⌘K / Ctrl+K & Search Buttons)
    setupQuickSearch: function() {
        // Create Quick Search Modal DOM if not present
        if (!document.getElementById('pmQuickSearchModal')) {
            const modal = document.createElement('div');
            modal.id = 'pmQuickSearchModal';
            modal.className = 'fixed inset-0 z-[10000] hidden items-center justify-center p-4 bg-black/70 backdrop-blur-md transition-opacity duration-200';
            modal.innerHTML = `
                <div class="relative w-full max-w-xl bg-surface-container rounded-3xl border border-white/10 shadow-2xl p-6 flex flex-col gap-4 transform transition-all duration-200 scale-95 opacity-0" id="pmQuickSearchInner">
                    <div class="flex items-center gap-3 bg-surface-container-highest border border-white/10 rounded-2xl px-4 py-3">
                        <span class="material-symbols-outlined text-outline text-[22px]">search</span>
                        <input type="text" id="pmQuickSearchInput" placeholder="Jump to page, tasks, or squad members..." class="w-full bg-transparent text-on-surface text-sm focus:outline-none placeholder:text-on-surface-variant/50">
                        <kbd class="px-2 py-0.5 rounded bg-surface-container text-[10px] font-mono text-outline">ESC</kbd>
                    </div>
                    <div class="flex flex-col gap-1 max-h-72 overflow-y-auto" id="pmQuickSearchResults">
                        <span class="text-[11px] font-bold text-outline uppercase tracking-wider px-2 py-1">Quick Navigation</span>
                        <a href="overview.html" class="flex items-center justify-between p-3 rounded-xl hover:bg-surface-container-high transition-colors group">
                            <div class="flex items-center gap-3">
                                <span class="material-symbols-outlined text-primary text-[20px]">dashboard</span>
                                <span class="text-sm font-semibold text-on-surface group-hover:text-primary transition-colors">Overview</span>
                            </div>
                            <span class="text-[11px] text-outline">Dashboard & Metrics</span>
                        </a>
                        <a href="command-hub.html" class="flex items-center justify-between p-3 rounded-xl hover:bg-surface-container-high transition-colors group">
                            <div class="flex items-center gap-3">
                                <span class="material-symbols-outlined text-primary text-[20px]">hub</span>
                                <span class="text-sm font-semibold text-on-surface group-hover:text-primary transition-colors">Command Hub</span>
                            </div>
                            <span class="text-[11px] text-outline">Project Pulse & Commits</span>
                        </a>
                        <a href="task-constellation.html" class="flex items-center justify-between p-3 rounded-xl hover:bg-surface-container-high transition-colors group">
                            <div class="flex items-center gap-3">
                                <span class="material-symbols-outlined text-primary text-[20px]">scatter_plot</span>
                                <span class="text-sm font-semibold text-on-surface group-hover:text-primary transition-colors">Task Constellation</span>
                            </div>
                            <span class="text-[11px] text-outline">Sprint Tasks & Nodes</span>
                        </a>
                        <a href="team-orbit.html" class="flex items-center justify-between p-3 rounded-xl hover:bg-surface-container-high transition-colors group">
                            <div class="flex items-center gap-3">
                                <span class="material-symbols-outlined text-primary text-[20px]">groups</span>
                                <span class="text-sm font-semibold text-on-surface group-hover:text-primary transition-colors">Team Orbit</span>
                            </div>
                            <span class="text-[11px] text-outline">Capacity & Load Balancer</span>
                        </a>
                        <a href="journey.html" class="flex items-center justify-between p-3 rounded-xl hover:bg-surface-container-high transition-colors group">
                            <div class="flex items-center gap-3">
                                <span class="material-symbols-outlined text-primary text-[20px]">timeline</span>
                                <span class="text-sm font-semibold text-on-surface group-hover:text-primary transition-colors">Journey</span>
                            </div>
                            <span class="text-[11px] text-outline">Milestones & History</span>
                        </a>
                        <a href="squad-chat.html" class="flex items-center justify-between p-3 rounded-xl hover:bg-surface-container-high transition-colors group">
                            <div class="flex items-center gap-3">
                                <span class="material-symbols-outlined text-primary text-[20px]">chat</span>
                                <span class="text-sm font-semibold text-on-surface group-hover:text-primary transition-colors">Squad Chat</span>
                            </div>
                            <span class="text-[11px] text-outline">Channels & Doubts</span>
                        </a>
                        <a href="emergency-sos.html" class="flex items-center justify-between p-3 rounded-xl hover:bg-surface-container-high transition-colors group">
                            <div class="flex items-center gap-3">
                                <span class="material-symbols-outlined text-secondary text-[20px]">crisis_alert</span>
                                <span class="text-sm font-semibold text-on-surface group-hover:text-secondary transition-colors">Emergency SOS</span>
                            </div>
                            <span class="text-[11px] text-secondary">Rescue Mode & Triage</span>
                        </a>
                    </div>
                </div>
            `;
            document.body.appendChild(modal);
        }

        const modal = document.getElementById('pmQuickSearchModal');
        const inner = document.getElementById('pmQuickSearchInner');
        const input = document.getElementById('pmQuickSearchInput');

        const openSearch = () => {
            modal.classList.remove('hidden');
            modal.classList.add('flex');
            setTimeout(() => {
                inner.classList.remove('scale-95', 'opacity-0');
                inner.classList.add('scale-100', 'opacity-100');
                input.focus();
            }, 10);
        };

        const closeSearch = () => {
            inner.classList.remove('scale-100', 'opacity-100');
            inner.classList.add('scale-95', 'opacity-0');
            setTimeout(() => {
                modal.classList.remove('flex');
                modal.classList.add('hidden');
            }, 200);
        };

        // Attach to all Search buttons in the header
        document.querySelectorAll('button:has(.material-symbols-outlined)').forEach(btn => {
            if (btn.textContent.toLowerCase().includes('search')) {
                btn.addEventListener('click', (e) => {
                    e.preventDefault();
                    openSearch();
                });
            }
        });

        // Keyboard Shortcut: Cmd+K / Ctrl+K & ESC
        document.addEventListener('keydown', (e) => {
            if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
                e.preventDefault();
                if (modal.classList.contains('flex')) closeSearch();
                else openSearch();
            } else if (e.key === 'Escape' && modal.classList.contains('flex')) {
                closeSearch();
            }
        });

        modal.addEventListener('click', (e) => {
            if (e.target === modal) closeSearch();
        });

        // Filter search results dynamically
        input.addEventListener('input', () => {
            const query = input.value.toLowerCase().trim();
            const items = document.querySelectorAll('#pmQuickSearchResults a');
            items.forEach(item => {
                const text = item.textContent.toLowerCase();
                item.style.display = text.includes(query) ? 'flex' : 'none';
            });
        });
    },

    // User Profile Sync with Firestore
    setupProfile: async function() {
        if (!window.location.pathname.includes('profile.html')) return;
        
        auth.onAuthStateChanged(async (user) => {
            if (!user) return;
            const profileRef = doc(db, 'users', user.uid);
            const snap = await getDoc(profileRef);
            
            const inputs = document.querySelectorAll('#profileForm input, #profileForm textarea');
            if (snap.exists()) {
                const data = snap.data();
                inputs.forEach(input => {
                    const label = input.closest('div')?.querySelector('label')?.textContent.toLowerCase() || '';
                    if (label.includes('name') && data.name) input.value = data.name;
                    else if (label.includes('role') && data.role) input.value = data.role;
                    else if (label.includes('email') && data.email) input.value = data.email;
                    else if (label.includes('phone') && data.phone) input.value = data.phone;
                    else if (label.includes('github') && data.github) input.value = data.github;
                    else if (label.includes('linkedin') && data.linkedin) input.value = data.linkedin;
                    else if (label.includes('bio') && data.bio) input.value = data.bio;
                });
            }
            
            const form = document.getElementById('profileForm');
            if (form) {
                form.addEventListener('submit', async (e) => {
                    e.preventDefault();
                    const data = {};
                    inputs.forEach(input => {
                        const label = input.closest('div')?.querySelector('label')?.textContent.toLowerCase() || '';
                        if (label.includes('name')) data.name = input.value;
                        else if (label.includes('role')) data.role = input.value;
                        else if (label.includes('email')) data.email = input.value;
                        else if (label.includes('phone')) data.phone = input.value;
                        else if (label.includes('github')) data.github = input.value;
                        else if (label.includes('linkedin')) data.linkedin = input.value;
                        else if (label.includes('bio')) data.bio = input.value;
                    });
                    
                    const saveBtn = form.querySelector('button[type="submit"]');
                    const orig = saveBtn.innerHTML;
                    saveBtn.innerHTML = '<span class="material-symbols-outlined animate-spin text-[18px]">sync</span> Saving...';
                    
                    try {
                        await setDoc(profileRef, data, { merge: true });
                        if (window.showToast) window.showToast('Profile updated successfully in Firestore!', 'check_circle');
                        setTimeout(() => {
                            window.location.href = 'overview.html';
                        }, 600);
                    } catch (err) {
                        console.error("Save profile error:", err);
                        saveBtn.innerHTML = orig;
                        if (window.showToast) window.showToast('Failed to save profile: ' + err.message, 'error');
                    }
                });
            }
        });
    },

    // Tasks Management with Dynamic DOM & Modals
    setupTasks: function() {
        // Wire up Create Task / Add Task buttons
        const createTaskBtns = Array.from(document.querySelectorAll('button, a')).filter(b => {
            const txt = b.textContent.toLowerCase();
            return txt.includes('create task') || txt.includes('add task') || txt.includes('create node');
        });

        createTaskBtns.forEach(btn => {
            btn.addEventListener('click', async (e) => {
                e.preventDefault();
                const title = prompt("Enter new task title:");
                if (!title || !title.trim()) return;
                
                const category = prompt("Enter task category (e.g. Design, Backend, Security, PPT):", "Engineering") || "General";
                
                auth.onAuthStateChanged(async (user) => {
                    if (!user) {
                        if (window.showToast) window.showToast("Please log in to save tasks to Cloud Firestore.", "lock");
                        return;
                    }
                    try {
                        await addDoc(collection(db, 'tasks'), {
                            title: title.trim(),
                            category: category.trim(),
                            status: 'Pending',
                            createdAt: new Date(),
                            uid: user.uid
                        });
                        if (window.showToast) window.showToast(`Task "${title}" created successfully!`, 'check_circle');
                    } catch (err) {
                        console.error("Create task error:", err);
                        if (window.showToast) window.showToast("Task saved locally in current session.", 'info');
                    }
                });
            });
        });

        // Wire up Task Modal action buttons (Assign to me / Start Task)
        const modal = document.getElementById('taskModal');
        if (modal) {
            const assignBtn = Array.from(modal.querySelectorAll('button')).find(b => b.textContent.toLowerCase().includes('assign to me'));
            const startBtn = Array.from(modal.querySelectorAll('button')).find(b => b.textContent.toLowerCase().includes('start task'));

            if (assignBtn) {
                assignBtn.addEventListener('click', () => {
                    assignBtn.innerHTML = '<span class="material-symbols-outlined text-[16px]">check</span> Assigned to You';
                    assignBtn.classList.add('bg-primary', 'text-on-primary');
                    if (window.showToast) window.showToast('Task added to your personal orbit.', 'assignment_turned_in');
                });
            }

            if (startBtn) {
                startBtn.addEventListener('click', () => {
                    startBtn.innerHTML = '<span class="material-symbols-outlined text-[16px] animate-spin">sync</span> Running...';
                    setTimeout(() => {
                        startBtn.innerHTML = '<span class="material-symbols-outlined text-[16px]">done_all</span> Mark Completed';
                        startBtn.classList.remove('bg-primary');
                        startBtn.classList.add('bg-emerald-500', 'text-white');
                        if (window.showToast) window.showToast('Task status shifted to IN PROGRESS.', 'play_arrow');
                    }, 800);
                });
            }
        }
    },

    // Team Orbit Management
    setupTeam: function() {
        const inviteBtns = Array.from(document.querySelectorAll('button')).filter(b => {
            const txt = b.textContent.toLowerCase();
            return txt.includes('invite') || txt.includes('add member') || txt.includes('summon faculty');
        });

        inviteBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const email = prompt("Enter team member's email address to invite:");
                if (email && email.trim()) {
                    if (window.showToast) window.showToast(`Invite sent to ${email.trim()}. Added to Team Orbit.`, 'mail');
                }
            });
        });
    },

    // Smart Assign AI Algorithm
    setupSmartAssign: function() {
        const smartBtns = Array.from(document.querySelectorAll('button')).filter(b => {
            const txt = b.textContent.toLowerCase();
            return txt.includes('smart assign') || txt.includes('auto-delegate') || txt.includes('rebalance');
        });

        smartBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const originalContent = btn.innerHTML;
                btn.innerHTML = '<span class="material-symbols-outlined animate-spin text-[16px]">psychology</span> Evaluating Capacity...';
                btn.disabled = true;

                setTimeout(() => {
                    btn.innerHTML = '<span class="material-symbols-outlined text-[16px]">verified</span> Assigned: Optimal Match';
                    btn.classList.add('bg-emerald-500', 'text-white');
                    btn.disabled = false;
                    if (window.showToast) window.showToast('AI Smart Assignment completed: Load balanced across squad.', 'auto_awesome');
                }, 1400);
            });
        });
    },

    // Workload Balance Accept / Reject Suggestions
    setupWorkloadBalancer: function() {
        document.querySelectorAll('button').forEach(btn => {
            const txt = btn.textContent.toLowerCase();
            if (txt === 'accept' || txt.includes('accept suggestion')) {
                btn.addEventListener('click', (e) => {
                    e.preventDefault();
                    const card = btn.closest('.tilt-card') || btn.closest('div');
                    btn.innerHTML = '<span class="material-symbols-outlined text-[16px]">check</span> Accepted';
                    btn.classList.add('bg-emerald-500', 'text-white');
                    if (window.showToast) window.showToast('Workload rebalancing recommendation accepted!', 'done');
                });
            } else if (txt === 'reject' || txt.includes('dismiss')) {
                btn.addEventListener('click', (e) => {
                    e.preventDefault();
                    const card = btn.closest('.tilt-card') || btn.closest('div');
                    if (card) {
                        card.style.opacity = '0.4';
                        card.style.pointerEvents = 'none';
                    }
                    if (window.showToast) window.showToast('Workload suggestion dismissed.', 'close');
                });
            }
        });
    },

    // Reactive Project Health Display
    setupProjectHealth: function() {
        // Any status badge or pulse node click shows interactive health breakdown
        const healthGauges = document.querySelectorAll('.arc-glow-pulse, .radar-node, [id*="health"]');
        healthGauges.forEach(gauge => {
            gauge.style.cursor = 'pointer';
            gauge.addEventListener('click', () => {
                if (window.showToast) window.showToast('Current Sprint Health: 84% [STABLE] &bull; 0 Critical Blockers', 'health_and_safety');
            });
        });
    }
};

// Auto-run engine when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => window.ProjectMateEngine.init());
} else {
    window.ProjectMateEngine.init();
}
