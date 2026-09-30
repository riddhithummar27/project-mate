import HtmlRenderer from '../components/HtmlRenderer';

export default function Dashboard() {
  return (
    <HtmlRenderer htmlContent={`<header class="fixed top-0 left-0 right-0 z-50 px-gutter-mobile lg:px-margin pt-space-sm"><div class="h-20 w-full max-w-7xl mx-auto flex items-center justify-between gap-space-sm"><div class="flex items-center gap-space-sm shrink-0"><img alt="ProjectMate Emblem" class="h-8 w-auto object-contain" src="https://lh3.googleusercontent.com/aida/AEtjO1WR7L2-u7mjNh8k0o7Tivl3NXnjQSHm0cSn_R3mlkAWY_eqT5XJmm_4WC7dwcdR0kY6WU-ueXAPxeX7U-hUb59vRJxhFGX_R_7cQ3sxVTU1dbBZ7ZvLgc7WROohwtyCvoJKttx8lRahgvZ05tMfodgBx027JmQD8MFZ092YUhjvX5isnNmhTbbs-HIXGKB1NCVHdospV_IzoJrGbeZIX9q5m_q_oOrzta_7zZyHIv6RVtP0h5bGmKmNyrkE"/><span class="font-headline-md text-headline-md tracking-tight uppercase text-on-surface select-none">PROJECTMATE</span></div><div class="hidden xl:flex items-center bg-surface-container/70 backdrop-blur-2xl rounded-full p-space-xs shadow-[0_4px_24px_rgba(0,0,0,0.4)]"><nav class="flex items-center gap-1" data-active-classes="bg-primary-container text-on-primary-container rounded-full"><a aria-current="page" class="px-space-md py-space-xs font-label-md transition-all bg-primary-container text-on-primary-container rounded-full" data-path="overview" href="#">Overview</a><a class="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="command-hub" href="#">Command Hub</a><a class="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="task-constellation" href="#">Task Constellation</a><a class="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="team-orbit" href="#">Team Orbit</a><a class="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="journey" href="#">Journey</a><a class="px-space-md py-space-xs font-label-md text-label-md text-on-surface-variant hover:text-on-surface hover:bg-surface-container-high transition-all" data-path="emergency-sos" href="#">Emergency SOS</a></nav></div><div class="flex items-center gap-space-xs shrink-0"><button class="flex items-center gap-space-xs px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl hover:bg-surface-container-high rounded-full transition-all text-on-surface-variant hover:text-on-surface shadow-[0_2px_8px_rgba(0,0,0,0.25)]" type="button"><span class="material-symbols-outlined text-[18px]">search</span><span class="hidden sm:inline font-label-sm text-label-sm tracking-wider uppercase">Quick Search</span><kbd class="hidden md:inline px-1.5 py-0.5 rounded bg-surface-container-highest text-on-surface text-[10px] font-label-sm">⌘K</kbd></button><div class="flex items-center gap-2 px-space-md py-space-xs bg-surface-container/80 backdrop-blur-xl rounded-full shadow-[0_2px_8px_rgba(0,0,0,0.25)]"><span class="relative flex h-2 w-2"><span class="animate-ping absolute inline-flex h-full w-full rounded-full bg-tertiary opacity-75"></span><span class="relative inline-flex rounded-full h-2 w-2 bg-tertiary"></span></span><span class="font-label-sm text-label-sm tracking-wider uppercase text-on-surface-variant">82% Healthy</span></div><div class="w-8 h-8 rounded-full bg-primary flex items-center justify-center shrink-0 shadow-[0_0_12px_rgba(208,188,255,0.35)]"><span class="material-symbols-outlined text-on-primary text-[18px]">person</span></div></div></div></header><main class="w-full pt-20 pb-32 bg-surface"><div class="flex flex-col w-full overflow-hidden">

<!-- Top Ambient Luminous Beacons -->

<div class="relative w-full">

<div class="absolute -top-32 left-1/4 w-[600px] h-[600px] bg-primary-container/15 rounded-full blur-[140px] pointer-events-none -z-10"></div>

<div class="absolute top-48 right-10 w-[450px] h-[450px] bg-secondary-container/20 rounded-full blur-[120px] pointer-events-none -z-10"></div>

<div class="absolute top-[800px] left-1/12 w-[500px] h-[500px] bg-tertiary-container/10 rounded-full blur-[160px] pointer-events-none -z-10"></div>

<!-- HERO SECTION: Asymmetric Editorial Canvas -->

<section class="max-w-7xl mx-auto px-gutter-mobile lg:px-margin pt-space-md lg:pt-space-xl pb-space-xl">

<div class="grid grid-cols-1 lg:grid-cols-12 gap-gutter items-center">

<!-- Hero Left Column: Editorial Headline -->

<div class="lg:col-span-7 flex flex-col z-10">

<div class="inline-flex items-center gap-space-xs px-3.5 py-1.5 rounded-full bg-surface-container-high/80 backdrop-blur-md w-fit mb-space-md shadow-sm">

<span class="w-2 h-2 rounded-full bg-primary animate-ping"></span>

<span class="font-label-sm text-label-sm tracking-widest uppercase text-primary-fixed">Project Management for Student Teams</span>

</div>

<h1 class="font-display-xl text-display-xl tracking-tighter uppercase text-on-surface leading-[0.92] select-none flex flex-col">

<span>Make</span>

<span class="bg-gradient-to-r from-primary-container via-primary to-secondary bg-clip-text text-transparent drop-shadow-[0_8px_32px_rgba(160,120,255,0.35)]">Teamwork</span>

<span>Actually</span>

<span>Work.</span>

</h1>

<p class="font-headline-sm text-headline-sm text-on-surface-variant max-w-xl mt-space-md mb-space-lg leading-relaxed font-normal">

            Plan the work. Balance the workload. Survive the deadline.

            <span class="block text-body-md font-body-md text-outline mt-1 font-normal">Because high-stakes group projects shouldn’t depend on a single exhausted student.</span>

</p>

<!-- Tactile 3D Buttons & Proof Metric -->

<div class="flex flex-wrap items-center gap-space-md">

<button class="group relative px-7 py-3.5 rounded-full bg-primary text-on-primary font-label-lg text-label-lg tracking-wider uppercase shadow-[0_4px_0_0_#6d3bd7,0_12px_28px_-4px_rgba(160,120,255,0.45)] hover:-translate-y-0.5 active:translate-y-1 active:shadow-[0_1px_0_0_#6d3bd7,0_4px_12px_-2px_rgba(160,120,255,0.3)] transition-all flex items-center gap-2" type="button">

<span>Start a Project</span>

<span class="material-symbols-outlined text-[18px] group-hover:translate-x-1 transition-transform">bolt</span>

</button>

<button class="px-7 py-3.5 rounded-full bg-surface-container/60 hover:bg-surface-container-high backdrop-blur-xl text-on-surface font-label-lg text-label-lg tracking-wider uppercase shadow-md transition-all flex items-center gap-2" type="button">

<span class="material-symbols-outlined text-[18px] text-tertiary">play_circle</span>

<span>Explore ProjectMate</span>

</button>

</div>

<div class="flex items-center gap-space-lg mt-space-xl pt-space-md">

<div class="flex flex-col">

<span class="font-label-lg text-label-lg text-tertiary font-bold">14,200+</span>

<span class="font-label-sm text-label-sm text-outline tracking-wider uppercase">Studio Crits Aced</span>

</div>

<div class="h-8 w-px bg-surface-container-highest"></div>

<div class="flex flex-col">

<span class="font-label-lg text-label-lg text-secondary font-bold">0 All-Nighters</span>

<span class="font-label-sm text-label-sm text-outline tracking-wider uppercase">Engineered Metric</span>

</div>

<div class="h-8 w-px bg-surface-container-highest"></div>

<div class="flex flex-col">

<span class="font-label-lg text-label-lg text-primary font-bold">99.4%</span>

<span class="font-label-sm text-label-sm text-outline tracking-wider uppercase">Fair Equity Score</span>

</div>

</div>

</div>

<!-- Hero Right Column: WebGL Shader Orb & Floating Depth Cards -->

<div class="lg:col-span-5 relative mt-space-lg lg:mt-0">

<div class="relative w-full h-[520px] rounded-3xl overflow-hidden shadow-2xl bg-surface-container-lowest flex items-center justify-center">

<!-- Project Orb Shader Asset -->

<!-- STITCH_SHADER_START:ANIMATION_2 class="w-full h-[520px] rounded-3xl overflow-hidden shadow-2xl relative" -->

<div class="w-full h-[520px] rounded-3xl overflow-hidden shadow-2xl relative" style="display:block;">

<canvas id="shader-canvas-ANIMATION_2" style="display:block;width:100%;height:100%"></canvas>

<script>

(function() {

  const canvas = document.getElementById('shader-canvas-ANIMATION_2');



  // Sync the WebGL drawing-buffer size with the CSS-driven layout size.

  // This fires on initial layout and whenever the element is resized.

  function syncSize() {

    const w = canvas.clientWidth  || 1280;

    const h = canvas.clientHeight || 720;

    if (canvas.width !== w || canvas.height !== h) {

      canvas.width  = w;

      canvas.height = h;

    }

  }

  if (typeof ResizeObserver !== 'undefined') {

    new ResizeObserver(syncSize).observe(canvas);

  }

  syncSize();



  const gl = canvas.getContext('webgl') || canvas.getContext('experimental-webgl');

  if (!gl) return;

  const vs = \`attribute vec2 a_position;

varying vec2 v_texCoord;

void main() {

  v_texCoord = a_position * 0.5 + 0.5;

  gl_Position = vec4(a_position, 0.0, 1.0);

}\`;

  const fs = \`precision highp float;

uniform float u_time;

uniform vec2 u_resolution;

uniform vec2 u_mouse;



// Simplex-style 2D hash & noise

vec2 hash(vec2 p) {

    p = vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)));

    return -1.0 + 2.0 * fract(sin(p) * 43758.5453123);

}



float noise(vec2 p) {

    vec2 i = floor(p);

    vec2 f = fract(p);

    vec2 u = f * f * (3.0 - 2.0 * f);

    return mix(mix(dot(hash(i + vec2(0.0, 0.0)), f - vec2(0.0, 0.0)),

                   dot(hash(i + vec2(1.0, 0.0)), f - vec2(1.0, 0.0)), u.x),

               mix(dot(hash(i + vec2(0.0, 1.0)), f - vec2(0.0, 1.0)),

                   dot(hash(i + vec2(1.0, 1.0)), f - vec2(1.0, 1.0)), u.x), u.y);

}



void main() {

    vec2 uv = (gl_FragCoord.xy - 0.5 * u_resolution.xy) / min(u_resolution.y, u_resolution.x);

    vec2 mouse = (u_mouse - 0.5 * u_resolution) / min(u_resolution.y, u_resolution.x);

    

    // Parallax mouse tilt

    uv += mouse * 0.08;



    float r = length(uv);

    float t = u_time * 0.45;



    // Atmospheric dark studio space

    vec3 col = vec3(0.058, 0.051, 0.078); // #0F0D14

    

    // Ambient back aura

    float aura = exp(-r * 2.2) * 0.45;

    col += vec3(0.545, 0.361, 0.965) * aura; // violet glow

    col += vec3(0.976, 0.451, 0.384) * exp(-length(uv - vec2(0.25, -0.2)) * 3.5) * 0.3; // coral accent



    // The Project Orb 3D Sphere geometry (Ray-Sphere intersection)

    float sphereRadius = 0.36;

    if (r < sphereRadius) {

        float z = sqrt(sphereRadius * sphereRadius - r * r);

        vec3 normal = normalize(vec3(uv, z));

        

        // Dynamic fluid interior noise

        vec3 rotNormal = normal;

        float cosT = cos(t * 0.6);

        float sinT = sin(t * 0.6);

        rotNormal.xz = mat2(cosT, -sinT, sinT, cosT) * rotNormal.xz;



        float n1 = noise(rotNormal.xy * 3.5 + vec2(t * 0.3, t * 0.2));

        float n2 = noise(rotNormal.yz * 5.0 - vec2(t * 0.2, t * 0.3));

        float pattern = n1 * 0.6 + n2 * 0.4;



        // Interior celestial core

        vec3 coreColorA = vec3(0.545, 0.361, 0.965); // Violet #8B5CF6

        vec3 coreColorB = vec3(0.976, 0.451, 0.384); // Coral #F97362

        vec3 coreColorC = vec3(0.976, 0.780, 0.310); // Warm Gold #F9C74F



        vec3 innerGlow = mix(coreColorA, coreColorB, smoothstep(-0.3, 0.5, pattern));

        innerGlow = mix(innerGlow, coreColorC, smoothstep(0.3, 0.8, n2) * 0.4);



        // Glass Fresnel Rim & Iridescence

        float fresnel = pow(1.0 - max(dot(normal, vec3(0.0, 0.0, 1.0)), 0.0), 2.5);

        vec3 rimColor = mix(vec3(0.655, 0.545, 0.980), vec3(1.0, 0.97, 0.94), fresnel * 0.8);

        

        // Specular highlight from top-left light

        vec3 lightDir = normalize(vec3(-0.5, 0.7, 0.8));

        vec3 viewDir = vec3(0.0, 0.0, 1.0);

        vec3 halfDir = normalize(lightDir + viewDir);

        float spec = pow(max(dot(normal, halfDir), 0.0), 32.0);



        // Constellation nodes inside the orb

        float nodes = 0.0;

        for (int i = 0; i < 4; i++) {

            float fi = float(i);

            vec2 nodePos = vec2(sin(t * 0.8 + fi * 1.57) * 0.18, cos(t * 0.6 + fi * 1.57) * 0.15);

            float d = length(uv - nodePos);

            nodes += smoothstep(0.02, 0.005, d) * 0.8;

        }



        col = innerGlow * 0.75 + rimColor * (fresnel * 1.4) + vec3(spec * 0.9);

        col += vec3(1.0, 0.95, 0.9) * nodes;

    } else {

        // Outer orbital rings

        vec2 ringUV = uv;

        // Tilted orbit ellipse

        float cosR = cos(0.52); // ~30 deg

        float sinR = sin(0.52);

        vec2 rotUV = mat2(cosR, -sinR, sinR, cosR) * ringUV;

        rotUV.y *= 2.6; // flatten to perspective ring

        float ringDist = abs(length(rotUV) - 0.52);

        float ring = smoothstep(0.008, 0.001, ringDist);

        float ringGlow = smoothstep(0.06, 0.001, ringDist) * 0.25;

        

        vec3 ringCol = mix(vec3(0.545, 0.361, 0.965), vec3(0.976, 0.451, 0.384), uv.x + 0.5);

        col += ringCol * (ring * 0.85 + ringGlow);

    }



    // Vignette

    col *= clamp(1.0 - r * 0.8, 0.0, 1.0);



    gl_FragColor = vec4(col, 1.0);

}\`;

  function cs(type, src) {

    const s = gl.createShader(type);

    gl.shaderSource(s, src);

    gl.compileShader(s);

    return s;

  }

  const prog = gl.createProgram();

  gl.attachShader(prog, cs(gl.VERTEX_SHADER, vs));

  gl.attachShader(prog, cs(gl.FRAGMENT_SHADER, fs));

  gl.linkProgram(prog);

  gl.useProgram(prog);

  const buf = gl.createBuffer();

  gl.bindBuffer(gl.ARRAY_BUFFER, buf);

  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 1,-1, -1,1, 1,1]), gl.STATIC_DRAW);

  const pos = gl.getAttribLocation(prog, 'a_position');

  gl.enableVertexAttribArray(pos);

  gl.vertexAttribPointer(pos, 2, gl.FLOAT, false, 0, 0);

  const uTime = gl.getUniformLocation(prog, 'u_time');

  const uRes = gl.getUniformLocation(prog, 'u_resolution');

  const uMouse = gl.getUniformLocation(prog, 'u_mouse');



  // u_mouse is in pixel coordinates matching u_resolution (ShaderToy convention).

  // Shaders that need normalized coords should use: u_mouse / u_resolution.

  let mouse = { x: canvas.width / 2, y: canvas.height / 2 };

  window.addEventListener('mousemove', (event) => {

    const rect = canvas.getBoundingClientRect();

    if (rect.width && rect.height) {

      const nx = (event.clientX - rect.left) / rect.width;

      const ny = 1.0 - (event.clientY - rect.top) / rect.height;

      mouse.x = nx * canvas.width;

      mouse.y = ny * canvas.height;

    }

  });



  function render(t) {

    if (typeof ResizeObserver === 'undefined') syncSize();

    gl.viewport(0, 0, canvas.width, canvas.height);

    if (uTime) gl.uniform1f(uTime, t * 0.001);

    if (uRes) gl.uniform2f(uRes, canvas.width, canvas.height);

    if (uMouse) gl.uniform2f(uMouse, mouse.x, mouse.y);

    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    requestAnimationFrame(render);

  }

  render(0);

})();

</script>

</div>

<!-- STITCH_SHADER_END:ANIMATION_2 -->

<!-- Decorative Specular Inner Ambient Ring -->

<div class="absolute inset-0 pointer-events-none rounded-3xl shadow-[inset_0_1px_1px_rgba(255,255,255,0.2)]"></div>

<!-- Floating Optical Glass Node 1: Top-Left -->

<div class="absolute top-6 left-6 z-20 px-3.5 py-2.5 rounded-2xl bg-surface-container/80 backdrop-blur-2xl shadow-xl flex items-center gap-2.5 transform -rotate-1 hover:rotate-0 transition-transform">

<div class="w-2.5 h-2.5 rounded-full bg-primary shadow-[0_0_8px_#d0bcff]"></div>

<div class="flex flex-col">

<span class="font-label-xs font-label-sm text-label-sm text-on-surface font-semibold">Team Velocity</span>

<span class="font-label-sm text-[11px] text-tertiary">+28% vs. sprint mean</span>

</div>

</div>

<!-- Floating Optical Glass Node 2: Top-Right -->

<div class="absolute top-12 right-6 z-20 px-3.5 py-2 rounded-2xl bg-surface-container-high/85 backdrop-blur-2xl shadow-xl flex items-center gap-2 transform rotate-2 hover:rotate-0 transition-transform">

<span class="material-symbols-outlined text-[16px] text-primary">hub</span>

<span class="font-label-sm text-label-sm text-on-surface font-medium tracking-wide">AI Attendance System v2.4</span>

</div>

<!-- Floating Optical Glass Node 3: Bottom-Left -->

<div class="absolute bottom-8 left-8 z-20 px-4 py-2.5 rounded-2xl bg-surface-container-high/90 backdrop-blur-2xl shadow-2xl flex items-center gap-3">

<div class="w-8 h-8 rounded-full bg-secondary-container flex items-center justify-center text-on-secondary">

<span class="material-symbols-outlined text-[18px]">alarm</span>

</div>

<div class="flex flex-col">

<span class="font-label-sm text-[10px] text-outline uppercase tracking-wider">Final Submission</span>

<span class="font-label-md text-label-md text-secondary font-bold">Deadline in 4d 12h</span>

</div>

</div>

<!-- Floating Optical Glass Node 4: Bottom-Right -->

<div class="absolute bottom-16 right-6 z-20 px-3.5 py-2 rounded-full bg-surface-container-lowest/80 backdrop-blur-xl shadow-lg flex items-center gap-2">

<span class="w-2 h-2 rounded-full bg-tertiary"></span>

<span class="font-label-sm text-label-sm text-on-surface-variant">Next Milestone: Testing</span>

</div>

</div>

</div>

</div>

</section>

<!-- EDITORIAL IMMERSIVE STORYTELLING MODULE -->

<section class="max-w-7xl mx-auto px-gutter-mobile lg:px-margin py-space-xl">

<div class="flex flex-col items-center text-center max-w-3xl mx-auto mb-space-xl">

<span class="font-label-sm text-label-sm tracking-widest uppercase text-tertiary mb-space-xs font-semibold">Systemic Project Evolution</span>

<h2 class="font-headline-lg text-headline-lg uppercase tracking-tight text-on-surface">From Entropy to Unified Triumph</h2>

<p class="font-body-md text-body-md text-on-surface-variant mt-space-xs">Follow the kinetic trajectory of an unstructured design cohort as chaos gets structured into synchronized momentum.</p>

</div>

<!-- STORY PHASE 1: EVERY PROJECT STARTS WITH CHAOS -->

<div class="mb-space-xl relative">

<div class="flex items-center justify-between gap-4 mb-space-md flex-wrap">

<div class="flex items-center gap-3">

<span class="font-headline-md text-headline-md text-outline-variant font-bold">01</span>

<h3 class="font-headline-md text-headline-md uppercase text-on-surface tracking-wide">Every Project Starts With Chaos</h3>

</div>

<div class="px-3 py-1 rounded-full bg-secondary-container/30 text-on-secondary-container font-label-sm text-label-sm">

            Status: Unassigned &amp; Fragmented

          </div>

</div>

<!-- Scattered Perspective Cards -->

<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-space-md p-space-lg rounded-3xl bg-surface-container-lowest relative overflow-hidden">

<div class="absolute inset-0 bg-gradient-to-tr from-secondary-container/10 via-transparent to-transparent pointer-events-none"></div>

<!-- Card 1: User Research -->

<div class="p-space-md rounded-2xl bg-surface-container/90 backdrop-blur-md shadow-lg transform -rotate-2 hover:rotate-0 hover:scale-[1.02] transition-all">

<div class="flex items-center justify-between mb-space-sm">

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Field Survey</span>

<span class="px-2 py-0.5 rounded-full bg-secondary-container text-on-secondary-container font-label-sm text-[11px]">Unclaimed</span>

</div>

<h4 class="font-headline-sm text-headline-sm text-on-surface mb-2">User Research Interviews</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2">Conduct 12 in-depth ethnographic sessions with campus commuter students.</p>

<div class="mt-space-md flex items-center justify-between text-outline font-label-sm text-[11px]">

<span class="flex items-center gap-1"><span class="material-symbols-outlined text-[14px]">warning</span> High Friction</span>

<span>Est. 18 hrs</span>

</div>

</div>

<!-- Card 2: Interactive UI Polish -->

<div class="p-space-md rounded-2xl bg-surface-container/90 backdrop-blur-md shadow-lg transform rotate-3 hover:rotate-0 hover:scale-[1.02] transition-all">

<div class="flex items-center justify-between mb-space-sm">

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Interface Dev</span>

<span class="px-2 py-0.5 rounded-full bg-tertiary-container/30 text-tertiary-fixed font-label-sm text-[11px]">Half-Baked</span>

</div>

<h4 class="font-headline-sm text-headline-sm text-on-surface mb-2">Design System &amp; UI Kits</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2">Color tokens, typographic scale, and tactile glass component kit in Figma.</p>

<div class="mt-space-md flex items-center justify-between text-outline font-label-sm text-[11px]">

<span class="flex items-center gap-1"><span class="material-symbols-outlined text-[14px]">hourglass_empty</span> Scope Creep</span>

<span>12 Variants</span>

</div>

</div>

<!-- Card 3: Backend API -->

<div class="p-space-md rounded-2xl bg-surface-container/90 backdrop-blur-md shadow-lg transform -rotate-1 hover:rotate-0 hover:scale-[1.02] transition-all">

<div class="flex items-center justify-between mb-space-sm">

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Architecture</span>

<span class="px-2 py-0.5 rounded-full bg-secondary-container text-on-secondary-container font-label-sm text-[11px]">Blocker</span>

</div>

<h4 class="font-headline-sm text-headline-sm text-on-surface mb-2">Supabase Schema &amp; Auth</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2">Database relational design, edge functions, and OAuth redirect logic.</p>

<div class="mt-space-md flex items-center justify-between text-outline font-label-sm text-[11px]">

<span class="flex items-center gap-1"><span class="material-symbols-outlined text-[14px]">link_off</span> Missing API Key</span>

<span>Critical</span>

</div>

</div>

<!-- Card 4: End-to-End Testing -->

<div class="p-space-md rounded-2xl bg-surface-container/90 backdrop-blur-md shadow-lg transform rotate-2 hover:rotate-0 hover:scale-[1.02] transition-all">

<div class="flex items-center justify-between mb-space-sm">

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">QA QA QA</span>

<span class="px-2 py-0.5 rounded-full bg-surface-container-highest text-outline font-label-sm text-[11px]">Ignored</span>

</div>

<h4 class="font-headline-sm text-headline-sm text-on-surface mb-2">Stress &amp; Load Testing</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2">Simulate 400 concurrent check-ins under simulated weak WiFi conditions.</p>

<div class="mt-space-md flex items-center justify-between text-outline font-label-sm text-[11px]">

<span>Coverage 0%</span>

<span>Pending</span>

</div>

</div>

<!-- Card 5: Deck Presentation -->

<div class="p-space-md rounded-2xl bg-surface-container/90 backdrop-blur-md shadow-lg transform -rotate-3 hover:rotate-0 hover:scale-[1.02] transition-all">

<div class="flex items-center justify-between mb-space-sm">

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Pitch Deck</span>

<span class="px-2 py-0.5 rounded-full bg-secondary-container text-on-secondary-container font-label-sm text-[11px]">Unassigned</span>

</div>

<h4 class="font-headline-sm text-headline-sm text-on-surface mb-2">Final Slide Architecture</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2">Convert technical diagrams into crisp 16:9 slides with narrative rhythm.</p>

<div class="mt-space-md flex items-center justify-between text-outline font-label-sm text-[11px]">

<span class="text-secondary font-semibold">T-Minus 96h</span>

<span>24 Slides</span>

</div>

</div>

<!-- Card 6: Academic Spec Docs -->

<div class="p-space-md rounded-2xl bg-surface-container/90 backdrop-blur-md shadow-lg transform rotate-1 hover:rotate-0 hover:scale-[1.02] transition-all">

<div class="flex items-center justify-between mb-space-sm">

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">IEEE Format</span>

<span class="px-2 py-0.5 rounded-full bg-tertiary-container/30 text-tertiary-fixed font-label-sm text-[11px]">Draft</span>

</div>

<h4 class="font-headline-sm text-headline-sm text-on-surface mb-2">Technical Report Spec</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2">Bibliography citations, mathematical models, and latency benchmark tables.</p>

<div class="mt-space-md flex items-center justify-between text-outline font-label-sm text-[11px]">

<span>18 Pages</span>

<span>2 Contributors</span>

</div>

</div>

</div>

</div>

<!-- STORY PHASE 2: THEN THE TEAM CONNECTS -->

<div class="mb-space-xl relative">

<div class="flex items-center justify-between gap-4 mb-space-md flex-wrap">

<div class="flex items-center gap-3">

<span class="font-headline-md text-headline-md text-primary font-bold">02</span>

<h3 class="font-headline-md text-headline-md uppercase text-on-surface tracking-wide">Then The Team Connects</h3>

</div>

<div class="px-3 py-1 rounded-full bg-primary-container/20 text-primary-fixed font-label-sm text-label-sm flex items-center gap-1.5">

<span class="w-1.5 h-1.5 rounded-full bg-primary animate-pulse"></span>

            Dynamic Neural Routing

          </div>

</div>

<div class="p-space-lg rounded-3xl bg-surface-container relative overflow-hidden shadow-2xl">

<!-- Live Interactive Tracing SVG Canvas -->

<div class="w-full relative min-h-[380px] flex flex-col justify-between">

<svg class="absolute inset-0 w-full h-full pointer-events-none" xmlns="http://www.w3.org/2000/svg">

<defs>

<lineargradient id="grad-riddhi" x1="0%" x2="100%" y1="0%" y2="100%">

<stop offset="0%" stop-color="#d0bcff" stop-opacity="0.8"></stop>

<stop offset="100%" stop-color="#a078ff" stop-opacity="0.2"></stop>

</lineargradient>

<lineargradient id="grad-anushka" x1="0%" x2="100%" y1="0%" y2="100%">

<stop offset="0%" stop-color="#f1c048" stop-opacity="0.8"></stop>

<stop offset="100%" stop-color="#b58a0f" stop-opacity="0.2"></stop>

</lineargradient>

<lineargradient id="grad-om" x1="0%" x2="100%" y1="0%" y2="100%">

<stop offset="0%" stop-color="#ffb4a9" stop-opacity="0.8"></stop>

<stop offset="100%" stop-color="#8a2219" stop-opacity="0.2"></stop>

</lineargradient>

<lineargradient id="grad-rohan" x1="0%" x2="100%" y1="0%" y2="100%">

<stop offset="0%" stop-color="#d0bcff" stop-opacity="0.8"></stop>

<stop offset="100%" stop-color="#494454" stop-opacity="0.2"></stop>

</lineargradient>

</defs>

<!-- Curving Bezier Dynamic Conduits -->

<path class="animate-[pulse_3s_ease-in-out_infinite]" d="M 120 70 C 240 70, 240 280, 360 280" fill="none" stroke="url(#grad-riddhi)" stroke-dasharray="6,4" stroke-width="2.5"></path>

<path d="M 380 70 C 460 70, 480 280, 580 280" fill="none" stroke="url(#grad-anushka)" stroke-dasharray="4,4" stroke-width="2.5"></path>

<path d="M 640 70 C 660 70, 740 280, 800 280" fill="none" stroke="url(#grad-om)" stroke-width="2.5"></path>

<path d="M 900 70 C 880 160, 960 200, 1020 280" fill="none" stroke="url(#grad-rohan)" stroke-dasharray="8,4" stroke-width="2.5"></path>

</svg>

<!-- Student Nodes Top Row -->

<div class="grid grid-cols-2 md:grid-cols-4 gap-4 relative z-10">

<!-- Student 1: Riddhi -->

<div class="flex items-center gap-3 p-3 rounded-2xl bg-surface-container-high/90 backdrop-blur-xl shadow-lg hover:scale-105 transition-transform cursor-pointer">

<div class="w-11 h-11 rounded-full bg-primary flex items-center justify-center font-headline-sm text-headline-sm text-on-primary font-bold shadow-md">R</div>

<div>

<h5 class="font-headline-sm text-headline-sm text-on-surface leading-tight">Riddhi S.</h5>

<span class="font-label-sm text-label-sm text-primary font-medium tracking-wide">Design Lead • 94%</span>

</div>

</div>

<!-- Student 2: Anushka -->

<div class="flex items-center gap-3 p-3 rounded-2xl bg-surface-container-high/90 backdrop-blur-xl shadow-lg hover:scale-105 transition-transform cursor-pointer">

<div class="w-11 h-11 rounded-full bg-tertiary flex items-center justify-center font-headline-sm text-headline-sm text-on-tertiary font-bold shadow-md">A</div>

<div>

<h5 class="font-headline-sm text-headline-sm text-on-surface leading-tight">Anushka D.</h5>

<span class="font-label-sm text-label-sm text-tertiary font-medium tracking-wide">Research &amp; Docs • 91%</span>

</div>

</div>

<!-- Student 3: Om -->

<div class="flex items-center gap-3 p-3 rounded-2xl bg-surface-container-high/90 backdrop-blur-xl shadow-lg hover:scale-105 transition-transform cursor-pointer">

<div class="w-11 h-11 rounded-full bg-secondary flex items-center justify-center font-headline-sm text-headline-sm text-on-secondary font-bold shadow-md">O</div>

<div>

<h5 class="font-headline-sm text-headline-sm text-on-surface leading-tight">Om P.</h5>

<span class="font-label-sm text-label-sm text-secondary font-medium tracking-wide">Backend Arch • 88%</span>

</div>

</div>

<!-- Student 4: Rohan -->

<div class="flex items-center gap-3 p-3 rounded-2xl bg-surface-container-high/90 backdrop-blur-xl shadow-lg hover:scale-105 transition-transform cursor-pointer">

<div class="w-11 h-11 rounded-full bg-primary-fixed flex items-center justify-center font-headline-sm text-headline-sm text-on-primary-fixed font-bold shadow-md">R</div>

<div>

<h5 class="font-headline-sm text-headline-sm text-on-surface leading-tight">Rohan K.</h5>

<span class="font-label-sm text-label-sm text-on-surface-variant font-medium tracking-wide">QA &amp; Deploy • 82%</span>

</div>

</div>

</div>

<!-- Intersecting Workstream Orbit Indicators -->

<div class="my-space-md text-center">

<span class="px-4 py-1.5 rounded-full bg-surface-container-lowest/80 text-outline text-label-sm font-label-sm uppercase tracking-wider backdrop-blur-md">

                Automated Fair-Share Load Distribution Active

              </span>

</div>

<!-- Linked Tasks Bottom Row -->

<div class="grid grid-cols-2 md:grid-cols-4 gap-4 relative z-10">

<div class="p-3 rounded-2xl bg-surface-container-low shadow-sm">

<span class="font-label-sm text-[10px] text-primary uppercase font-bold">Assigned to Riddhi</span>

<p class="font-body-md text-body-md text-on-surface font-medium truncate mt-1">Design System &amp; UI Kit</p>

<span class="font-label-sm text-label-sm text-outline">Sprint Velocity: Optimal</span>

</div>

<div class="p-3 rounded-2xl bg-surface-container-low shadow-sm">

<span class="font-label-sm text-[10px] text-tertiary uppercase font-bold">Assigned to Anushka</span>

<p class="font-body-md text-body-md text-on-surface font-medium truncate mt-1">Literature Review &amp; Spec</p>

<span class="font-label-sm text-label-sm text-outline">Draft Complete</span>

</div>

<div class="p-3 rounded-2xl bg-surface-container-low shadow-sm">

<span class="font-label-sm text-[10px] text-secondary uppercase font-bold">Assigned to Om</span>

<p class="font-body-md text-body-md text-on-surface font-medium truncate mt-1">Supabase Edge DB API</p>

<span class="font-label-sm text-label-sm text-outline">Blocker Resolved</span>

</div>

<div class="p-3 rounded-2xl bg-surface-container-low shadow-sm">

<span class="font-label-sm text-[10px] text-primary-fixed uppercase font-bold">Assigned to Rohan</span>

<p class="font-body-md text-body-md text-on-surface font-medium truncate mt-1">Load Rig &amp; CI Pipeline</p>

<span class="font-label-sm text-label-sm text-outline">Scheduled Tomorrow</span>

</div>

</div>

</div>

</div>

</div>

<!-- STORY PHASE 3: WORK BECOMES VISIBLE (Bento Live Pipeline) -->

<div class="mb-space-xl relative">

<div class="flex items-center justify-between gap-4 mb-space-md flex-wrap">

<div class="flex items-center gap-3">

<span class="font-headline-md text-headline-md text-tertiary font-bold">03</span>

<h3 class="font-headline-md text-headline-md uppercase text-on-surface tracking-wide">Work Becomes Visible</h3>

</div>

<div class="px-3 py-1 rounded-full bg-surface-container-high text-on-surface font-label-sm text-label-sm">

            High-Velocity Sprints In Progress

          </div>

</div>

<div class="grid grid-cols-1 lg:grid-cols-12 gap-space-md">

<!-- Col 7: Live Sprint Board -->

<div class="lg:col-span-7 p-space-lg rounded-3xl bg-surface-container flex flex-col justify-between shadow-xl">

<div>

<div class="flex items-center justify-between mb-space-md">

<div class="flex items-center gap-2">

<span class="material-symbols-outlined text-primary">view_kanban</span>

<h4 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Active Studio Sprint: Milestone 03</h4>

</div>

<span class="font-label-sm text-label-sm text-outline">Day 8 of 14</span>

</div>

<!-- Sprint Progress Bar -->

<div class="w-full bg-surface-container-lowest h-3 rounded-full overflow-hidden p-0.5 mb-space-md">

<div class="bg-gradient-to-r from-primary via-tertiary to-secondary h-full rounded-full w-[74%] transition-all duration-700"></div>

</div>

<!-- Kanban Micro-Columns -->

<div class="grid grid-cols-3 gap-3">

<!-- In Queue -->

<div class="p-3 rounded-2xl bg-surface-container-low flex flex-col gap-2">

<span class="font-label-sm text-label-sm text-outline uppercase font-semibold">Queue (2)</span>

<div class="p-2.5 rounded-xl bg-surface-container shadow-sm text-body-sm font-body-sm text-on-surface">Slide animations</div>

<div class="p-2.5 rounded-xl bg-surface-container shadow-sm text-body-sm font-body-sm text-on-surface">Final peer review</div>

</div>

<!-- In Progress -->

<div class="p-3 rounded-2xl bg-surface-container-low flex flex-col gap-2">

<span class="font-label-sm text-label-sm text-primary uppercase font-semibold">Active (3)</span>

<div class="p-2.5 rounded-xl bg-surface-container-high shadow-sm text-body-sm font-body-sm text-on-surface flex flex-col gap-1">

<span>Export 3D assets</span>

<span class="font-label-sm text-[10px] text-tertiary">Om &amp; Riddhi</span>

</div>

<div class="p-2.5 rounded-xl bg-surface-container-high shadow-sm text-body-sm font-body-sm text-on-surface flex flex-col gap-1">

<span>Stress endpoints</span>

<span class="font-label-sm text-[10px] text-secondary">Rohan</span>

</div>

</div>

<!-- Completed -->

<div class="p-3 rounded-2xl bg-surface-container-low flex flex-col gap-2">

<span class="font-label-sm text-label-sm text-tertiary uppercase font-semibold">Verified (6)</span>

<div class="p-2.5 rounded-xl bg-surface-container shadow-sm text-body-sm font-body-sm text-outline line-through">Architecture brief</div>

<div class="p-2.5 rounded-xl bg-surface-container shadow-sm text-body-sm font-body-sm text-outline line-through">Survey synthesis</div>

</div>

</div>

</div>

<div class="mt-space-md pt-space-sm flex items-center justify-between text-on-surface-variant font-label-sm text-label-sm">

<span class="flex items-center gap-1.5"><span class="w-2 h-2 rounded-full bg-tertiary"></span> 74% Complete</span>

<span>Zero Overdue Flags</span>

</div>

</div>

<!-- Col 5: Telemetry & Team Balance Gauge -->

<div class="lg:col-span-5 p-space-lg rounded-3xl bg-surface-container flex flex-col justify-between shadow-xl">

<div>

<div class="flex items-center justify-between mb-space-md">

<h4 class="font-headline-sm text-headline-sm text-on-surface font-semibold">Fair Load Radar</h4>

<span class="px-2.5 py-1 rounded-full bg-surface-container-highest text-tertiary font-label-sm text-label-sm font-bold">Balanced</span>

</div>

<!-- Inline SVG Donut Chart / Balance Visual -->

<div class="flex items-center justify-center my-space-sm relative">

<svg class="w-44 h-44 -rotate-90" viewbox="0 0 100 100">

<!-- Background Track -->

<circle class="text-surface-container-lowest" cx="50" cy="50" fill="none" r="38" stroke="currentColor" stroke-width="10"></circle>

<!-- Riddhi: 28% -->

<circle class="text-primary transition-all duration-1000" cx="50" cy="50" fill="none" r="38" stroke="currentColor" stroke-dasharray="66.8 172" stroke-dashoffset="0" stroke-width="10"></circle>

<!-- Anushka: 26% -->

<circle class="text-tertiary transition-all duration-1000" cx="50" cy="50" fill="none" r="38" stroke="currentColor" stroke-dasharray="62 176.8" stroke-dashoffset="-66.8" stroke-width="10"></circle>

<!-- Om: 24% -->

<circle class="text-secondary transition-all duration-1000" cx="50" cy="50" fill="none" r="38" stroke="currentColor" stroke-dasharray="57.2 181.6" stroke-dashoffset="-128.8" stroke-width="10"></circle>

<!-- Rohan: 22% -->

<circle class="text-primary-fixed transition-all duration-1000" cx="50" cy="50" fill="none" r="38" stroke="currentColor" stroke-dasharray="52.4 186.4" stroke-dashoffset="-186" stroke-width="10"></circle>

</svg>

<div class="absolute inset-0 flex flex-col items-center justify-center pointer-events-none">

<span class="font-headline-md text-headline-md font-bold text-on-surface">1.04</span>

<span class="font-label-sm text-[10px] text-outline uppercase tracking-wider">Equity Index</span>

</div>

</div>

<!-- Legend -->

<div class="grid grid-cols-2 gap-2 mt-space-sm font-label-sm text-label-sm">

<div class="flex items-center gap-2 text-on-surface">

<span class="w-2.5 h-2.5 rounded-full bg-primary"></span>

<span>Riddhi (28%)</span>

</div>

<div class="flex items-center gap-2 text-on-surface">

<span class="w-2.5 h-2.5 rounded-full bg-tertiary"></span>

<span>Anushka (26%)</span>

</div>

<div class="flex items-center gap-2 text-on-surface">

<span class="w-2.5 h-2.5 rounded-full bg-secondary"></span>

<span>Om (24%)</span>

</div>

<div class="flex items-center gap-2 text-on-surface">

<span class="w-2.5 h-2.5 rounded-full bg-primary-fixed"></span>

<span>Rohan (22%)</span>

</div>

</div>

</div>

<div class="mt-space-md p-3 rounded-2xl bg-surface-container-high/60 flex items-center justify-between text-body-sm font-body-sm text-on-surface-variant">

<span>Standard deviation: 2.1%</span>

<span class="text-tertiary font-bold">Zero Slacking Detected</span>

</div>

</div>

</div>

</div>

<!-- STORY PHASE 4: DEADLINES BECOME PREDICTABLE & CHAOS BECOMES PROGRESS -->

<div class="mb-space-xl relative">

<div class="flex items-center justify-between gap-4 mb-space-md flex-wrap">

<div class="flex items-center gap-3">

<span class="font-headline-md text-headline-md text-secondary font-bold">04</span>

<h3 class="font-headline-md text-headline-md uppercase text-on-surface tracking-wide">Deadlines Become Predictable &amp; Chaos Becomes Progress</h3>

</div>

<div class="px-3 py-1 rounded-full bg-surface-container-high text-tertiary font-label-sm text-label-sm flex items-center gap-1.5">

<span class="material-symbols-outlined text-[16px]">verified</span>

            Launch Confidence: 98.7%

          </div>

</div>

<div class="p-space-lg rounded-3xl bg-surface-container-low shadow-2xl relative overflow-hidden">

<div class="grid grid-cols-1 md:grid-cols-4 gap-space-md">

<!-- Metric 1 -->

<div class="p-space-md rounded-2xl bg-surface-container shadow-md flex flex-col justify-between">

<div>

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Burn-up Predictability</span>

<p class="font-headline-lg text-headline-lg text-primary font-bold mt-1">99.2%</p>

</div>

<p class="font-body-sm text-body-sm text-on-surface-variant mt-space-sm">Zero deadline creep over 3 weeks of continuous sprint cycles.</p>

</div>

<!-- Metric 2 -->

<div class="p-space-md rounded-2xl bg-surface-container shadow-md flex flex-col justify-between">

<div>

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Unplanned Commits</span>

<p class="font-headline-lg text-headline-lg text-tertiary font-bold mt-1">-84%</p>

</div>

<p class="font-body-sm text-body-sm text-on-surface-variant mt-space-sm">Proactive peer nudges eliminated last-minute scramble PRs.</p>

</div>

<!-- Metric 3 -->

<div class="p-space-md rounded-2xl bg-surface-container shadow-md flex flex-col justify-between">

<div>

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Collective Morale</span>

<p class="font-headline-lg text-headline-lg text-secondary font-bold mt-1">4.9/5</p>

</div>

<p class="font-body-sm text-body-sm text-on-surface-variant mt-space-sm">Self-reported studio satisfaction across all cohort members.</p>

</div>

<!-- Metric 4 -->

<div class="p-space-md rounded-2xl bg-surface-container shadow-md flex flex-col justify-between">

<div>

<span class="font-label-sm text-label-sm text-outline uppercase tracking-wider">Delivery Time to Grade</span>

<p class="font-headline-lg text-headline-lg text-on-surface font-bold mt-1">-36 hrs</p>

</div>

<p class="font-body-sm text-body-sm text-on-surface-variant mt-space-sm">Submitting ahead of scheduled faculty jury review deadline.</p>

</div>

</div>

</div>

</div>

<!-- STORY PHASE 5: PROJECT VAULT DIGITAL SHELF -->

<div class="relative">

<div class="flex items-center justify-between gap-4 mb-space-md flex-wrap">

<div class="flex items-center gap-3">

<span class="font-headline-md text-headline-md text-primary font-bold">05</span>

<h3 class="font-headline-md text-headline-md uppercase text-on-surface tracking-wide">The Interactive Project Vault</h3>

</div>

<span class="font-label-sm text-label-sm text-outline tracking-wider uppercase">Hover to inspect physical deliverables</span>

</div>

<!-- 3D Digital Shelf Container -->

<div class="p-space-lg rounded-3xl bg-surface-container-lowest shadow-2xl relative">

<div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-space-md pt-6 pb-2">

<!-- Folder 1: Research -->

<div class="group cursor-pointer flex flex-col items-center">

<div class="w-full h-44 rounded-2xl bg-surface-container-high group-hover:bg-primary-container/20 group-hover:-translate-y-4 shadow-xl transition-all duration-300 p-4 flex flex-col justify-between relative overflow-hidden">

<div class="w-10 h-2 rounded-t-lg bg-surface-container-highest group-hover:bg-primary transition-colors absolute top-0 left-4"></div>

<div class="flex justify-between items-start mt-2">

<span class="material-symbols-outlined text-primary text-[28px]">biotech</span>

<span class="px-2 py-0.5 rounded-full bg-surface-container-lowest text-primary font-label-sm text-[10px]">14 Files</span>

</div>

<div>

<span class="font-label-md text-label-md uppercase font-bold text-on-surface tracking-wider block">Research</span>

<span class="font-body-sm text-[11px] text-outline">Personas &amp; Citations</span>

</div>

</div>

<div class="w-3/4 h-2 bg-surface-container-high/40 rounded-full blur-[2px] mt-2 group-hover:w-full group-hover:blur-[4px] transition-all"></div>

</div>

<!-- Folder 2: Design -->

<div class="group cursor-pointer flex flex-col items-center">

<div class="w-full h-44 rounded-2xl bg-surface-container-high group-hover:bg-tertiary-container/20 group-hover:-translate-y-4 shadow-xl transition-all duration-300 p-4 flex flex-col justify-between relative overflow-hidden">

<div class="w-10 h-2 rounded-t-lg bg-surface-container-highest group-hover:bg-tertiary transition-colors absolute top-0 left-4"></div>

<div class="flex justify-between items-start mt-2">

<span class="material-symbols-outlined text-tertiary text-[28px]">palette</span>

<span class="px-2 py-0.5 rounded-full bg-surface-container-lowest text-tertiary font-label-sm text-[10px]">48 Canvas</span>

</div>

<div>

<span class="font-label-md text-label-md uppercase font-bold text-on-surface tracking-wider block">Design</span>

<span class="font-body-sm text-[11px] text-outline">Figma Spec v4.0</span>

</div>

</div>

<div class="w-3/4 h-2 bg-surface-container-high/40 rounded-full blur-[2px] mt-2 group-hover:w-full group-hover:blur-[4px] transition-all"></div>

</div>

<!-- Folder 3: Code -->

<div class="group cursor-pointer flex flex-col items-center">

<div class="w-full h-44 rounded-2xl bg-surface-container-high group-hover:bg-secondary-container/30 group-hover:-translate-y-4 shadow-xl transition-all duration-300 p-4 flex flex-col justify-between relative overflow-hidden">

<div class="w-10 h-2 rounded-t-lg bg-surface-container-highest group-hover:bg-secondary transition-colors absolute top-0 left-4"></div>

<div class="flex justify-between items-start mt-2">

<span class="material-symbols-outlined text-secondary text-[28px]">terminal</span>

<span class="px-2 py-0.5 rounded-full bg-surface-container-lowest text-secondary font-label-sm text-[10px]">Main [Merged]</span>

</div>

<div>

<span class="font-label-md text-label-md uppercase font-bold text-on-surface tracking-wider block">Code</span>

<span class="font-body-sm text-[11px] text-outline">NextJS + Edge API</span>

</div>

</div>

<div class="w-3/4 h-2 bg-surface-container-high/40 rounded-full blur-[2px] mt-2 group-hover:w-full group-hover:blur-[4px] transition-all"></div>

</div>

<!-- Folder 4: PPT -->

<div class="group cursor-pointer flex flex-col items-center">

<div class="w-full h-44 rounded-2xl bg-surface-container-high group-hover:bg-primary-container/20 group-hover:-translate-y-4 shadow-xl transition-all duration-300 p-4 flex flex-col justify-between relative overflow-hidden">

<div class="w-10 h-2 rounded-t-lg bg-surface-container-highest group-hover:bg-primary-fixed transition-colors absolute top-0 left-4"></div>

<div class="flex justify-between items-start mt-2">

<span class="material-symbols-outlined text-primary-fixed text-[28px]">slideshow</span>

<span class="px-2 py-0.5 rounded-full bg-surface-container-lowest text-primary-fixed font-label-sm text-[10px]">24 Slides</span>

</div>

<div>

<span class="font-label-md text-label-md uppercase font-bold text-on-surface tracking-wider block">PPT</span>

<span class="font-body-sm text-[11px] text-outline">16:9 Presentation Deck</span>

</div>

</div>

<div class="w-3/4 h-2 bg-surface-container-high/40 rounded-full blur-[2px] mt-2 group-hover:w-full group-hover:blur-[4px] transition-all"></div>

</div>

<!-- Folder 5: Submission -->

<div class="group cursor-pointer flex flex-col items-center col-span-2 sm:col-span-1">

<div class="w-full h-44 rounded-2xl bg-surface-container-high group-hover:bg-tertiary-container/30 group-hover:-translate-y-4 shadow-xl transition-all duration-300 p-4 flex flex-col justify-between relative overflow-hidden">

<div class="w-10 h-2 rounded-t-lg bg-surface-container-highest group-hover:bg-tertiary transition-colors absolute top-0 left-4"></div>

<div class="flex justify-between items-start mt-2">

<span class="material-symbols-outlined text-tertiary text-[28px]">inventory_2</span>

<span class="px-2 py-0.5 rounded-full bg-tertiary text-on-tertiary font-label-sm text-[10px] font-bold">READY</span>

</div>

<div>

<span class="font-label-md text-label-md uppercase font-bold text-on-surface tracking-wider block">Submission</span>

<span class="font-body-sm text-[11px] text-outline">Final Archive .ZIP (2.4 GB)</span>

</div>

</div>

<div class="w-3/4 h-2 bg-surface-container-high/40 rounded-full blur-[2px] mt-2 group-hover:w-full group-hover:blur-[4px] transition-all"></div>

</div>

</div>

<!-- Bottom Digital Shelf Beam -->

<div class="w-full h-3 rounded-full bg-gradient-to-r from-surface-container via-surface-container-highest to-surface-container mt-4 shadow-inner"></div>

</div>

</div>

</section>

<!-- PHOTO RICH SECTION: REAL STUDENT CREATIVE PRODUCTION -->

<section class="max-w-7xl mx-auto px-gutter-mobile lg:px-margin py-space-xl">

<div class="grid grid-cols-1 md:grid-cols-3 gap-space-md">

<!-- Photo Card 1 -->

<div class="relative rounded-3xl overflow-hidden h-96 group shadow-xl">

<img class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-700" data-alt="A focused female architecture and interaction student working inside a dimly lit creative lab at night, illuminated by the violet ambient glow of multiple high resolution curved monitors showing 3D spatial models and wireframes, cinematic editorial aesthetic, deep obsidian tones." src="https://lh3.googleusercontent.com/aida-public/AB6AXuAOn021YYV7KM9RgYAeBtPN7WACsJlaR8eW4Tq1IQ5t8XxP8FAXOu8Hfu3YJQGTDk-kM9st4NrCyyEiu-9wlOacvRVEo2bFFfFM9pSepZrXy-2Vh_J5Z46BOCPA-MVanYivS8QwWUOhTvJD9FHmuWK_9oEgYqyxe1wx7C9oGW4VdcvDeBNlI6o4koBwJ8QMC4JLpT-3z7dlfV9K9ZIMkbdV7u65q_tEU5utE-CIXOBlfPMi3aHjS7UnMw"/>

<div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/40 to-transparent p-space-md flex flex-col justify-end">

<span class="font-label-sm text-label-sm text-tertiary tracking-wider uppercase font-semibold">Studio Focus</span>

<h4 class="font-headline-sm text-headline-sm text-on-surface mt-1">Autonomous Workspaces</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2 mt-1">Everyone knows their slice. Zero synchronous micromanagement.</p>

</div>

</div>

<!-- Photo Card 2 -->

<div class="relative rounded-3xl overflow-hidden h-96 group shadow-xl">

<img class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-700" data-alt="Four diverse university design and engineering students gathered around a high-tech studio work table inspecting an illuminated physical prototype and tablet screens, golden ambient side lighting, soft violet shadows, high contrast editorial photography." src="https://lh3.googleusercontent.com/aida-public/AB6AXuBr-PHRavxbjP6flPD6VD3wF4H2lq_SBSmFostf9F18M9SigYTPHfywW1EwlYqgRIZXhy6iTJ5BqjsErmTD-k8RihHJjZUUFDUNw5a2P3CV2fiTZ5YfbKf0ZLqYSdJ2HYPK2WWEAxFt2_KXXcRSwaOFWnW_nyE-qWqf8w-jvRQPT3ijuHFZWuIkFFMSK3ce8sELrlnPRCX8GDLIPXCpgYcF0EuUa5ufelXOizSZ6W8TRXeW-2DWdY4cDw"/>

<div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/40 to-transparent p-space-md flex flex-col justify-end">

<span class="font-label-sm text-label-sm text-primary tracking-wider uppercase font-semibold">Synchronized Crit</span>

<h4 class="font-headline-sm text-headline-sm text-on-surface mt-1">Real-Time Team Orbit</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2 mt-1">Instant visibility when someone hits a technical wall or needs an asset.</p>

</div>

</div>

<!-- Photo Card 3 -->

<div class="relative rounded-3xl overflow-hidden h-96 group shadow-xl">

<img class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-700" data-alt="A male engineering student presenting an interactive spatial software dashboard on a massive projection wall to university jurors and peers, confident stance, volumetric light beams, dark chromatic aesthetic, atmospheric film still." src="https://lh3.googleusercontent.com/aida-public/AB6AXuA9ypbb8PmLDNV9ZpVWGCHp0IfBI_LpNDgrYI53-9tpDMIPt7RTqA0SOsPjrnrv1wwOmWUh2dom1jyoL8L2vWhJj0MH6S_ajVAjOPwK2i0HrWPmikiRpc-VkOfoNpM0ii8bp-PW6Juc1HatRQwzf8iEVDs0kP513ThzXhATx3D23N99T9oEbpSHLkVSS8mz_likn0OfI7XEaApLBeikn8fHmH1VS-jMiGLQqoCKD0ekxc9cabP9OuF52g"/>

<div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/40 to-transparent p-space-md flex flex-col justify-end">

<span class="font-label-sm text-label-sm text-secondary tracking-wider uppercase font-semibold">Jury Defense</span>

<h4 class="font-headline-sm text-headline-sm text-on-surface mt-1">Verified Audit Trail</h4>

<p class="font-body-sm text-body-sm text-on-surface-variant line-clamp-2 mt-1">Every commit and asset time-stamped. Transparent attribution for grading.</p>

</div>

</div>

</div>

</section>

<!-- CALL TO ACTION: FINAL ELEVATION CARRIER -->

<section class="max-w-7xl mx-auto px-gutter-mobile lg:px-margin pt-space-lg pb-space-xl">

<div class="p-space-lg lg:p-space-xl rounded-3xl bg-surface-container relative overflow-hidden shadow-2xl flex flex-col lg:flex-row items-center justify-between gap-space-lg">

<div class="absolute top-0 right-0 w-96 h-96 bg-primary/10 rounded-full blur-[100px] pointer-events-none"></div>

<div class="flex flex-col max-w-2xl relative z-10">

<span class="font-label-sm text-label-sm text-tertiary uppercase tracking-widest font-semibold mb-2">Ready to Rescue Your Semester?</span>

<h3 class="font-display-lg text-display-lg text-on-surface uppercase tracking-tight leading-tight">Build Like A Studio. Submit With Pride.</h3>

<p class="font-body-lg text-body-lg text-on-surface-variant mt-space-xs font-normal">

            Equip your squad with ProjectMate today. Free for all verified university students and design cohorts.

          </p>

</div>

<div class="flex flex-col sm:flex-row items-center gap-space-sm relative z-10 shrink-0 w-full lg:w-auto">

<button class="w-full sm:w-auto px-8 py-4 rounded-full bg-primary text-on-primary font-label-lg text-label-lg tracking-wider uppercase shadow-[0_4px_0_0_#6d3bd7,0_12px_28px_-4px_rgba(160,120,255,0.45)] hover:-translate-y-0.5 active:translate-y-1 active:shadow-[0_1px_0_0_#6d3bd7,0_4px_12px_-2px_rgba(160,120,255,0.3)] transition-all text-center" type="button">

            Launch Your Squad

          </button>

<a class="w-full sm:w-auto px-6 py-4 rounded-full bg-surface-container-high text-on-surface hover:text-primary font-label-lg text-label-lg tracking-wider uppercase transition-colors text-center" data-path="command-hub" href="#">

            View Live Hub

          </a>

</div>

</div>

</section>

</div>

</div></main><aside class="fixed bottom-6 left-0 right-0 z-40 px-gutter-mobile lg:px-margin pointer-events-none"><div class="max-w-4xl mx-auto bg-surface-container-high/90 backdrop-blur-2xl rounded-full p-2 pl-4 pr-3 flex items-center justify-between gap-space-md shadow-[0_12px_36px_rgba(0,0,0,0.6)] pointer-events-auto"><div class="flex items-center gap-space-sm"><a class="flex items-center gap-2 px-space-md py-space-xs rounded-full bg-secondary-container hover:bg-secondary text-on-secondary hover:text-on-secondary transition-all shadow-[0_4px_12px_rgba(138,34,25,0.4)]" data-path="emergency-sos" href="#"><span class="material-symbols-outlined text-[16px]">warning</span><span class="font-label-sm text-label-sm tracking-wider uppercase">SOS Mode</span></a><div class="hidden sm:flex items-center gap-2 pl-space-xs"><span class="font-label-sm text-label-sm text-on-surface-variant tracking-wider uppercase">Launch Readiness</span><span class="font-label-md text-label-md text-tertiary font-bold">87%</span><div class="w-16 h-1.5 bg-surface-container-lowest rounded-full overflow-hidden"><div class="h-full bg-tertiary rounded-full w-[87%]"></div></div></div></div><div class="flex items-center gap-space-xs flex-1 max-w-sm justify-end"><div class="relative w-full max-w-xs"><input class="w-full bg-surface-container-lowest/80 text-on-surface placeholder:text-outline text-body-sm font-body-sm rounded-full py-1.5 pl-3 pr-8 focus:outline-none focus:ring-1 focus:ring-primary" placeholder="Smart Assign command (/task @lead)..." type="text"/><button class="absolute right-1.5 top-1/2 -translate-y-1/2 text-on-surface-variant hover:text-primary transition-colors" type="button"><span class="material-symbols-outlined text-[18px]">arrow_forward</span></button></div></div></div></aside><footer class="w-full bg-surface-container-lowest py-space-lg mb-20"><div class="max-w-7xl mx-auto px-gutter-mobile lg:px-margin flex flex-col md:flex-row items-center justify-between gap-space-sm text-on-surface-variant font-label-sm text-label-sm tracking-wider uppercase"><p>PROJECTMATE © 2025 Creative Project Command Center</p><div class="flex items-center gap-space-md"><span class="hover:text-on-surface transition-colors cursor-pointer">Documentation</span><span class="hover:text-on-surface transition-colors cursor-pointer">Telemetry</span><span class="hover:text-on-surface transition-colors cursor-pointer">Studio Node v2.4</span></div></div></footer>`} />
  );
}
