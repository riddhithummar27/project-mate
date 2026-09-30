
import React from 'react';

export default function Page() {
  return (
    <>
      <header className="fixed top-0 left-0 right-0 z-50 px-gutter-mobile lg:px-margin pt-space-sm"><div className="h-20 w-full max-w-7xl mx-auto flex items-center justify-between gap-space-sm"><div className="flex items-center gap-space-sm shrink-0"><img alt="ProjectMate Emblem" className="h-8 w-auto object-contain" src="https://lh3.googleusercontent.com/aida/AEtjO1WR7L2-u7mjNh8k0o7Tivl3NXnjQSHm0cSn_R3mlkAWY_eqT5XJmm_4WC7dwcdR0kY6WU-ueXAPxeX7U-hUb59vRJxhFGX_R_7cQ3sxVTU1dbBZ7ZvLgc7WROohwtyCvoJKttx8lRahgvZ05tMfodgBx027JmQD8MFZ092YUhjvX5isnNmhTbbs-HIXGKB1NCVHdospV_IzoJrGbeZIX9q5m_q_oOrzta_7zZyHIv6RVtP0h5bGmKmNyrkE"/><span className="font-headline-md text-headline-md tracking-tight uppercase text-on-surface select-none">PROJECTMATE</span></div><div className="hidden xl:flex items-center bg-surface-container/70 backdrop-blur-2xl rounded-full p-space-xs shadow-[0_4px_24px_rgba(0,0,0,0.4)]"><nav className="flex items-center gap-1" data-active-classes="bg-primary-container text-on-primary-container rounded-full"><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="overview" href="#">Overview</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="command-hub" href="#">Command Hub</a><a aria-current="page" className="px-space-md py-space-xs font-label-md transition-all bg-primary-container text-on-primary-container rounded-full" data-path="task-constellation" href="#">Task Constellation</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="team-orbit" href="#">Team Orbit</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="journey" href="#">Journey</a><a className="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="emergency-sos" href="#">Emergency SOS</a></nav></div><div className="flex items-center gap-space-xs shrink-0"><button className="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high rounded-full transition-all text-on-surface-variant hover:text-on-surface shadow-[0_2px_8px_rgba(0,0,0,0.25)]" type="button"><span className="material-symbols-outlined text-[18px]">search</span><span className="hidden sm:inline font-label-sm text-label-sm tracking-wider uppercase">Quick Search</span><kbd className="hidden md:inline px-1.5 py-0.5 rounded bg-surface-container-highest text-on-surface text-[10px] font-label-sm">⌘K</kbd></button><div className="flex items-center gap-2 px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl rounded-full shadow-[0_2px_8px_rgba(0,0,0,0.25)]"><span className="relative flex h-2 w-2"><span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-tertiary opacity-75"></span><span className="relative inline-flex rounded-full h-2 w-2 bg-tertiary"></span></span><span className="font-label-sm text-label-sm tracking-wider uppercase text-on-surface-variant">82% Healthy</span></div><div className="w-8 h-8 rounded-full bg-primary flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(208,188,255,0.35)]"><span className="material-symbols-outlined text-on-primary text-[18px]">person</span></div></div></div></header><main className="w-full pt-20 pb-32 bg-surface"><div className="flex flex-col w-full">
<div className="relative w-full px-gutter-mobile lg:px-margin max-w-7xl mx-auto flex flex-col gap-space-lg">

<section className="flex flex-col lg:flex-row lg:items-center justify-between gap-space-md pt-2">
<div className="flex flex-col gap-1">
<div className="flex items-center gap-space-xs">
<span className="inline-block w-2.5 h-2.5 rounded-full bg-primary animate-ping"></span>
<span className="font-label-sm text-label-sm text-primary tracking-widest uppercase">Telemetry Sphere // Constellation v4.9</span>
<span className="text-outline text-xs">/</span>
<span className="font-label-sm text-label-sm text-on-surface-variant">Cluster Orbit: Synapse-Gamma</span>
</div>
<h1 className="font-headline-lg text-headline-lg text-on-surface tracking-tight">Interactive Task Constellation</h1>
</div>

<div className="flex flex-wrap items-center gap-space-xs bg-surface-container-low/90 backdrop-blur-xl p-1.5 rounded-full shadow-lg">
<button className="filter-pill active-pill px-space-md py-1.5 rounded-full font-label-md text-label-md transition-all duration-300 bg-primary-container text-on-primary-container shadow-md" id="btn-filter-all" onclick="filterConstellation('all')">
          All Nodes <span className="ml-1 opacity-70">18</span>
</button>
<button className="filter-pill px-space-md py-1.5 rounded-full font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" id="btn-filter-critical" onclick="filterConstellation('critical')">
          Critical Path <span className="ml-1 px-1.5 py-0.5 rounded-full bg-secondary-container/60 text-secondary text-[10px]">5</span>
</button>
<button className="filter-pill px-space-md py-1.5 rounded-full font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" id="btn-filter-mytasks" onclick="filterConstellation('mytasks')">
          My Orbit <span className="ml-1 opacity-70">4</span>
</button>
<button className="filter-pill px-space-md py-1.5 rounded-full font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" id="btn-filter-blocked" onclick="filterConstellation('blocked')">
          Blocked Constellations <span className="ml-1 w-2 h-2 rounded-full inline-block bg-error"></span>
</button>
</div>

<div className="flex items-center gap-space-sm self-start lg:self-auto">
<button className="relative group px-space-lg py-2.5 rounded-full bg-primary-container text-on-primary-container font-label-md text-label-md font-bold tracking-wider uppercase shadow-[0_4px_0_0_#6d3bd7,0_8px_24px_rgba(160,120,255,0.4)] active:translate-y-[3px] active:shadow-[0_1px_0_0_#6d3bd7,0_4px_12px_rgba(160,120,255,0.3)] transition-all flex items-center gap-2" onclick="triggerQuickPulse()">
<span className="material-symbols-outlined text-[18px]">add_circle</span>
<span>+ Create Celestial Node</span>
</button>
</div>
</section>

<div className="grid grid-cols-1 lg:grid-cols-12 gap-space-md relative min-h-[660px]">

<div className="lg:col-span-8 relative rounded-lg bg-surface-container-lowest overflow-hidden shadow-2xl flex flex-col justify-between p-space-md min-h-[580px] lg:min-h-[660px]">

<div className="absolute inset-0 pointer-events-none opacity-40 bg-[radial-gradient(circle_at_20%_25%,#a078ff_0%,transparent_45%),radial-gradient(circle_at_75%_65%,#f1c048_0%,transparent_40%),radial-gradient(circle_at_40%_80%,#ff9f91_0%,transparent_35%)] blur-3xl"></div>

<svg className="absolute inset-0 w-full h-full opacity-30 pointer-events-none" xmlns="http://www.w3.org/2000/svg">
<defs>
<radialgradient cx="50%" cy="50%" id="star-glow" r="50%">
<stop offset="0%" stop-color="#ffffff" stop-opacity="0.9"></stop>
<stop offset="100%" stop-color="#d0bcff" stop-opacity="0"></stop>
</radialgradient>
</defs>
<circle cx="12%" cy="18%" fill="#fff" opacity="0.6" r="1.5"></circle>
<circle cx="28%" cy="12%" fill="#fff" opacity="0.4" r="1"></circle>
<circle cx="82%" cy="22%" fill="url(#star-glow)" r="2"></circle>
<circle cx="70%" cy="40%" fill="#fff" opacity="0.5" r="1"></circle>
<circle cx="15%" cy="75%" fill="#fff" opacity="0.3" r="1.5"></circle>
<circle cx="88%" cy="85%" fill="url(#star-glow)" r="1.5"></circle>
<circle cx="48%" cy="92%" fill="#fff" opacity="0.7" r="1"></circle>
<circle cx="92%" cy="60%" fill="#fff" opacity="0.6" r="2"></circle>
<circle cx="34%" cy="46%" fill="#fff" opacity="0.4" r="0.8"></circle>
</svg>

<svg className="absolute inset-0 w-full h-full pointer-events-none z-10" preserveaspectratio="none" viewbox="0 0 800 600">
<defs>
<lineargradient id="orbit-grad-db-be" x1="0%" x2="100%" y1="0%" y2="0%">
<stop offset="0%" stop-color="#4ade80" stop-opacity="0.8"></stop>
<stop offset="100%" stop-color="#d0bcff" stop-opacity="0.8"></stop>
</lineargradient>
<lineargradient id="orbit-grad-be-fe" x1="0%" x2="100%" y1="0%" y2="100%">
<stop offset="0%" stop-color="#d0bcff" stop-opacity="0.8"></stop>
<stop offset="100%" stop-color="#a078ff" stop-opacity="1"></stop>
</lineargradient>
<lineargradient id="orbit-grad-fe-test" x1="0%" x2="100%" y1="0%" y2="0%">
<stop offset="0%" stop-color="#a078ff" stop-opacity="1"></stop>
<stop offset="100%" stop-color="#f1c048" stop-opacity="0.9"></stop>
</lineargradient>
<lineargradient id="orbit-grad-test-dep" x1="0%" x2="100%" y1="0%" y2="0%">
<stop offset="0%" stop-color="#f1c048" stop-opacity="0.8"></stop>
<stop offset="100%" stop-color="#ffb4a9" stop-opacity="0.7"></stop>
</lineargradient>
<lineargradient id="orbit-grad-sec-fe" x1="0%" x2="100%" y1="100%" y2="0%">
<stop offset="0%" stop-color="#ff9f91" stop-opacity="0.9"></stop>
<stop offset="100%" stop-color="#a078ff" stop-opacity="0.7"></stop>
</lineargradient>
<filter height="140%" id="laser-glow" width="140%" x="-20%" y="-20%">
<fegaussianblur result="blur" stddeviation="3"></fegaussianblur>
<femerge>
<femergenode in="blur"></femergenode>
<femergenode in="SourceGraphic"></femergenode>
</femerge>
</filter>
</defs>

<path className="transition-all duration-500" d="M 120 420 C 180 340, 210 240, 270 200" fill="none" id="path-db-be" stroke="url(#orbit-grad-db-be)" stroke-dasharray="6,4" stroke-width="3"></path>
<path className="transition-all duration-500 animate-pulse" d="M 270 200 C 340 180, 390 280, 450 310" fill="none" filter="url(#laser-glow)" id="path-be-fe" stroke="url(#orbit-grad-be-fe)" stroke-width="4"></path>
<path d="M 240 500 C 330 510, 390 410, 450 310" fill="none" id="path-sec-fe" opacity="0.7" stroke="url(#orbit-grad-sec-fe)" stroke-dasharray="4,4" stroke-width="2.5"></path>
<path d="M 450 310 C 530 330, 560 210, 620 220" fill="none" id="path-fe-test" stroke="url(#orbit-grad-fe-test)" stroke-dasharray="6,3" stroke-width="3"></path>
<path d="M 620 220 C 680 230, 710 340, 730 400" fill="none" id="path-test-dep" opacity="0.7" stroke="url(#orbit-grad-test-dep)" stroke-dasharray="3,3" stroke-width="2"></path>

<circle className="animate-ping" cx="450" cy="310" fill="none" opacity="0.3" r="54" stroke="#a078ff" stroke-width="1" style={{"animationDuration":"3.5s"}}></circle>
<circle cx="450" cy="310" fill="none" opacity="0.25" r="76" stroke="#a078ff" stroke-dasharray="5,6" stroke-width="0.5"></circle>
</svg>

<div className="relative z-20 flex items-center justify-between pointer-events-none">
<div className="flex items-center gap-2 pointer-events-auto bg-surface-container-high/70 backdrop-blur-md px-space-md py-1 rounded-full">
<span className="material-symbols-outlined text-[16px] text-tertiary">hub</span>
<span className="font-label-sm text-label-sm text-on-surface">Vector Velocity: <strong className="text-tertiary">2.8 SP/day</strong></span>
<span className="text-outline text-xs">•</span>
<span className="font-label-sm text-label-sm text-on-surface-variant">Concurrence: 6 Streams</span>
</div>
<div className="flex items-center gap-space-xs pointer-events-auto">
<button className="w-8 h-8 rounded-full bg-surface-container-high/80 hover:bg-surface-container flex items-center justify-center text-on-surface-variant hover:text-on-surface transition-all" onclick="toggleCanvasGrid(this)" title="Toggle Celestial Coords">
<span className="material-symbols-outlined text-[16px]">grid_4x4</span>
</button>
<button className="w-8 h-8 rounded-full bg-surface-container-high/80 hover:bg-surface-container flex items-center justify-center text-on-surface-variant hover:text-on-surface transition-all" onclick="recenterGraph()" title="Recenter Focal Node">
<span className="material-symbols-outlined text-[16px]">filter_center_focus</span>
</button>
<button className="w-8 h-8 rounded-full bg-surface-container-high/80 hover:bg-surface-container flex items-center justify-center text-on-surface-variant hover:text-on-surface transition-all" onclick="zoomCanvas(1)">
<span className="material-symbols-outlined text-[16px]">zoom_in</span>
</button>
</div>
</div>

<div className="absolute inset-0 z-20 pointer-events-none" id="galaxy-nodes-container">

<div className="task-node pointer-events-auto absolute -translate-x-1/2 -translate-y-1/2 group cursor-pointer" onclick="selectNode('database')" style={{"left":"14%","top":"68%"}}>
<div className="relative flex items-center justify-center">
<div className="w-14 h-14 rounded-full bg-[#1b3d2b] flex items-center justify-center shadow-[0_0_24px_rgba(74,222,128,0.5)] transition-transform duration-300 group-hover:scale-125">
<span className="material-symbols-outlined text-[22px] text-[#4ade80]">database</span>
</div>
<div className="absolute -bottom-8 whitespace-nowrap bg-surface-container-low/90 backdrop-blur-md px-2.5 py-1 rounded-full flex items-center gap-1.5">
<span className="w-1.5 h-1.5 rounded-full bg-[#4ade80]"></span>
<span className="font-label-sm text-label-sm text-on-surface">DB Schema v1.2</span>
<span className="font-label-sm text-[10px] text-on-surface-variant px-1 rounded bg-surface-container-high">3 SP</span>
</div>
</div>
</div>

<div className="task-node pointer-events-auto absolute -translate-x-1/2 -translate-y-1/2 group cursor-pointer" onclick="selectNode('backend')" style={{"left":"33%","top":"32%"}}>
<div className="relative flex items-center justify-center">
<div className="w-16 h-16 rounded-full bg-surface-container-high flex items-center justify-center shadow-[0_0_28px_rgba(208,188,255,0.4)] transition-transform duration-300 group-hover:scale-125">
<span className="material-symbols-outlined text-[24px] text-primary">terminal</span>
</div>
<div className="absolute -top-7 whitespace-nowrap bg-surface-container-low/90 backdrop-blur-md px-2.5 py-1 rounded-full flex items-center gap-1.5">
<span className="w-1.5 h-1.5 rounded-full bg-primary"></span>
<span className="font-label-sm text-label-sm text-on-surface">API Pipeline Gateway</span>
<span className="font-label-sm text-[10px] text-on-surface-variant px-1 rounded bg-surface-container-high">5 SP</span>
</div>
</div>
</div>

<div className="task-node pointer-events-auto absolute -translate-x-1/2 -translate-y-1/2 group cursor-pointer" onclick="selectNode('blocker_auth')" style={{"left":"29%","top":"82%"}}>
<div className="relative flex items-center justify-center">
<div className="w-11 h-11 rounded-full bg-secondary-container flex items-center justify-center shadow-[0_0_20px_rgba(255,159,145,0.6)] animate-pulse transition-transform duration-300 group-hover:scale-125">
<span className="material-symbols-outlined text-[18px] text-on-secondary-container">report</span>
</div>
<div className="absolute -bottom-7 whitespace-nowrap bg-secondary-container/90 text-on-secondary-container backdrop-blur-md px-2 py-0.5 rounded-full flex items-center gap-1">
<span className="font-label-sm text-[10px] font-bold">OAUTH SSO BLOCKER</span>
</div>
</div>
</div>

<div className="task-node pointer-events-auto absolute -translate-x-1/2 -translate-y-1/2 group cursor-pointer z-30" id="node-frontend-focal" onclick="selectNode('frontend')" style={{"left":"55%","top":"51%"}}>
<div className="relative flex items-center justify-center">

<div className="absolute -inset-4 rounded-full bg-primary-container/20 blur-md animate-pulse"></div>
<div className="w-24 h-24 rounded-full bg-primary-container flex flex-col items-center justify-center shadow-[0_0_48px_rgba(160,120,255,0.7)] ring-2 ring-primary transition-all duration-300 transform group-hover:scale-110">
<span className="material-symbols-outlined text-[34px] text-on-primary-container">dashboard_customize</span>
<span className="font-label-sm text-[11px] font-bold text-on-primary-container tracking-wider">FRONTEND</span>
</div>

<span className="absolute -top-2 -right-1 px-2 py-0.5 rounded-full bg-tertiary text-on-tertiary font-label-md text-label-md font-bold shadow-md">8 SP</span>

<div className="absolute -bottom-9 whitespace-nowrap bg-surface-container-high/95 backdrop-blur-lg px-3 py-1.5 rounded-full shadow-xl flex items-center gap-2">
<span className="relative flex h-2 w-2">
<span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-primary opacity-75"></span>
<span className="relative inline-flex rounded-full h-2 w-2 bg-primary"></span>
</span>
<span className="font-label-md text-label-md font-semibold text-on-surface">Core Student Dashboard UI</span>
<span className="text-xs text-primary font-bold">ACTIVE FOCUS</span>
</div>
</div>
</div>

<div className="task-node pointer-events-auto absolute -translate-x-1/2 -translate-y-1/2 group cursor-pointer" onclick="selectNode('testing')" style={{"left":"77%","top":"36%"}}>
<div className="relative flex items-center justify-center">
<div className="w-14 h-14 rounded-full bg-[#3e3009] flex items-center justify-center shadow-[0_0_24px_rgba(241,192,72,0.45)] transition-transform duration-300 group-hover:scale-125">
<span className="material-symbols-outlined text-[20px] text-tertiary">science</span>
</div>
<div className="absolute -top-7 whitespace-nowrap bg-surface-container-low/90 backdrop-blur-md px-2.5 py-1 rounded-full flex items-center gap-1.5">
<span className="w-1.5 h-1.5 rounded-full bg-tertiary"></span>
<span className="font-label-sm text-label-sm text-on-surface">Integration Testing</span>
<span className="font-label-sm text-[10px] text-on-surface-variant px-1 rounded bg-surface-container-high">3 SP</span>
</div>
</div>
</div>

<div className="task-node pointer-events-auto absolute -translate-x-1/2 -translate-y-1/2 group cursor-pointer opacity-75 hover:opacity-100" onclick="selectNode('deployment')" style={{"left":"90%","top":"66%"}}>
<div className="relative flex items-center justify-center">
<div className="w-12 h-12 rounded-full bg-surface-container-high flex items-center justify-center shadow-[0_0_16px_rgba(208,188,255,0.2)] transition-transform duration-300 group-hover:scale-125">
<span className="material-symbols-outlined text-[18px] text-outline">rocket_launch</span>
</div>
<div className="absolute -bottom-7 whitespace-nowrap bg-surface-container-low/90 backdrop-blur-md px-2.5 py-1 rounded-full flex items-center gap-1.5">
<span className="w-1.5 h-1.5 rounded-full bg-outline"></span>
<span className="font-label-sm text-label-sm text-on-surface-variant">Global Release</span>
<span className="font-label-sm text-[10px] text-outline px-1 rounded bg-surface-container-high">2 SP</span>
</div>
</div>
</div>
</div>

<div className="relative z-20 flex flex-wrap items-center gap-space-sm bg-surface-container-low/80 backdrop-blur-xl px-space-md py-2 rounded-full self-start">
<span className="font-label-sm text-[11px] uppercase tracking-wider text-outline">Status Spectrums:</span>
<div className="flex items-center gap-1.5">
<span className="w-2.5 h-2.5 rounded-full bg-primary-container shadow-[0_0_8px_#a078ff]"></span>
<span className="font-label-sm text-label-sm text-on-surface-variant">In Progress</span>
</div>
<div className="flex items-center gap-1.5">
<span className="w-2.5 h-2.5 rounded-full bg-[#4ade80] shadow-[0_0_8px_#4ade80]"></span>
<span className="font-label-sm text-label-sm text-on-surface-variant">Complete</span>
</div>
<div className="flex items-center gap-1.5">
<span className="w-2.5 h-2.5 rounded-full bg-tertiary shadow-[0_0_8px_#f1c048]"></span>
<span className="font-label-sm text-label-sm text-on-surface-variant">Review</span>
</div>
<div className="flex items-center gap-1.5">
<span className="w-2.5 h-2.5 rounded-full bg-secondary shadow-[0_0_8px_#ffb4a9]"></span>
<span className="font-label-sm text-label-sm text-on-surface-variant">Blocker</span>
</div>
</div>

<div className="absolute bottom-space-md right-space-md z-30 hidden sm:flex flex-col items-end gap-1.5">
<div className="bg-surface-container-high/90 backdrop-blur-2xl p-2.5 rounded-lg shadow-[0_8px_32px_rgba(0,0,0,0.7)] flex flex-col gap-2">
<div className="flex items-center justify-between text-outline">
<span className="font-label-sm text-[10px] tracking-widest uppercase">Radar Zoom Overview</span>
<span className="material-symbols-outlined text-[14px]">radar</span>
</div>

<div className="w-36 h-24 bg-surface-container-lowest rounded-md relative overflow-hidden flex items-center justify-center">

<div className="absolute inset-0 bg-[radial-gradient(circle_at_center,rgba(160,120,255,0.12)_0%,transparent_70%)]"></div>
<div className="absolute w-full h-[1px] bg-outline-variant/30 top-1/2 -translate-y-1/2"></div>
<div className="absolute h-full w-[1px] bg-outline-variant/30 left-1/2 -translate-x-1/2"></div>

<span className="absolute w-1.5 h-1.5 rounded-full bg-[#4ade80] left-[15%] top-[70%]"></span>
<span className="absolute w-2 h-2 rounded-full bg-primary left-[35%] top-[30%]"></span>
<span className="absolute w-1.5 h-1.5 rounded-full bg-secondary-container left-[30%] top-[80%]"></span>

<div className="absolute w-10 h-7 rounded border border-primary/50 bg-primary/10 left-[48%] top-[45%] -translate-x-1/2 -translate-y-1/2 pointer-events-none flex items-center justify-center">
<span className="w-2.5 h-2.5 rounded-full bg-primary-container animate-ping"></span>
</div>
<span className="absolute w-1.5 h-1.5 rounded-full bg-tertiary left-[75%] top-[35%]"></span>
<span className="absolute w-1.5 h-1.5 rounded-full bg-outline left-[88%] top-[65%]"></span>
</div>
<div className="flex items-center justify-between font-label-sm text-[10px] text-on-surface-variant">
<span>FOV: 1420x960px</span>
<span className="text-primary">100% SCALE</span>
</div>
</div>
</div>
</div>

<aside className="lg:col-span-4 bg-surface-container-low rounded-lg p-space-md flex flex-col justify-between shadow-2xl relative overflow-hidden transition-all duration-300" id="node-dossier-panel">

<div className="absolute top-0 right-0 w-52 h-52 bg-primary-container/10 rounded-full blur-3xl pointer-events-none"></div>
<div className="flex flex-col gap-space-md relative z-10">

<div className="flex items-center justify-between pb-space-xs">
<div className="flex items-center gap-2">
<span className="px-2.5 py-1 rounded-full bg-primary/15 text-primary font-label-sm text-label-sm uppercase tracking-wider font-semibold">
                Node Dossier #882
              </span>
<span className="flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-primary-container/20 text-primary-fixed font-label-sm text-[11px]" id="dossier-status-pill">
<span className="w-1.5 h-1.5 rounded-full bg-primary"></span>
                In-Progress
              </span>
</div>
<div className="flex items-center gap-1">
<button className="w-7 h-7 rounded-full bg-surface-container flex items-center justify-center text-on-surface-variant hover:text-on-surface transition-all" onclick="shareNode()" title="Share Constellation Link">
<span className="material-symbols-outlined text-[16px]">share</span>
</button>
<button className="w-7 h-7 rounded-full bg-surface-container lg:hidden flex items-center justify-center text-on-surface-variant hover:text-on-surface" onclick="closeDossierMobile()">
<span className="material-symbols-outlined text-[16px]">close</span>
</button>
</div>
</div>

<div className="flex flex-col gap-1">
<h2 className="font-headline-md text-headline-md text-on-surface leading-snug tracking-tight" id="dossier-title">
              Implement Core Student Dashboard UI
            </h2>
<p className="font-body-sm text-body-sm text-on-surface-variant" id="dossier-cluster">
              Celestial Cluster: <span className="text-on-surface font-medium">Alpha-Web-Interface</span> // Module 03
            </p>
</div>

<div className="bg-surface-container p-3 rounded-DEFAULT flex items-center justify-between">
<div className="flex items-center gap-3">
<div className="relative">
<div className="w-12 h-12 rounded-full overflow-hidden bg-primary/20 flex items-center justify-center">
<img className="w-full h-full object-cover" data-alt="Close up editorial studio portrait of Riddhi, a female UI Lead with confident gaze in dramatic violet and warm amber studio lighting against a minimal dark ambient studio backdrop" src="https://lh3.googleusercontent.com/aida-public/AB6AXuDcJlGdmaqfHT3zgbmsL74dO2Vv8Gg0QE3LaTlWrPIU5s3ho1oWtRwnlvHM2O-fAa79W7-SPot068ys70LnZgVPbnqZYAdVy2VQDbTvL-Cqfh33buA39GMD0ePb0EGChKVLf2c-K_E7-tnBHMIv94mzKxPGPFoAg5L2xbPUpdo0SJC2lmYpHSDk5pp6r5g9FvFWhJEBjSW-zsR3QF1gl5brbr0SrbXiY_LixUBGQsBxxr9bvMkCil1x5Q"/>
</div>
<span className="absolute bottom-0 right-0 w-3 h-3 rounded-full bg-[#4ade80] shadow-[0_0_6px_#4ade80]"></span>
</div>
<div className="flex flex-col">
<span className="font-label-md text-label-md text-on-surface font-bold" id="dossier-assignee">Riddhi Varma</span>
<span className="font-body-sm text-body-sm text-on-surface-variant">UI Lead &amp; Design Systems</span>
</div>
</div>
<span className="font-label-sm text-[11px] px-2 py-1 rounded bg-surface-container-high text-primary font-medium tracking-wide">
              Smart-Matched 98%
            </span>
</div>

<div className="grid grid-cols-2 gap-space-xs">
<div className="bg-surface-container p-3 rounded-DEFAULT flex flex-col gap-1">
<span className="font-label-sm text-label-sm text-outline uppercase tracking-wider">Priority Weight</span>
<div className="flex items-center gap-1.5 text-secondary">
<span className="material-symbols-outlined text-[18px]">priority_high</span>
<span className="font-label-md text-label-md font-bold text-on-surface" id="dossier-priority">High • Tier 1</span>
</div>
</div>
<div className="bg-surface-container p-3 rounded-DEFAULT flex flex-col gap-1">
<span className="font-label-sm text-label-sm text-outline uppercase tracking-wider">Milestone Horizon</span>
<div className="flex items-center gap-1.5 text-tertiary">
<span className="material-symbols-outlined text-[18px]">event</span>
<span className="font-label-md text-label-md font-bold text-on-surface" id="dossier-due">Oct 28, 2025</span>
</div>
</div>
</div>

<div className="bg-surface-container-high/60 p-space-sm rounded-DEFAULT flex flex-col gap-2">
<div className="flex items-center justify-between">
<span className="font-label-sm text-label-sm text-outline uppercase tracking-wider">Upstream Dependencies</span>
<span className="font-label-sm text-[11px] text-[#4ade80] font-semibold flex items-center gap-1">
<span className="material-symbols-outlined text-[14px]">check_circle</span>
                Cleared for Dev
              </span>
</div>

<div className="flex flex-col gap-2 pt-1">
<div className="flex items-center justify-between text-body-sm bg-surface-container-low px-2.5 py-1.5 rounded">
<div className="flex items-center gap-2">
<span className="w-2 h-2 rounded-full bg-[#4ade80]"></span>
<span className="text-on-surface font-medium text-body-sm">Database API v1.2 ready</span>
</div>
<span className="font-label-sm text-[11px] text-on-surface-variant font-mono">200 OK</span>
</div>
<div className="flex items-center justify-between text-body-sm bg-surface-container-low px-2.5 py-1.5 rounded">
<div className="flex items-center gap-2">
<span className="w-2 h-2 rounded-full bg-secondary"></span>
<span className="text-on-surface font-medium text-body-sm">SSO Token Contract</span>
</div>
<span className="font-label-sm text-[11px] text-secondary font-mono">Blocked (PR #402)</span>
</div>
</div>
</div>

<div className="flex flex-col gap-1.5">
<span className="font-label-sm text-label-sm text-outline uppercase tracking-wider">Creative Scope &amp; Objectives</span>
<p className="font-body-sm text-body-sm text-on-surface-variant leading-relaxed" id="dossier-desc">
              Design and integrate interactive student dashboard widgets with live canvas visualizers, responsive mobile drawers, and real-time Socket telemetry for instant task reassignments.
            </p>
</div>
</div>

<div className="flex flex-col gap-2 pt-space-md mt-auto relative z-10">
<button className="w-full py-2.5 px-space-md rounded-full bg-primary text-on-primary font-label-md text-label-md font-bold tracking-wider uppercase transition-all shadow-[0_4px_0_0_#6d3bd7,0_6px_20px_rgba(208,188,255,0.3)] active:translate-y-[2px] active:shadow-[0_1px_0_0_#6d3bd7] flex items-center justify-center gap-2" id="btn-complete-node" onclick="markNodeComplete()">
<span className="material-symbols-outlined text-[18px]">verified</span>
<span id="complete-btn-label">Mark Milestone Complete</span>
</button>
<div className="grid grid-cols-2 gap-space-xs">
<button className="py-2 px-space-xs rounded-full bg-surface-container-high hover:bg-surface-container-highest text-on-surface font-label-sm text-label-sm tracking-wide transition-all flex items-center justify-center gap-1.5" onclick="reassignSmartMatch()">
<span className="material-symbols-outlined text-[16px] text-tertiary">autorenew</span>
<span>Smart Match</span>
</button>
<button className="py-2 px-space-xs rounded-full bg-secondary-container/50 hover:bg-secondary-container text-on-secondary-container font-label-sm text-label-sm tracking-wide transition-all flex items-center justify-center gap-1.5" onclick="flagBlocker()">
<span className="material-symbols-outlined text-[16px]">flag</span>
<span>Flag Blocker</span>
</button>
</div>
</div>
</aside>
</div>

<section className="grid grid-cols-1 md:grid-cols-3 gap-space-md mt-2">

<div className="bg-surface-container p-space-md rounded-lg flex flex-col justify-between shadow-xl">
<div className="flex items-center justify-between">
<span className="font-label-sm text-label-sm text-outline uppercase tracking-wider">Dependency Continuum</span>
<span className="material-symbols-outlined text-primary text-[20px]">linear_scale</span>
</div>
<div className="my-space-sm">
<div className="text-display-lg font-display-lg text-on-surface tracking-tight">87.4%</div>
<p className="font-body-sm text-body-sm text-on-surface-variant">Pipeline throughput clearance across 5 architectural milestones.</p>
</div>

<div className="w-full flex items-center gap-1">
<div className="h-2 rounded-full bg-[#4ade80] flex-[3]" title="Database Complete"></div>
<div className="h-2 rounded-full bg-primary flex-[4]" title="Backend &amp; Frontend Active"></div>
<div className="h-2 rounded-full bg-tertiary flex-[2]" title="Testing Queued"></div>
<div className="h-2 rounded-full bg-surface-container-highest flex-[1]" title="Deployment Locked"></div>
</div>
</div>

<div className="bg-surface-container p-space-md rounded-lg flex flex-col justify-between shadow-xl">
<div className="flex items-center justify-between">
<span className="font-label-sm text-label-sm text-outline uppercase tracking-wider">Active Celestial Gravity</span>
<span className="material-symbols-outlined text-tertiary text-[20px]">auto_awesome</span>
</div>
<div className="my-space-sm">
<div className="text-display-lg font-display-lg text-tertiary tracking-tight">21 <span className="font-headline-sm text-headline-sm text-on-surface-variant">/ 34 SP</span></div>
<p className="font-body-sm text-body-sm text-on-surface-variant">6 active orbital nodes progressing synchronously without critical stalls.</p>
</div>
<div className="flex items-center gap-2">
<span className="font-label-sm text-label-sm text-on-surface font-semibold">Sprint Velocity: +14%</span>
<span className="font-label-sm text-[11px] text-tertiary">vs Last Orbit Cycle</span>
</div>
</div>

<div className="bg-surface-container p-space-md rounded-lg flex flex-col justify-between shadow-xl">
<div className="flex items-center justify-between">
<span className="font-label-sm text-label-sm text-outline uppercase tracking-wider">Active Star Operators</span>
<span className="material-symbols-outlined text-[#4ade80] text-[20px]">group</span>
</div>
<div className="flex items-center gap-3 my-space-sm">
<div className="flex -space-x-3 overflow-hidden">
<div className="inline-block h-10 w-10 rounded-full ring-2 ring-surface bg-surface-container-high overflow-hidden">
<img className="h-full w-full object-cover" data-alt="Portrait of young creative developer Alex with wireframe glasses smiling in ambient cyan and neon studio light" src="https://lh3.googleusercontent.com/aida-public/AB6AXuA7943acLvIs2M8iIB_Ksimzh9YQJ_-dvwmwje9AzlcqKCDkD-nyFOM85XE5iY9pkfvWOz5Ojg4svLfPoFUnITqYRZphycphLoS7VAcug_qNd3DZq3SvQeHuFrtTa792DG16FMDaPQtIV2X8hKHyhS1bkmp3L0P5GrZ52pgFadz1quhvgR99KK6mHmLFeLpc03kIk9HCt4RoHOv33BxrjB3WTScdB5NRFEYKlS6M3BQmNL9xbmQeQjhMA"/>
</div>
<div className="inline-block h-10 w-10 rounded-full ring-2 ring-surface bg-surface-container-high overflow-hidden">
<img className="h-full w-full object-cover" data-alt="Portrait of senior product designer Maya looking thoughtfully in moody violet ambient studio illumination" src="https://lh3.googleusercontent.com/aida-public/AB6AXuBCiWxU4d0jnxdFZcKQE_cI3QTfyyAUSizQ_h15x8muR_G1kzksbA4_FHEUF24pGUQS94gILfLCJEC77p3_EAmhD2enZIW65dSRw8BVaEh0P7WzxWgloef5QDRx3lSFQjK2vPOfVsMm3i7Aeo9kyRV4eTJTutNkMrcvMcDxCXLtz9iGQKNN_eyO4UP6oEM_alQgLD10PFl3pRxzK96wsauvQR1DQxiisH60_hbv3njJdX4bOm9pyQIBtA"/>
</div>
<div className="inline-block h-10 w-10 rounded-full ring-2 ring-surface bg-surface-container-high flex items-center justify-center text-on-surface font-label-sm text-xs font-bold">
              +4
            </div>
</div>
<div className="flex flex-col">
<span className="font-label-md text-label-md text-on-surface font-bold">6 Contributors</span>
<span className="font-body-sm text-[12px] text-[#4ade80]">All orbits synchronized</span>
</div>
</div>
<div className="pt-1">
<button className="w-full py-1.5 rounded-full bg-surface-container-high hover:bg-surface-container-highest text-on-surface font-label-sm text-label-sm tracking-wider uppercase transition-colors flex items-center justify-center gap-1.5" onclick="pingSquad()">
<span className="material-symbols-outlined text-[16px]">sensors</span>
<span>Broadcast Squad Pulse</span>
</button>
</div>
</div>
</section>

<div className="fixed bottom-24 right-8 z-50 transform translate-y-20 opacity-0 transition-all duration-300 pointer-events-none bg-surface-container-highest/95 backdrop-blur-2xl text-on-surface px-space-md py-3 rounded-full shadow-[0_12px_36px_rgba(0,0,0,0.8)] flex items-center gap-3" id="constellation-toast">
<span className="material-symbols-outlined text-primary text-[20px]" id="toast-icon">check_circle</span>
<span className="font-label-md text-label-md" id="toast-msg">Node updated successfully</span>
</div>
</div>
</div>
<script>
  // Node Data Store for Dynamic Dossier Inspect Panel
  const celestialNodes = {
    frontend: {
      title: "Implement Core Student Dashboard UI",
      cluster: "Alpha-Web-Interface // Module 03",
      assignee: "Riddhi Varma",
      role: "UI Lead & Design Systems",
      priority: "High • Tier 1",
      due: "Oct 28, 2025",
      status: "In-Progress",
      statusColor: "primary",
      desc: "Design and integrate interactive student dashboard widgets with live canvas visualizers, responsive mobile drawers, and real-time Socket telemetry for instant task reassignments.",
      upstream: [
        { label: "Database API v1.2 ready", state: "cleared", note: "200 OK" },
        { label: "SSO Token Contract", state: "blocked", note: "PR #402" }
      ]
    },
    database: {
      title: "Design PostgreSQL Graph Cluster Schema",
      cluster: "Core-Engine // Data Layer",
      assignee: "Marcus Chen",
      role: "Database Architect",
      priority: "Critical • Tier 0",
      due: "Oct 22, 2025",
      status: "Completed",
      statusColor: "#4ade80",
      desc: "Normalize the recursive task dependency graph schema with high-performance vector indices for sub-second constellation traversal queries.",
      upstream: [
        { label: "Cluster Spec v1.0", state: "cleared", note: "Approved" }
      ]
    },
    backend: {
      title: "Real-time Telemetry WebSocket Gateway",
      cluster: "Core-Engine // Sync Nodes",
      assignee: "Liam O'Connor",
      role: "Backend Specialist",
      priority: "Medium • Tier 2",
      due: "Oct 25, 2025",
      status: "Completed",
      statusColor: "#4ade80",
      desc: "Spin up secure WebSocket broadcasting microservice providing millisecond-level orbit node coordinate updates to all concurrent student leads.",
      upstream: [
        { label: "Database API v1.2 ready", state: "cleared", note: "Verified" }
      ]
    },
    blocker_auth: {
      title: "SSO OAuth University Federation Failure",
      cluster: "Security-Satellite // Auth",
      assignee: "Unassigned",
      role: "Emergency SOS Protocol",
      priority: "Blocker • Critical",
      due: "Immediate (ASAP)",
      status: "Blocked",
      statusColor: "error",
      desc: "Campus ActiveDirectory OAuth certificates expired during testing phase. Blocks live user simulation and permission matrix sign-off.",
      upstream: [
        { label: "Campus IT Token Issuer", state: "blocked", note: "Pending Admin Call" }
      ]
    },
    testing: {
      title: "Cross-Device Constellation E2E Suite",
      cluster: "Quality-Stream // Testing",
      assignee: "Amina Al-Mansoor",
      role: "QA & Reliability Lead",
      priority: "High • Tier 1",
      due: "Nov 02, 2025",
      status: "Pending Review",
      statusColor: "tertiary",
      desc: "Run Cypress and Playwright integration pipelines on mobile safari, tablet viewports, and high-DPI desktop viewports for fluid 60fps graph performance.",
      upstream: [
        { label: "Frontend UI Milestone", state: "in-progress", note: "85% Done" }
      ]
    },
    deployment: {
      title: "Production Orbital Launch to Edge Cloud",
      cluster: "DevOps // Constellation Edge",
      assignee: "DevOps Automated Bot",
      role: "Infrastructure",
      priority: "Low • Tier 3",
      due: "Nov 10, 2025",
      status: "Locked",
      statusColor: "outline",
      desc: "Deploy Dockerized constellation graph instances to multi-region Cloudflare Workers and globally distributed Redis cache rings.",
      upstream: [
        { label: "Testing Milestone", state: "locked", note: "Pending" }
      ]
    }
  };

  let activeNodeKey = 'frontend';

  function selectNode(key) {
    activeNodeKey = key;
    const node = celestialNodes[key];
    if (!node) return;

    // Update Dossier Title & Info
    document.getElementById('dossier-title').textContent = node.title;
    document.getElementById('dossier-cluster').innerHTML = `Celestial Cluster: <span className="text-on-surface font-medium">${node.cluster}</span>`;
    document.getElementById('dossier-assignee').textContent = node.assignee;
    document.getElementById('dossier-priority').textContent = node.priority;
    document.getElementById('dossier-due').textContent = node.due;
    document.getElementById('dossier-desc').textContent = node.desc;

    // Update Status Pill
    const statusPill = document.getElementById('dossier-status-pill');
    statusPill.innerHTML = `<span className="w-1.5 h-1.5 rounded-full bg-${node.statusColor}"></span> ${node.status}`;
    
    // Complete Button label adjustment
    const completeBtn = document.getElementById('complete-btn-label');
    if (node.status === "Completed") {
      completeBtn.textContent = "Milestone Verified";
    } else {
      completeBtn.textContent = "Mark Milestone Complete";
    }

    showToast(`Inspecting Node: ${node.title.substring(0, 26)}...`, "hub");
  }

  function filterConstellation(type) {
    // Reset Pill active styles
    document.querySelectorAll('.filter-pill').forEach(btn => {
      btn.className = "filter-pill px-space-md py-1.5 rounded-full font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all";
    });

    const activeBtn = document.getElementById(`btn-filter-${type}`);
    if (activeBtn) {
      activeBtn.className = "filter-pill active-pill px-space-md py-1.5 rounded-full font-label-md text-label-md transition-all duration-300 bg-primary-container text-on-primary-container shadow-md";
    }

    // Interactive opacity shifting on nodes to simulate visual filtering
    const nodes = document.querySelectorAll('.task-node');
    if (type === 'critical') {
      nodes.forEach(n => n.classList.remove('opacity-20'));
      document.querySelector('[onclick="selectNode(\'deployment\')"]')?.classList.add('opacity-20');
      showToast("Critical Path Illuminated: DB → BE → FE → TEST", "alt_route");
    } else if (type === 'blocked') {
      nodes.forEach(n => n.classList.add('opacity-20'));
      document.querySelector('[onclick="selectNode(\'blocker_auth\')"]')?.classList.remove('opacity-20');
      document.querySelector('[onclick="selectNode(\'frontend\')"]')?.classList.remove('opacity-20');
      selectNode('blocker_auth');
      showToast("Constellation isolated 1 Blocker Satellite", "warning");
    } else if (type === 'mytasks') {
      nodes.forEach(n => n.classList.add('opacity-20'));
      document.querySelector('#node-frontend-focal')?.classList.remove('opacity-20');
      selectNode('frontend');
      showToast("Displaying 4 tasks registered to your orbit", "person_pin");
    } else {
      nodes.forEach(n => n.classList.remove('opacity-20'));
      showToast("Displaying all 18 constellation nodes", "orbit");
    }
  }

  function markNodeComplete() {
    if (celestialNodes[activeNodeKey]) {
      celestialNodes[activeNodeKey].status = "Completed";
      celestialNodes[activeNodeKey].statusColor = "#4ade80";
      selectNode(activeNodeKey);
      showToast("Orbital Milestone status updated to: Complete!", "check_circle");
    }
  }

  function reassignSmartMatch() {
    showToast("Smart Match dispatched request to Top 3 qualified team members", "auto_mode");
  }

  function flagBlocker() {
    showToast("Blocker Beacon activated! Team pinged via Emergency Orbit", "flag");
  }

  function pingSquad() {
    showToast("Pulse wave broadcasted to 6 online team members", "sensors");
  }

  function triggerQuickPulse() {
    showToast("Opening Orbital Node Creator Dialog...", "add_circle");
  }

  function shareNode() {
    showToast("Node deep-link copied to clipboard!", "link");
  }

  function toggleCanvasGrid(btn) {
    showToast("Celestial Coordinate Grid Toggled", "grid_4x4");
  }

  function recenterGraph() {
    showToast("Recapturing camera focus on Node: FRONTEND", "filter_center_focus");
  }

  function zoomCanvas(dir) {
    showToast("Constellation Zoom: 125%", "zoom_in");
  }

  function closeDossierMobile() {
    document.getElementById('node-dossier-panel').classList.add('hidden');
  }

  function showToast(text, icon) {
    const toast = document.getElementById('constellation-toast');
    const toastMsg = document.getElementById('toast-msg');
    const toastIcon = document.getElementById('toast-icon');

    toastMsg.textContent = text;
    toastIcon.textContent = icon || "info";

    toast.classList.remove('translate-y-20', 'opacity-0');
    toast.classList.add('translate-y-0', 'opacity-100');

    setTimeout(() => {
      toast.classList.add('translate-y-20', 'opacity-0');
      toast.classList.remove('translate-y-0', 'opacity-100');
    }, 3200);
  }
</script></main><aside className="fixed bottom-6 left-0 right-0 z-40 px-gutter-mobile lg:px-margin pointer-events-none"><div className="max-w-4xl mx-auto bg-surface-container-high/90 backdrop-blur-2xl rounded-full p-2 pl-4 pr-3 flex items-center justify-between gap-space-md shadow-[0_12px_36px_rgba(0,0,0,0.6)] pointer-events-auto"><div className="flex items-center gap-space-sm"><a className="flex items-center gap-2 px-space-md py-space-xs rounded-full bg-secondary-container hover:bg-secondary text-on-secondary hover:text-on-secondary transition-all shadow-[0_4px_12px_rgba(138,34,25,0.4)]" data-path="emergency-sos" href="#"><span className="material-symbols-outlined text-[16px]">warning</span><span className="font-label-sm text-label-sm tracking-wider uppercase">SOS Mode</span></a><div className="hidden sm:flex items-center gap-2 pl-space-xs"><span className="font-label-sm text-label-sm text-on-surface-variant tracking-wider uppercase">Launch Readiness</span><span className="font-label-md text-label-md text-tertiary font-bold">87%</span><div className="w-16 h-1.5 bg-surface-container-lowest rounded-full overflow-hidden"><div className="h-full bg-tertiary rounded-full w-[87%]"></div></div></div></div><div className="flex items-center gap-space-xs flex-1 max-w-sm justify-end"><div className="relative w-full max-w-xs"><input className="w-full bg-surface-container-lowest/80 text-on-surface placeholder:text-outline text-body-sm font-body-sm rounded-full py-1.5 pl-3 pr-8 focus:outline-none focus:ring-1 focus:ring-primary" placeholder="Smart Assign command (/task @lead)..." type="text"/><button className="absolute right-1.5 top-1/2 -translate-y-1/2 text-on-surface-variant hover:text-primary transition-colors" type="button"><span className="material-symbols-outlined text-[18px]">arrow_forward</span></button></div></div></div></aside><footer className="w-full bg-surface-container-lowest py-space-lg mb-20"><div className="max-w-7xl mx-auto px-gutter-mobile lg:px-margin flex flex-col md:flex-row items-center justify-between gap-space-sm text-on-surface-variant font-label-sm text-label-sm tracking-wider uppercase"><p>PROJECTMATE © 2025 Creative Project Command Center</p><div className="flex items-center gap-space-md"><span className="hover:text-on-surface transition-colors cursor-pointer">Documentation</span><span className="hover:text-on-surface transition-colors cursor-pointer">Telemetry</span><span className="hover:text-on-surface transition-colors cursor-pointer">Studio Node v2.4</span></div></div></footer>
    </>
  );
}
