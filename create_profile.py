import os

html_content = '''<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ProjectMate - Profile</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&family=Syne:wght@600;700;800&display=swap" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" rel="stylesheet" />
    <style>
        body { margin: 0; padding: 0; background-color: #15111d; color: #e8dff1; }
        ::-webkit-scrollbar { display: none; }
        /* Smooth transitions */
        .input-field {
            transition: border-color 0.3s ease, box-shadow 0.3s ease;
        }
        .input-field:focus {
            border-color: #d0bcff;
            box-shadow: 0 0 0 2px rgba(208, 188, 255, 0.2);
        }
    </style>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <script>
        tailwind.config = {
            darkMode: "class",
            theme: {
                extend: {
                    colors: {
                        surface: "#15111d",
                        "on-surface": "#e8dff1",
                        "on-surface-variant": "#cbc3d7",
                        "surface-container": "#221e2a",
                        "surface-container-high": "#2c2835",
                        "surface-container-highest": "#373340",
                        primary: "#d0bcff",
                        "on-primary": "#3c0091",
                        "primary-container": "#a078ff",
                        "on-primary-container": "#340080",
                        secondary: "#ffb4a9",
                        "on-secondary": "#670504",
                        tertiary: "#f1c048",
                        "on-tertiary": "#3f2e00",
                        error: "#ffb4ab",
                        "on-error": "#690005",
                        outline: "#958ea0",
                        "outline-variant": "#494454"
                    },
                    fontFamily: {
                        "body-md": ["Plus Jakarta Sans"],
                        "headline-md": ["Syne"],
                        "label-sm": ["Space Grotesk"]
                    }
                }
            }
        };
    </script>
</head>
<body class="bg-surface font-body-md text-on-surface antialiased min-h-screen relative pb-24">

<div class="max-w-4xl mx-auto w-full px-6 py-10 relative z-10">
    
    <!-- Header -->
    <div class="flex items-center gap-4 mb-10">
        <button onclick="window.location.href='overview.html'" class="w-10 h-10 rounded-full bg-surface-container flex items-center justify-center hover:bg-surface-container-high transition-colors border border-outline-variant/30 text-on-surface">
            <span class="material-symbols-outlined text-[20px]">arrow_back</span>
        </button>
        <div>
            <h1 class="font-headline-md text-3xl uppercase tracking-tight text-on-surface">Mission Profile</h1>
            <p class="text-sm font-label-sm uppercase tracking-wider text-primary mt-1">Manage Identity & Telemetry</p>
        </div>
    </div>

    <!-- Profile Editor Form -->
    <form id="profileForm" class="space-y-8">
        
        <!-- Avatar Section -->
        <div class="bg-surface-container/60 border border-white/5 rounded-3xl p-8 flex flex-col md:flex-row items-center gap-8 shadow-xl">
            <div class="relative group cursor-pointer">
                <div class="w-32 h-32 rounded-full bg-primary-container overflow-hidden border-4 border-surface shadow-[0_0_20px_rgba(208,188,255,0.3)]">
                    <img src="https://api.dicebear.com/7.x/bottts/svg?seed=Riddhi" alt="Avatar" class="w-full h-full object-cover">
                </div>
                <!-- Overlay on hover -->
                <div class="absolute inset-0 rounded-full bg-black/60 flex flex-col items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity">
                    <span class="material-symbols-outlined text-white mb-1">add_a_photo</span>
                    <span class="text-[10px] uppercase font-bold text-white tracking-wider">Change</span>
                </div>
            </div>
            <div class="flex-1 w-full text-center md:text-left">
                <h2 class="text-2xl font-headline-md text-on-surface font-bold">Riddhi Thummar</h2>
                <div class="inline-flex items-center gap-2 px-3 py-1 bg-tertiary/20 text-tertiary rounded-full font-label-sm uppercase tracking-wider mt-2 border border-tertiary/30">
                    <span class="material-symbols-outlined text-[14px]">code_blocks</span> Lead Developer
                </div>
                <p class="text-sm text-on-surface-variant mt-4 max-w-md">Keep your telemetry updated so your squad knows who to contact during critical maneuvers.</p>
            </div>
        </div>

        <!-- Form Fields -->
        <div class="bg-surface-container/60 border border-white/5 rounded-3xl p-8 shadow-xl">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                
                <!-- Full Name -->
                <div>
                    <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Full Name</label>
                    <div class="relative">
                        <span class="absolute left-4 top-1/2 -translate-y-1/2 material-symbols-outlined text-outline">person</span>
                        <input type="text" value="Riddhi Thummar" class="input-field w-full bg-surface-container-highest border border-white/10 rounded-xl pl-12 pr-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
                    </div>
                </div>

                <!-- Role -->
                <div>
                    <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Primary Role</label>
                    <div class="relative">
                        <span class="absolute left-4 top-1/2 -translate-y-1/2 material-symbols-outlined text-outline">engineering</span>
                        <input type="text" value="Lead Developer" class="input-field w-full bg-surface-container-highest border border-white/10 rounded-xl pl-12 pr-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
                    </div>
                </div>

                <!-- Email -->
                <div>
                    <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Email Address</label>
                    <div class="relative">
                        <span class="absolute left-4 top-1/2 -translate-y-1/2 material-symbols-outlined text-outline">mail</span>
                        <input type="email" value="riddhi@projectmate.dev" class="input-field w-full bg-surface-container-highest border border-white/10 rounded-xl pl-12 pr-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
                    </div>
                </div>

                <!-- Phone -->
                <div>
                    <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Phone Number</label>
                    <div class="relative">
                        <span class="absolute left-4 top-1/2 -translate-y-1/2 material-symbols-outlined text-outline">call</span>
                        <input type="tel" value="+1 (555) 123-4567" class="input-field w-full bg-surface-container-highest border border-white/10 rounded-xl pl-12 pr-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
                    </div>
                </div>

                <!-- GitHub -->
                <div>
                    <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">GitHub ID</label>
                    <div class="relative">
                        <span class="absolute left-4 top-1/2 -translate-y-1/2 material-symbols-outlined text-outline">terminal</span>
                        <input type="text" value="riddhithummar27" class="input-field w-full bg-surface-container-highest border border-white/10 rounded-xl pl-12 pr-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
                    </div>
                </div>

                <!-- LinkedIn -->
                <div>
                    <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">LinkedIn URL</label>
                    <div class="relative">
                        <span class="absolute left-4 top-1/2 -translate-y-1/2 material-symbols-outlined text-outline">link</span>
                        <input type="url" value="https://linkedin.com/in/riddhithummar" class="input-field w-full bg-surface-container-highest border border-white/10 rounded-xl pl-12 pr-4 py-3 text-on-surface focus:outline-none focus:border-primary transition-colors">
                    </div>
                </div>
                
                <!-- Bio -->
                <div class="md:col-span-2">
                    <label class="block text-xs font-bold text-on-surface-variant uppercase tracking-wider mb-2">Bio / Mission Statement</label>
                    <textarea rows="3" class="input-field w-full bg-surface-container-highest border border-white/10 rounded-xl p-4 text-on-surface focus:outline-none focus:border-primary transition-colors">Building the future of team collaboration through robust algorithms and neon UI.</textarea>
                </div>
                
            </div>
        </div>

        <!-- Action Bar (Sticky Bottom) -->
        <div class="fixed bottom-0 left-0 right-0 p-6 bg-surface-container/80 backdrop-blur-xl border-t border-white/10 z-50">
            <div class="max-w-4xl mx-auto flex flex-col md:flex-row items-center justify-between gap-4">
                
                <button type="button" id="logoutBtn" class="w-full md:w-auto px-6 py-3 rounded-full flex items-center justify-center gap-2 text-error bg-error/10 hover:bg-error/20 border border-error/30 font-bold transition-colors">
                    <span class="material-symbols-outlined">logout</span> Eject / Log Out
                </button>
                
                <div class="flex items-center gap-3 w-full md:w-auto">
                    <button type="button" id="discardBtn" class="flex-1 md:flex-none px-6 py-3 rounded-full bg-surface-container-highest hover:bg-surface-container-highest/80 text-on-surface font-bold transition-colors border border-white/10">
                        Discard
                    </button>
                    <button type="submit" class="flex-1 md:flex-none px-8 py-3 rounded-full bg-primary text-on-primary font-bold shadow-[0_0_16px_rgba(208,188,255,0.4)] hover:scale-105 transition-transform flex items-center justify-center gap-2">
                        <span class="material-symbols-outlined">save</span> Save Details
                    </button>
                </div>
                
            </div>
        </div>

    </form>
</div>

<script type="module">
    document.addEventListener('DOMContentLoaded', () => {
        const form = document.getElementById('profileForm');
        const discardBtn = document.getElementById('discardBtn');
        const logoutBtn = document.getElementById('logoutBtn');

        // Handle Save
        form.addEventListener('submit', (e) => {
            e.preventDefault();
            // Simulate saving data
            const btn = form.querySelector('button[type="submit"]');
            const originalText = btn.innerHTML;
            btn.innerHTML = <span class="material-symbols-outlined animate-spin">sync</span> Saving...;
            
            setTimeout(() => {
                // Redirect back to overview after saving
                window.location.href = 'overview.html';
            }, 800);
        });

        // Handle Discard
        discardBtn.addEventListener('click', (e) => {
            e.preventDefault();
            window.location.href = 'overview.html';
        });

        // Handle Log Out
        logoutBtn.addEventListener('click', async (e) => {
            e.preventDefault();
            if (confirm("Are you sure you want to log out and eject from ProjectMate?")) {
                try {
                    const { logout } = await import('./src/firebase.js');
                    await logout();
                    window.location.replace('login.html');
                } catch (err) {
                    console.error("Logout err:", err);
                    // Even if firebase fails (e.g. offline), let's route to login
                    window.location.replace('login.html');
                }
            }
        });
    });
</script>

</body>
</html>
'''

with open('profile.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("profile.html created successfully.")

