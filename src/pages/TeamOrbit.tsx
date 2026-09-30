
import React from 'react';

export default function Page() {
  return (
    <>
      <header className="fixed top-0 left-0 right-0 z-50 px-gutter-mobile lg:px-margin pt-space-sm"><div className="h-20 w-full max-w-7xl mx-auto flex items-center justify-between gap-space-sm"><div className="flex items-center gap-space-sm shrink-0"><img alt="ProjectMate Emblem" className="h-8 w-auto object-contain" src="https://lh3.googleusercontent.com/aida/AEtjO1WR7L2-u7mjNh8k0o7Tivl3NXnjQSHm0cSn_R3mlkAWY_eqT5XJmm_4WC7dwcdR0kY6WU-ueXAPxeX7U-hUb59vRJxhFGX_R_7cQ3sxVTU1dbBZ7ZvLgc7WROohwtyCvoJKttx8lRahgvZ05tMfodgBx027JmQD8MFZ092YUhjvX5isnNmhTbbs-HIXGKB1NCVHdospV_IzoJrGbeZIX9q5m_q_oOrzta_7zZyHIv6RVtP0h5bGmKmNyrkE"/><span className="font-headline-md text-headline-md tracking-tight uppercase text-on-surface select-none">PROJECTMATE</span></div><div className="hidden xl:flex items-center bg-surface-container/70 backdrop-blur-2xl rounded-full p-space-xs shadow-[0_4px_24px_rgba(0,0,0,0.4)]"><nav className="flex items-center gap-1" data-active-classes="bg-primary-container text-on-primary-container rounded-full"><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="overview" href="#">Overview</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="command-hub" href="#">Command Hub</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="task-constellation" href="#">Task Constellation</a><a aria-current="page" className="px-space-md py-space-xs font-label-md transition-all bg-primary-container text-on-primary-container rounded-full" data-path="team-orbit" href="#">Team Orbit</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="journey" href="#">Journey</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="emergency-sos" href="#">Emergency SOS</a></nav></div><div className="flex items-center gap-space-xs shrink-0"><button className="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high rounded-full transition-all text-on-surface-variant hover:text-on-surface shadow-[0_2px_8px_rgba(0,0,0,0.25)]" type="button"><span className="material-symbols-outlined text-[18px]">search</span><span className="hidden sm:inline font-label-sm text-label-sm tracking-wider uppercase">Quick Search</span><kbd className="hidden md:inline px-1.5 py-0.5 rounded bg-surface-container-highest text-on-surface text-[10px] font-label-sm">⌘K</kbd></button><div className="flex items-center gap-2 px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl rounded-full shadow-[0_2px_8px_rgba(0,0,0,0.25)]"><span className="relative flex h-2 w-2"><span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-tertiary opacity-75"></span><span className="relative inline-flex rounded-full h-2 w-2 bg-tertiary"></span></span><span className="font-label-sm text-label-sm tracking-wider uppercase text-on-surface-variant">82% Healthy</span></div><div className="w-8 h-8 rounded-full bg-primary flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(208,188,255,0.35)]"><span className="material-symbols-outlined text-on-primary text-[18px]">person</span></div></div></div></header><main className="w-full pt-20 pb-32 bg-surface"><div className="flex flex-col w-full">
<div className="relative w-full overflow-hidden px-gutter-mobile lg:px-margin max-w-7xl mx-auto space-y-space-xl">
<div className="flex flex-col md:flex-row md:items-end justify-between gap-space-md pt-4">
<div>
<div className="flex items-center gap-2 mb-2">
<span className="inline-block w-2.5 h-2.5 rounded-full bg-primary animate-pulse"></span>
<span className="font-label-sm text-label-sm uppercase tracking-widest text-primary">Orbital Telemetry // Live Stream</span>
</div>
<h1 className="font-headline-lg text-headline-lg text-on-surface tracking-tight">Team Orbit &amp; Workload Dynamics</h1>
<p className="font-body-md text-body-md text-on-surface-variant max-w-xl mt-1">Autonomous gravitational load mapping, capacity rebalancing, and team DNA synthesis.</p>
</div>
<div className="flex items-center gap-space-sm bg-surface-container-high/60 backdrop-blur-xl p-space-xs rounded-full shadow-lg">
<div className="px-4 py-1.5 rounded-full bg-surface-container font-label-md text-label-md text-on-surface flex items-center gap-2">
<span className="material-symbols-outlined text-primary text-[18px]">hub</span>
<span>4 Creators Active</span>
</div>
<div className="px-4 py-1.5 rounded-full bg-secondary-container/30 text-secondary font-label-md text-label-md flex items-center gap-1.5">
<span className="material-symbols-outlined text-[16px]">warning</span>
<span>1 Stress Anomaly</span>
</div>
</div>
</div>

<section className="relative w-full rounded-lg bg-surface-container-low p-space-md lg:p-space-lg shadow-xl overflow-hidden">
<div className="absolute -top-32 -left-32 w-96 h-96 bg-primary-container/10 rounded-full blur-[100px] pointer-events-none"></div>
<div className="absolute -bottom-32 -right-32 w-96 h-96 bg-tertiary/10 rounded-full blur-[100px] pointer-events-none"></div>
<div className="grid grid-cols-1 lg:grid-cols-12 gap-space-lg items-center">

<div className="lg:col-span-7 relative flex items-center justify-center min-h-[460px] lg:min-h-[540px]">

<div className="absolute w-[440px] h-[440px] rounded-full bg-surface-container/20"></div>
<div className="absolute w-[340px] h-[340px] rounded-full bg-surface-container/35"></div>
<div className="absolute w-[220px] h-[220px] rounded-full bg-surface-container/60 shadow-[0_0_60px_rgba(160,120,255,0.06)]"></div>

<div className="relative z-10 flex flex-col items-center justify-center p-3 rounded-full bg-surface-container-highest shadow-[0_0_40px_rgba(208,188,255,0.35)] cursor-pointer group">
<div className="w-20 h-20 rounded-full p-2.5 bg-gradient-to-tr from-primary-container/40 to-primary/20 flex items-center justify-center">
<img alt="ProjectMate Emblem" className="w-14 h-14 object-contain drop-shadow-[0_0_12px_rgba(208,188,255,0.8)] group-hover:scale-105 transition-transform duration-300" src="https://lh3.googleusercontent.com/aida/AEtjO1WR7L2-u7mjNh8k0o7Tivl3NXnjQSHm0cSn_R3mlkAWY_eqT5XJmm_4WC7dwcdR0kY6WU-ueXAPxeX7U-hUb59vRJxhFGX_R_7cQ3sxVTU1dbBZ7ZvLgc7WROohwtyCvoJKttx8lRahgvZ05tMfodgBx027JmQD8MFZ092YUhjvX5isnNmhTbbs-HIXGKB1NCVHdospV_IzoJrGbeZIX9q5m_q_oOrzta_7zZyHIv6RVtP0h5bGmKmNyrkE"/>
</div>
<span className="absolute -bottom-7 font-label-sm text-label-sm tracking-widest uppercase text-primary font-bold">CORE NODE</span>
</div>

<div className="orbit-node absolute -translate-x-1/2 -translate-y-1/2 cursor-pointer transition-transform hover:scale-105" onclick="selectMember('riddhi')" style={{"top":"15%","left":"50%"}}>
<div className="flex items-center gap-3 bg-surface-container/90 backdrop-blur-xl px-3.5 py-2.5 rounded-full shadow-[0_8px_24px_rgba(0,0,0,0.5)] hover:bg-surface-container-high transition-all">
<div className="relative">
<div className="w-10 h-10 rounded-full bg-tertiary-container/40 flex items-center justify-center font-headline-md text-tertiary text-headline-sm font-bold">R</div>
<span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-tertiary ring-2 ring-surface"></span>
</div>
<div className="pr-2">
<div className="font-headline-sm text-headline-sm text-on-surface leading-tight">Riddhi</div>
<div className="font-label-sm text-label-sm text-tertiary">Balanced (3 Tasks)</div>
</div>
</div>
</div>

<div className="orbit-node absolute -translate-x-1/2 -translate-y-1/2 cursor-pointer transition-transform hover:scale-105" onclick="selectMember('om')" style={{"top":"50%","left":"88%"}}>
<div className="relative flex items-center gap-3 bg-secondary-container/40 backdrop-blur-xl px-3.5 py-2.5 rounded-full shadow-[0_8px_28px_rgba(138,34,25,0.4)] hover:bg-secondary-container/60 transition-all">
<span className="absolute -top-1 -right-1 flex h-3 w-3">
<span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-secondary opacity-75"></span>
<span className="relative inline-flex rounded-full h-3 w-3 bg-secondary"></span>
</span>
<div className="relative">
<div className="w-10 h-10 rounded-full bg-secondary/20 flex items-center justify-center font-headline-md text-secondary text-headline-sm font-bold">O</div>
<span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-secondary ring-2 ring-surface"></span>
</div>
<div className="pr-2">
<div className="font-headline-sm text-headline-sm text-on-surface leading-tight">Om</div>
<div className="font-label-sm text-label-sm text-secondary font-semibold">Overloaded (6T + 1 Blocker)</div>
</div>
</div>
</div>

<div className="orbit-node absolute -translate-x-1/2 -translate-y-1/2 cursor-pointer transition-transform hover:scale-105" onclick="selectMember('anushka')" style={{"top":"86%","left":"52%"}}>
<div className="flex items-center gap-3 bg-surface-container/90 backdrop-blur-xl px-3.5 py-2.5 rounded-full shadow-[0_8px_24px_rgba(0,0,0,0.5)] hover:bg-surface-container-high transition-all">
<div className="relative">
<div className="w-10 h-10 rounded-full bg-primary/20 flex items-center justify-center font-headline-md text-primary text-headline-sm font-bold">A</div>
<span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-primary ring-2 ring-surface"></span>
</div>
<div className="pr-2">
<div className="font-headline-sm text-headline-sm text-on-surface leading-tight">Anushka</div>
<div className="font-label-sm text-label-sm text-primary-fixed-dim">Available (2 Tasks)</div>
</div>
</div>
</div>

<div className="orbit-node absolute -translate-x-1/2 -translate-y-1/2 cursor-pointer transition-transform hover:scale-105" onclick="selectMember('rohan')" style={{"top":"50%","left":"12%"}}>
<div className="flex items-center gap-3 bg-surface-container/90 backdrop-blur-xl px-3.5 py-2.5 rounded-full shadow-[0_8px_24px_rgba(0,0,0,0.5)] hover:bg-surface-container-high transition-all">
<div className="relative">
<div className="w-10 h-10 rounded-full bg-tertiary/20 flex items-center justify-center font-headline-md text-tertiary-fixed text-headline-sm font-bold">R</div>
<span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-tertiary-fixed ring-2 ring-surface"></span>
</div>
<div className="pr-2">
<div className="font-headline-sm text-headline-sm text-on-surface leading-tight">Rohan</div>
<div className="font-label-sm text-label-sm text-on-surface-variant">Available (1 Task)</div>
</div>
</div>
</div>
</div>

<div className="lg:col-span-5 bg-surface-container/80 backdrop-blur-2xl rounded-lg p-space-md shadow-2xl relative">
<div className="transition-opacity duration-300" id="dossier-card">

<div className="flex items-start justify-between mb-4">
<div className="flex items-center gap-space-sm">
<div className="w-14 h-14 rounded-full bg-secondary-container flex items-center justify-center font-headline-md text-secondary text-headline-md" id="dossier-avatar">O</div>
<div>
<h3 className="font-headline-md text-headline-md text-on-surface" id="dossier-name">Om</h3>
<p className="font-label-md text-label-md text-on-surface-variant uppercase tracking-wider" id="dossier-role">Backend &amp; Cloud Architect</p>
</div>
</div>
<span className="px-3 py-1 rounded-full bg-secondary-container/60 text-secondary font-label-sm text-label-sm uppercase font-bold tracking-wider" id="dossier-status-badge">Overloaded</span>
</div>
<p className="font-body-md text-body-md text-on-surface-variant mb-space-md" id="dossier-summary">
              Handling PostgreSQL cluster migration, Auth0 token rotation, and 4 microservice containerizations. Current sprint threshold exceeded by 140%.
            </p>

<div className="mb-space-md space-y-2">
<div className="flex justify-between font-label-sm text-label-sm text-on-surface-variant uppercase">
<span>Skill Alignment</span>
<span id="dossier-skill-rating">High Specialization</span>
</div>
<div className="flex flex-wrap gap-2" id="dossier-tags">
<span className="px-2.5 py-1 rounded-full bg-surface-container-high text-on-surface font-label-sm text-label-sm">PostgreSQL</span>
<span className="px-2.5 py-1 rounded-full bg-surface-container-high text-on-surface font-label-sm text-label-sm">Kubernetes</span>
<span className="px-2.5 py-1 rounded-full bg-surface-container-high text-on-surface font-label-sm text-label-sm">gRPC</span>
<span className="px-2.5 py-1 rounded-full bg-surface-container-high text-on-surface font-label-sm text-label-sm">Redis Cache</span>
</div>
</div>

<div className="space-y-2 mb-space-md">
<div className="font-label-sm text-label-sm text-on-surface-variant uppercase tracking-wider">Active Commitments</div>
<div className="space-y-2" id="dossier-commitments">
<div className="p-2.5 rounded bg-surface-container-high/60 flex items-center justify-between text-body-sm font-body-sm">
<span className="truncate max-w-[220px]">Deploy API Gateway auth middleware</span>
<span className="text-secondary font-label-sm font-semibold">BLOCKER</span>
</div>
<div className="p-2.5 rounded bg-surface-container-high/60 flex items-center justify-between text-body-sm font-body-sm">
<span className="truncate max-w-[220px]">Write unit specs for DB transactions</span>
<span className="text-on-surface-variant font-label-sm">Queued</span>
</div>
</div>
</div>

<div className="p-3 rounded-lg bg-surface-container-lowest/80 flex items-center justify-between text-body-sm">
<div className="flex items-center gap-2">
<span className="material-symbols-outlined text-primary text-[18px]">terminal</span>
<span className="font-label-sm text-label-sm text-on-surface-variant font-mono" id="dossier-commit">commit #7d2a9f (18m ago)</span>
</div>
<span className="font-label-sm text-label-sm text-tertiary">6 Active PRs</span>
</div>
</div>
</div>
</div>
</section>

<section className="w-full rounded-lg bg-surface-container-low p-space-md lg:p-space-lg shadow-xl relative overflow-hidden">
<div className="flex flex-col md:flex-row md:items-end justify-between gap-space-sm mb-space-lg">
<div>
<div className="flex items-center gap-2 mb-1">
<span className="material-symbols-outlined text-secondary text-[20px]">scale</span>
<span className="font-label-sm text-label-sm uppercase tracking-widest text-secondary font-bold">Dynamic Torque Physics</span>
</div>
<h2 className="font-headline-lg text-headline-lg text-on-surface tracking-tight">Workload Equilibrium Scale</h2>
</div>
<div className="flex items-center gap-space-sm">
<div className="px-4 py-2 rounded-full bg-secondary-container/40 text-on-secondary-container flex items-center gap-2 font-label-md text-label-md font-bold">
<span className="material-symbols-outlined text-[18px]">south_west</span>
<span id="tilt-score-label">-38% Asymmetric Tilt</span>
</div>
</div>
</div>

<div className="relative w-full max-w-4xl mx-auto py-12 px-4 flex flex-col items-center">

<div className="w-8 h-8 rounded-full bg-primary flex items-center justify-center z-20 shadow-[0_0_24px_rgba(208,188,255,0.6)]">
<div className="w-3 h-3 rounded-full bg-on-primary"></div>
</div>
<div className="w-0.5 h-16 bg-gradient-to-b from-primary to-surface-container-highest z-10 -mt-1"></div>
<div className="w-24 h-4 rounded-full bg-surface-container-highest -mt-1 shadow-md"></div>

<div className="absolute top-16 w-full max-w-2xl h-3 rounded-full bg-gradient-to-r from-secondary-container via-surface-container-highest to-primary-container transition-transform duration-700 ease-out shadow-lg" id="balance-beam" style={{"transform":"rotate(8deg)"}}>

<div className="absolute left-4 top-1 flex flex-col items-center">
<div className="w-0.5 h-20 bg-secondary/50"></div>
<div className="w-48 p-4 rounded-xl bg-surface-container-high shadow-2xl flex flex-col items-center text-center -mt-1">
<span className="px-2.5 py-0.5 rounded-full bg-secondary-container text-secondary font-label-sm text-label-sm font-bold uppercase mb-2">OVERLOADED</span>
<span className="font-headline-sm text-headline-sm text-on-surface">Om (Backend)</span>
<p className="font-label-sm text-label-sm text-secondary font-semibold mt-1">6 Tasks · 1 Blocker</p>
<div className="w-full bg-surface-container-lowest h-2 rounded-full overflow-hidden mt-3">
<div className="bg-secondary h-full rounded-full w-[92%]"></div>
</div>
</div>
</div>

<div className="absolute right-4 top-1 flex flex-col items-center">
<div className="w-0.5 h-20 bg-primary/50"></div>
<div className="w-48 p-4 rounded-xl bg-surface-container-high shadow-2xl flex flex-col items-center text-center -mt-1">
<span className="px-2.5 py-0.5 rounded-full bg-primary-container/30 text-primary-fixed font-label-sm text-label-sm font-bold uppercase mb-2">AVAILABLE</span>
<span className="font-headline-sm text-headline-sm text-on-surface">Anushka &amp; Rohan</span>
<p className="font-label-sm text-label-sm text-primary-fixed-dim mt-1">3 Combined Tasks</p>
<div className="w-full bg-surface-container-lowest h-2 rounded-full overflow-hidden mt-3">
<div className="bg-primary h-full rounded-full w-[35%]"></div>
</div>
</div>
</div>
</div>
</div>

<div className="mt-28 lg:mt-32 max-w-3xl mx-auto rounded-lg bg-surface-container p-space-md shadow-2xl flex flex-col sm:flex-row items-center justify-between gap-space-md">
<div className="flex items-start gap-space-sm">
<div className="w-10 h-10 rounded-full bg-tertiary-container/30 text-tertiary flex items-center justify-center shrink-0">
<span className="material-symbols-outlined text-[20px]">auto_fix_high</span>
</div>
<div>
<div className="font-label-sm text-label-sm uppercase tracking-wider text-tertiary font-bold">Smart Redistribution Node</div>
<p className="font-body-md text-body-md text-on-surface mt-0.5" id="recommendation-text">
              Move 2 backend test tasks from <strong className="text-secondary font-semibold">Om</strong> to <strong className="text-primary font-semibold">Anushka</strong> → Restores equilibrium to <strong className="text-tertiary">96%</strong>.
            </p>
</div>
</div>

<button className="shrink-0 px-6 py-3 rounded-full bg-primary text-on-primary font-label-md text-label-md uppercase tracking-wider font-bold shadow-[0_4px_0_0_#6D28D9,0_8px_24px_rgba(160,120,255,0.4)] active:translate-y-1 active:shadow-[0_1px_0_0_#6D28D9] hover:-translate-y-0.5 transition-all" id="balance-btn" onclick="executeBalancing()" type="button">
          Balance Team
        </button>
</div>
</section>

<section className="w-full rounded-lg bg-surface-container-low p-space-md lg:p-space-lg shadow-xl relative overflow-hidden mb-8">
<div className="flex flex-col md:flex-row md:items-end justify-between gap-space-sm mb-space-lg">
<div>
<div className="flex items-center gap-2 mb-1">
<span className="material-symbols-outlined text-primary text-[20px]">strikethrough_s</span>
<span className="font-label-sm text-label-sm uppercase tracking-widest text-primary font-bold">Multi-Dimensional Contribution Stream</span>
</div>
<h2 className="font-headline-lg text-headline-lg text-on-surface tracking-tight">Project DNA Spectrum</h2>
</div>
<div className="flex items-center gap-4 text-on-surface-variant font-label-sm text-label-sm">
<div className="flex items-center gap-1.5"><span className="w-2.5 h-2.5 rounded-full bg-primary"></span> Code Commits</div>
<div className="flex items-center gap-1.5"><span className="w-2.5 h-2.5 rounded-full bg-tertiary"></span> Design Reviews</div>
<div className="flex items-center gap-1.5"><span className="w-2.5 h-2.5 rounded-full bg-secondary"></span> Task Completion</div>
</div>
</div>

<div className="w-full bg-surface-container-lowest/90 rounded-lg p-6 shadow-inner relative overflow-hidden">
<svg className="w-full h-56" fill="none" preserveaspectratio="none" viewbox="0 0 1000 240">
<defs>
<lineargradient id="dnaGrad1" x1="0%" x2="100%" y1="0%" y2="0%">
<stop offset="0%" stop-color="#a078ff" stop-opacity="0.8"></stop>
<stop offset="50%" stop-color="#d0bcff" stop-opacity="0.9"></stop>
<stop offset="100%" stop-color="#f1c048" stop-opacity="0.8"></stop>
</lineargradient>
<lineargradient id="dnaGrad2" x1="0%" x2="100%" y1="0%" y2="0%">
<stop offset="0%" stop-color="#f1c048" stop-opacity="0.7"></stop>
<stop offset="50%" stop-color="#ffb4ab" stop-opacity="0.8"></stop>
<stop offset="100%" stop-color="#d0bcff" stop-opacity="0.9"></stop>
</lineargradient>
<lineargradient id="dnaGrad3" x1="0%" x2="100%" y1="0%" y2="0%">
<stop offset="0%" stop-color="#ff9f91" stop-opacity="0.6"></stop>
<stop offset="60%" stop-color="#a078ff" stop-opacity="0.8"></stop>
<stop offset="100%" stop-color="#f1c048" stop-opacity="0.9"></stop>
</lineargradient>
</defs>

<line className="text-surface-container" stroke="currentColor" stroke-dasharray="4 4" x1="50" x2="50" y1="20" y2="220"></line>
<line className="text-surface-container" stroke="currentColor" stroke-dasharray="4 4" x1="275" x2="275" y1="20" y2="220"></line>
<line className="text-surface-container" stroke="currentColor" stroke-dasharray="4 4" x1="500" x2="500" y1="20" y2="220"></line>
<line className="text-surface-container" stroke="currentColor" stroke-dasharray="4 4" x1="725" x2="725" y1="20" y2="220"></line>
<line className="text-surface-container" stroke="currentColor" stroke-dasharray="4 4" x1="950" x2="950" y1="20" y2="220"></line>

<path className="opacity-90" d="M 50 160 C 180 60, 240 200, 380 120 C 520 40, 620 180, 750 90 C 850 30, 920 130, 950 110" fill="none" stroke="url(#dnaGrad1)" stroke-linecap="round" stroke-width="4"></path>

<path className="opacity-80" d="M 50 80 C 160 190, 260 50, 420 170 C 560 220, 680 60, 800 150 C 870 190, 920 70, 950 85" fill="none" stroke="url(#dnaGrad2)" stroke-linecap="round" stroke-width="3"></path>

<path className="opacity-75" d="M 50 120 C 150 110, 290 170, 450 100 C 600 30, 710 160, 840 80 C 890 60, 930 110, 950 130" fill="none" stroke="url(#dnaGrad3)" stroke-dasharray="6 3" stroke-linecap="round" stroke-width="2.5"></path>

<circle className="drop-shadow-[0_0_8px_#f1c048]" cx="275" cy="98" fill="#f1c048" r="6"></circle>

<circle className="drop-shadow-[0_0_8px_#ffb4a9]" cx="500" cy="190" fill="#ffb4a9" r="7"></circle>

<circle className="drop-shadow-[0_0_8px_#d0bcff]" cx="725" cy="115" fill="#d0bcff" r="6"></circle>

<circle className="drop-shadow-[0_0_8px_#f1c048]" cx="880" cy="140" fill="#f1c048" r="5"></circle>
</svg>

<div className="grid grid-cols-4 gap-2 pt-4">
<div className="text-left">
<span className="font-label-sm text-label-sm text-on-surface-variant block uppercase">Sprint 01: Concept</span>
<span className="font-headline-sm text-headline-sm text-on-surface">100% Synced</span>
</div>
<div className="text-left">
<span className="font-label-sm text-label-sm text-on-surface-variant block uppercase">Sprint 02: Prototype</span>
<span className="font-headline-sm text-headline-sm text-tertiary">Design Lead</span>
</div>
<div className="text-left">
<span className="font-label-sm text-label-sm text-on-surface-variant block uppercase">Sprint 03: Architecture</span>
<span className="font-headline-sm text-headline-sm text-secondary">Peak Load</span>
</div>
<div className="text-left">
<span className="font-label-sm text-label-sm text-on-surface-variant block uppercase">Sprint 04: Launch Prep</span>
<span className="font-headline-sm text-headline-sm text-primary">Convergence</span>
</div>
</div>
</div>

<div className="grid grid-cols-1 md:grid-cols-3 gap-space-md mt-space-md">
<div className="p-space-md rounded-lg bg-surface-container flex items-start gap-3">
<div className="w-8 h-8 rounded-full bg-primary/20 text-primary flex items-center justify-center shrink-0">
<span className="material-symbols-outlined text-[18px]">verified</span>
</div>
<div>
<div className="font-label-sm text-label-sm uppercase text-primary font-bold">Collaborative Synergy</div>
<div className="font-headline-sm text-headline-sm text-on-surface mt-0.5">89% Cross-Pairing</div>
<p className="font-body-sm text-body-sm text-on-surface-variant mt-1">Design-to-code feedback loop avg: 42 minutes.</p>
</div>
</div>
<div className="p-space-md rounded-lg bg-surface-container flex items-start gap-3">
<div className="w-8 h-8 rounded-full bg-tertiary/20 text-tertiary flex items-center justify-center shrink-0">
<span className="material-symbols-outlined text-[18px]">rocket_launch</span>
</div>
<div>
<div className="font-label-sm text-label-sm uppercase text-tertiary font-bold">Presentation Readiness</div>
<div className="font-headline-sm text-headline-sm text-on-surface mt-0.5">Stage 3 of 4</div>
<p className="font-body-sm text-body-sm text-on-surface-variant mt-1">Slide deck generated, prototype demo sandbox ready.</p>
</div>
</div>
<div className="p-space-md rounded-lg bg-surface-container flex items-start gap-3">
<div className="w-8 h-8 rounded-full bg-secondary-container/40 text-on-secondary-container flex items-center justify-center shrink-0">
<span className="material-symbols-outlined text-[18px]">psychology</span>
</div>
<div>
<div className="font-label-sm text-label-sm uppercase text-secondary font-bold">Burnout Resistance</div>
<div className="font-headline-sm text-headline-sm text-on-surface mt-0.5">Optimal After Shift</div>
<p className="font-body-sm text-body-sm text-on-surface-variant mt-1">Capacity reserves available across Rohan &amp; Anushka.</p>
</div>
</div>
</div>
</section>
</div>
<script>
    const teamData = {
      om: {
        name: "Om",
        role: "Backend & Cloud Architect",
        status: "Overloaded",
        statusClass: "bg-secondary-container/60 text-secondary",
        avatarClass: "bg-secondary-container text-secondary",
        summary: "Handling PostgreSQL cluster migration, Auth0 token rotation, and 4 microservice containerizations. Current sprint threshold exceeded by 140%.",
        skill: "High Specialization",
        tags: ["PostgreSQL", "Kubernetes", "gRPC", "Redis Cache"],
        commitments: [
          { text: "Deploy API Gateway auth middleware", tag: "BLOCKER", tagClass: "text-secondary" },
          { text: "Write unit specs for DB transactions", tag: "Queued", tagClass: "text-on-surface-variant" },
          { text: "Optimize Docker layer cache in CI", tag: "In Progress", tagClass: "text-primary" }
        ],
        commit: "commit #7d2a9f (18m ago)",
        prs: "6 Active PRs"
      },
      riddhi: {
        name: "Riddhi",
        role: "Project Lead & UI/UX Director",
        status: "Balanced",
        statusClass: "bg-tertiary-container/40 text-tertiary",
        avatarClass: "bg-tertiary-container text-tertiary",
        summary: "Coordinating design tokens across mobile and web app frames. Leading creative syncs and validating interactive physics components.",
        skill: "Design & Systems",
        tags: ["Design Systems", "Figma Variables", "Motion Physics", "Prototyping"],
        commitments: [
          { text: "Finalize high-fidelity interactive prototype", tag: "Review", tagClass: "text-tertiary" },
          { text: "Sprint 4 presentation slide deck", tag: "In Progress", tagClass: "text-primary" }
        ],
        commit: "figma #synced-v2.1 (42m ago)",
        prs: "2 Active Reviews"
      },
      anushka: {
        name: "Anushka",
        role: "Full Stack & Systems Engineer",
        status: "Available",
        statusClass: "bg-primary-container/30 text-primary-fixed",
        avatarClass: "bg-primary/20 text-primary",
        summary: "Completed responsive Shell integration ahead of schedule. Has 18h available sprint bandwidth for distributed services and testing pipelines.",
        skill: "Full-Stack Velocity",
        tags: ["Next.js", "TypeScript", "Tailwind CSS", "Jest / Vitest"],
        commitments: [
          { text: "App Shell layout accessibility audit", tag: "Completed", tagClass: "text-tertiary" },
          { text: "Tailwind variable configuration verification", tag: "Active", tagClass: "text-primary" }
        ],
        commit: "commit #4c11b0 (1h ago)",
        prs: "1 Active PR"
      },
      rohan: {
        name: "Rohan",
        role: "Documentation & QA Specialist",
        status: "Available",
        statusClass: "bg-surface-container-highest text-on-surface-variant",
        avatarClass: "bg-tertiary/20 text-tertiary-fixed",
        summary: "Refining API documentation and setting up Cypress cross-browser regression suites. Highly available for supplementary task offloading.",
        skill: "Quality Assurance",
        tags: ["Cypress", "Markdown API Docs", "End-to-End Testing", "Release Notes"],
        commitments: [
          { text: "API Contract documentation drafting", tag: "In Progress", tagClass: "text-primary" }
        ],
        commit: "commit #2e88a3 (3h ago)",
        prs: "All Clear"
      }
    };

    function selectMember(id) {
      const data = teamData[id];
      if (!data) return;

      const card = document.getElementById('dossier-card');
      card.style.opacity = '0';

      setTimeout(() => {
        document.getElementById('dossier-name').textContent = data.name;
        document.getElementById('dossier-role').textContent = data.role;
        
        const badge = document.getElementById('dossier-status-badge');
        badge.textContent = data.status;
        badge.className = `px-3 py-1 rounded-full font-label-sm text-label-sm uppercase font-bold tracking-wider ${data.statusClass}`;
        
        const avatar = document.getElementById('dossier-avatar');
        avatar.textContent = data.name.charAt(0);
        avatar.className = `w-14 h-14 rounded-full flex items-center justify-center font-headline-md text-headline-md ${data.avatarClass}`;

        document.getElementById('dossier-summary').textContent = data.summary;
        document.getElementById('dossier-skill-rating').textContent = data.skill;
        
        const tagsContainer = document.getElementById('dossier-tags');
        tagsContainer.innerHTML = data.tags.map(t => `<span className="px-2.5 py-1 rounded-full bg-surface-container-high text-on-surface font-label-sm text-label-sm">${t}</span>`).join('');

        const commitmentsContainer = document.getElementById('dossier-commitments');
        commitmentsContainer.innerHTML = data.commitments.map(c => `
          <div className="p-2.5 rounded bg-surface-container-high/60 flex items-center justify-between text-body-sm font-body-sm">
            <span className="truncate max-w-[220px]">${c.text}</span>
            <span className="${c.tagClass} font-label-sm font-semibold">${c.tag}</span>
          </div>
        `).join('');

        document.getElementById('dossier-commit').textContent = data.commit;
        card.style.opacity = '1';
      }, 150);
    }

    let isBalanced = false;
    function executeBalancing() {
      const beam = document.getElementById('balance-beam');
      const tiltLabel = document.getElementById('tilt-score-label');
      const recText = document.getElementById('recommendation-text');
      const btn = document.getElementById('balance-btn');

      if (!isBalanced) {
        beam.style.transform = 'rotate(0deg)';
        tiltLabel.textContent = "Equilibrium Stabilized (96%)";
        tiltLabel.parentElement.className = "px-4 py-2 rounded-full bg-primary-container/30 text-primary-fixed flex items-center gap-2 font-label-md text-label-md font-bold";
        recText.innerHTML = "Equilibrium restored: 2 tasks redistributed to Anushka. Om's stress index reduced to baseline.";
        btn.textContent = "Revert Load";
        btn.className = "shrink-0 px-6 py-3 rounded-full bg-surface-container-high text-on-surface font-label-md text-label-md uppercase tracking-wider font-bold shadow-md hover:bg-surface-container-highest transition-all";
        isBalanced = true;
      } else {
        beam.style.transform = 'rotate(8deg)';
        tiltLabel.textContent = "-38% Asymmetric Tilt";
        tiltLabel.parentElement.className = "px-4 py-2 rounded-full bg-secondary-container/40 text-on-secondary-container flex items-center gap-2 font-label-md text-label-md font-bold";
        recText.innerHTML = "Move 2 backend test tasks from <strong className='text-secondary font-semibold'>Om</strong> to <strong className='text-primary font-semibold'>Anushka</strong> &rarr; Restores equilibrium to <strong className='text-tertiary'>96%</strong>.";
        btn.textContent = "Balance Team";
        btn.className = "shrink-0 px-6 py-3 rounded-full bg-primary text-on-primary font-label-md text-label-md uppercase tracking-wider font-bold shadow-[0_4px_0_0_#6D28D9,0_8px_24px_rgba(160,120,255,0.4)] active:translate-y-1 active:shadow-[0_1px_0_0_#6D28D9] hover:-translate-y-0.5 transition-all";
        isBalanced = false;
      }
    }
  </script>
</div></main><aside className="fixed bottom-6 left-0 right-0 z-40 px-gutter-mobile lg:px-margin pointer-events-none"><div className="max-w-4xl mx-auto bg-surface-container-high/90 backdrop-blur-2xl rounded-full p-2 pl-4 pr-3 flex items-center justify-between gap-space-md shadow-[0_12px_36px_rgba(0,0,0,0.6)] pointer-events-auto"><div className="flex items-center gap-space-sm"><a className="flex items-center gap-2 px-space-md py-space-xs rounded-full bg-secondary-container hover:bg-secondary text-on-secondary hover:text-on-secondary transition-all shadow-[0_4px_12px_rgba(138,34,25,0.4)]" data-path="emergency-sos" href="#"><span className="material-symbols-outlined text-[16px]">warning</span><span className="font-label-sm text-label-sm tracking-wider uppercase">SOS Mode</span></a><div className="hidden sm:flex items-center gap-2 pl-space-xs"><span className="font-label-sm text-label-sm text-on-surface-variant tracking-wider uppercase">Launch Readiness</span><span className="font-label-md text-label-md text-tertiary font-bold">87%</span><div className="w-16 h-1.5 bg-surface-container-lowest rounded-full overflow-hidden"><div className="h-full bg-tertiary rounded-full w-[87%]"></div></div></div></div><div className="flex items-center gap-space-xs flex-1 max-w-sm justify-end"><div className="relative w-full max-w-xs"><input className="w-full bg-surface-container-lowest/80 text-on-surface placeholder:text-outline text-body-sm font-body-sm rounded-full py-1.5 pl-3 pr-8 focus:outline-none focus:ring-1 focus:ring-primary" placeholder="Smart Assign command (/task @lead)..." type="text"/><button className="absolute right-1.5 top-1/2 -translate-y-1/2 text-on-surface-variant hover:text-primary transition-colors" type="button"><span className="material-symbols-outlined text-[18px]">arrow_forward</span></button></div></div></div></aside><footer className="w-full bg-surface-container-lowest py-space-lg mb-20"><div className="max-w-7xl mx-auto px-gutter-mobile lg:px-margin flex flex-col md:flex-row items-center justify-between gap-space-sm text-on-surface-variant font-label-sm text-label-sm tracking-wider uppercase"><p>PROJECTMATE © 2025 Creative Project Command Center</p><div className="flex items-center gap-space-md"><span className="hover:text-on-surface transition-colors cursor-pointer">Documentation</span><span className="hover:text-on-surface transition-colors cursor-pointer">Telemetry</span><span className="hover:text-on-surface transition-colors cursor-pointer">Studio Node v2.4</span></div></div></footer>
    </>
  );
}
