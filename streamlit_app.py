import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Arbolito de Ingrid Salazar",
    page_icon="🎄",
    layout="centered"
)

st.markdown("""
    <style>
        .stApp { background-color: #07111e; }
        .block-container { padding-top: 0.5rem; padding-bottom: 0rem; max-width: 100%; }
        header, footer { visibility: hidden; }
        iframe { border: none; border-radius: 16px; }
    </style>
""", unsafe_allow_html=True)

arbolito_html = """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; -webkit-tap-highlight-color: transparent; }

  body {
    width: 100vw;
    height: 640px;
    background: radial-gradient(circle at 50% 35%, #12263f 0%, #07111e 65%, #040911 100%);
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    color: #f8fafc;
    overflow: hidden;
    position: relative;
    touch-action: none;
  }

  /* Encabezado flotante */
  .encabezado {
    position: absolute;
    top: 16px;
    left: 0;
    width: 100%;
    text-align: center;
    z-index: 5;
    pointer-events: none;
    padding: 0 12px;
  }

  .titulo {
    font-size: 24px;
    font-weight: 800;
    letter-spacing: 0.3px;
    background: linear-gradient(90deg, #fde68a, #ffffff, #fca5a5);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-shadow: 0 2px 18px rgba(253, 230, 138, 0.18);
  }

  .subtitulo {
    margin-top: 4px;
    font-size: 13px;
    color: #cbd5e1;
    opacity: 0.9;
  }

  /* Lienzo principal 3D */
  #lienzo-arbol {
    width: 100%;
    height: 100%;
    display: block;
    cursor: grab;
  }

  #lienzo-arbol:active { cursor: grabbing; }

  /* Lienzo superior para ceniza/humo */
  #lienzo-ceniza {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 30;
  }

  /* Barra inferior de acción */
  .barra-inferior {
    position: absolute;
    bottom: 18px;
    left: 0;
    width: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 8px;
    z-index: 6;
    pointer-events: none;
  }

  .pista {
    font-size: 12px;
    color: #94a3b8;
    background: rgba(7, 17, 30, 0.55);
    padding: 4px 12px;
    border-radius: 999px;
    border: 1px solid rgba(148, 163, 184, 0.2);
    backdrop-filter: blur(6px);
  }

  .btn-regalo {
    pointer-events: auto;
    background: linear-gradient(135deg, #dc2626, #991b1b);
    color: #fef3c7;
    border: 1.5px solid #f59e0b;
    padding: 11px 22px;
    border-radius: 999px;
    font-size: 14px;
    font-weight: 700;
    cursor: pointer;
    box-shadow: 0 8px 25px rgba(220, 38, 38, 0.45), 0 0 12px rgba(245, 158, 11, 0.28);
    animation: pulsoBtn 2.4s ease-in-out infinite;
    transition: transform 0.15s;
  }

  .btn-regalo:active { transform: scale(0.94); }

  @keyframes pulsoBtn {
    0%, 100% { box-shadow: 0 8px 25px rgba(220, 38, 38, 0.45), 0 0 10px rgba(245, 158, 11, 0.25); }
    50% { box-shadow: 0 8px 30px rgba(220, 38, 38, 0.72), 0 0 22px rgba(245, 158, 11, 0.55); }
  }

  /* Modal de revelación (Carbón) */
  .overlay-modal {
    position: fixed;
    inset: 0;
    background: rgba(4, 8, 16, 0.78);
    backdrop-filter: blur(8px);
    display: flex;
    justify-content: center;
    align-items: center;
    padding: 18px;
    z-index: 20;
    opacity: 0;
    pointer-events: none;
    transition: opacity 0.35s ease;
  }

  .overlay-modal.visible {
    opacity: 1;
    pointer-events: auto;
  }

  .tarjeta-carbon {
    width: 100%;
    max-width: 330px;
    background: linear-gradient(160deg, #1b2230, #10141c);
    border: 1.5px solid rgba(245, 158, 11, 0.55);
    border-radius: 24px;
    padding: 22px 20px 20px;
    text-align: center;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.75);
    transform: scale(0.82) translateY(20px);
    transition: transform 0.42s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    position: relative;
  }

  .overlay-modal.visible .tarjeta-carbon {
    transform: scale(1) translateY(0);
  }

  .etiqueta-de {
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.6px;
    text-transform: uppercase;
    color: #fde68a;
    background: rgba(245, 158, 11, 0.14);
    border: 1px solid rgba(245, 158, 11, 0.35);
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 10px;
  }

  .contenedor-svg {
    width: 160px;
    height: 135px;
    margin: 0 auto 8px;
    display: flex;
    justify-content: center;
    align-items: center;
  }

  .humo-svg {
    animation: subirHumo 2.6s ease-in-out infinite;
    transform-origin: center;
  }
  .humo-svg.h2 { animation-delay: 0.9s; }
  .humo-svg.h3 { animation-delay: 1.7s; }

  @keyframes subirHumo {
    0% { transform: translateY(6px) scale(0.8); opacity: 0; }
    40% { opacity: 0.55; }
    100% { transform: translateY(-20px) scale(1.25); opacity: 0; }
  }

  .carbon-animado {
    transition: transform 0.15s ease;
  }

  .sacudir {
    animation: sacudirRoca 0.35s ease;
  }

  @keyframes sacudirRoca {
    0%, 100% { transform: rotate(0deg); }
    25% { transform: rotate(-7deg) scale(1.04); }
    75% { transform: rotate(7deg) scale(1.04); }
  }

  .titulo-broma {
    font-size: 21px;
    font-weight: 800;
    color: #fef3c7;
    margin-bottom: 6px;
  }

  .texto-broma {
    font-size: 13.5px;
    color: #cbd5e1;
    line-height: 1.48;
    min-height: 58px;
    margin-bottom: 12px;
  }

  .caja-certificado {
    background: rgba(255, 255, 255, 0.04);
    border: 1px dashed rgba(148, 163, 184, 0.32);
    border-radius: 12px;
    padding: 8px 10px;
    font-size: 11.5px;
    color: #94a3b8;
    margin-bottom: 14px;
    text-align: left;
  }

  .caja-certificado strong { color: #e2e8f0; }

  .acciones-modal {
    display: flex;
    gap: 8px;
    justify-content: center;
  }

  .btn-sec {
    flex: 1;
    border: 1px solid rgba(148, 163, 184, 0.35);
    background: rgba(255, 255, 255, 0.06);
    color: #e2e8f0;
    padding: 9px 10px;
    border-radius: 12px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.15s, background 0.2s;
  }

  .btn-sec.ceniza {
    border-color: rgba(251, 146, 60, 0.5);
    background: rgba(251, 146, 60, 0.14);
    color: #fed7aa;
  }

  .btn-sec:active { transform: scale(0.95); }
</style>
</head>
<body>

<div class="encabezado">
  <div class="titulo">🎄 Arbolito de Ingrid Salazar</div>
  <div class="subtitulo">1 regalo esperando debajo del pino</div>
</div>

<canvas id="lienzo-arbol"></canvas>
<canvas id="lienzo-ceniza"></canvas>

<div class="barra-inferior">
  <div class="pista">Arrastra para girar • Toca el regalo</div>
  <button class="btn-regalo" id="btn-abrir" onclick="abrirRegalo()">🎁 Abrir regalo de Arturo</button>
</div>

<!-- Modal de revelación -->
<div class="overlay-modal" id="modal">
  <div class="tarjeta-carbon">
    <div class="etiqueta-de" id="etiqueta-remitente">De: Arturo • Navidad 2026</div>

    <div class="contenedor-svg">
      <svg id="svg-carbon" class="carbon-animado" viewBox="0 0 180 150" width="160" height="135" xmlns="http://www.w3.org/2000/svg">
        <!-- Humo animado -->
        <g fill="#94a3b8">
          <circle class="humo-svg h1" cx="72" cy="40" r="9"/>
          <circle class="humo-svg h2" cx="98" cy="34" r="11"/>
          <circle class="humo-svg h3" cx="116" cy="46" r="8"/>
        </g>

        <!-- Sombra en el piso -->
        <ellipse cx="90" cy="126" rx="52" ry="11" fill="rgba(0,0,0,0.55)"/>

        <!-- Cuerpo multifacetado del carbón -->
        <polygon points="44,114 34,88 54,60 88,48 124,58 144,82 138,112 104,126 68,125" fill="#171a20" stroke="#0c0e12" stroke-width="2"/>
        <!-- Facetas para dar volumen -->
        <polygon points="54,60 88,48 96,76 62,84" fill="#323844"/>
        <polygon points="88,48 124,58 118,86 96,76" fill="#232730"/>
        <polygon points="34,88 54,60 62,84 48,108" fill="#252932"/>
        <polygon points="62,84 96,76 104,112 68,125 48,108" fill="#1d2027"/>
        <polygon points="96,76 118,86 138,112 104,126 104,112" fill="#12141a"/>
        <polygon points="118,86 124,58 144,82 138,112" fill="#2d323d"/>

        <!-- Destellos/brillo mineral sutil -->
        <polyline points="56,64 87,51 94,74" fill="none" stroke="#64748b" stroke-width="1.5" opacity="0.65"/>
        <line x1="98" y1="77" x2="115" y2="85" stroke="#475569" stroke-width="1.3" opacity="0.5"/>
        <!-- Pequeña grieta tibia -->
        <polyline points="78,94 86,102 82,112" fill="none" stroke="#f97316" stroke-width="1.4" opacity="0.65"/>

        <!-- Moño rojo puesto encima con flojera para más risa -->
        <g transform="translate(88, 52) rotate(-8)">
          <path d="M0,0 C-14,-18 -30,-8 -20,4 C-14,10 -4,6 0,0 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.5"/>
          <path d="M0,0 C14,-18 30,-8 20,4 C14,10 4,6 0,0 Z" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.5"/>
          <path d="M-2,2 L-10,16 L-3,13 L0,5 Z" fill="#b91c1c"/>
          <path d="M2,2 L12,16 L5,13 L0,5 Z" fill="#dc2626"/>
          <circle cx="0" cy="0" r="5" fill="#fbbf24" stroke="#92400e" stroke-width="1.2"/>
        </g>
      </svg>
    </div>

    <div class="titulo-broma">¡Te tocó carbón! 🪨</div>
    <p class="texto-broma" id="texto-broma"></p>

    <div class="caja-certificado">
      <strong>Dictamen del Polo Norte:</strong> <span id="dictamen">Conducta 2026 en revisión</span><br>
      <strong>Peso aproximado:</strong> 450 g (100% artesanal)
    </div>

    <div class="acciones-modal">
      <button class="btn-sec ceniza" onclick="soplarCeniza()">💨 Soplar ceniza</button>
      <button class="btn-sec" onclick="cerrarModal()">🎄 Ver arbolito</button>
    </div>
  </div>
</div>

<script>
  // =========================================================
  // CONFIGURACIÓN FÁCIL DE EDITAR
  // =========================================================
  const REMITENTE = "Arturo"; // Cambia si prefieres un apodo
  const DESTINATARIA_CORTA = "Ingrid";

  const FRASES_BROMA = [
    `¡Feliz Navidad, ${DESTINATARIA_CORTA}! Santa revisó tu historial de todo el 2026 y dijo que con este carbón ya saliste bien librada. Igual se te quiere mucho, ¡pásala increíble!`,
    "Alerta del Polo Norte: entre más soples la ceniza, menos probabilidades hay de que se convierta en un iPhone.",
    "Lo bueno: nunca te va a faltar lumbre para una carne asada. ¡Feliz Navidad!",
    "Santa intentó justificar tu expediente... y terminó poniendo un moño encima del carbón."
  ];

  const DICTAMENES = [
    "Conducta 2026 en revisión",
    "Nivel de travesuras detectado",
    "Reclamaciones al 01-800-RENOS",
    "Canjeable por un abrazo real"
  ];

  let idxFrase = 0;

  // =========================================================
  // 1. CONFIGURACIÓN DE LIENZOS Y DPR
  // =========================================================
  const canvas = document.getElementById('lienzo-arbol');
  const ctx = canvas.getContext('2d');
  const cCeniza = document.getElementById('lienzo-ceniza');
  const ctxCeniza = cCeniza.getContext('2d');

  let ancho = 0, alto = 0;
  function ajustarTamano() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    ancho = window.innerWidth;
    alto = window.innerHeight;
    canvas.width = ancho * dpr;
    canvas.height = alto * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    cCeniza.width = ancho * dpr;
    cCeniza.height = alto * dpr;
    ctxCeniza.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  window.addEventListener('resize', ajustarTamano);
  ajustarTamano();

  // =========================================================
  // 2. GEOMETRÍA 3D DEL ARBOLITO, TRONCO, NIEVE Y REGALO
  // =========================================================
  const elementosArbol = [];
  const estrellasFondo = [];
  const coposNieve = [];

  // Fondo estrellado y nieve ambiental
  for (let i = 0; i < 45; i++) {
    estrellasFondo.push({
      x: Math.random(),
      y: Math.random() * 0.65,
      r: Math.random() * 1.4 + 0.5,
      fase: Math.random() * Math.PI * 2
    });
  }

  for (let i = 0; i < 55; i++) {
    coposNieve.push({
      x: Math.random(),
      y: Math.random(),
      r: Math.random() * 2.2 + 0.8,
      velY: Math.random() * 0.0011 + 0.0004,
      vaiven: Math.random() * Math.PI * 2
    });
  }

  // Base circular de nieve bajo el árbol (y = 112)
  for (let i = 0; i < 75; i++) {
    const ang = Math.random() * Math.PI * 2;
    const rad = Math.sqrt(Math.random()) * 118;
    elementosArbol.push({
      tipo: 'nieveBase',
      x: Math.cos(ang) * rad,
      y: 112 + (Math.random() - 0.5) * 3,
      z: Math.sin(ang) * rad,
      r: Math.random() * 2.8 + 1.4,
      alfa: Math.random() * 0.4 + 0.25
    });
  }

  // Tronco (y = 68 a 112)
  for (let y = 70; y <= 110; y += 5) {
    for (let a = 0; a < 8; a++) {
      const ang = (a / 8) * Math.PI * 2;
      elementosArbol.push({
        tipo: 'tronco',
        x: Math.cos(ang) * 14,
        y: y,
        z: Math.sin(ang) * 14,
        r: 4.5,
        color: a % 2 === 0 ? '#5c3a21' : '#714728'
      });
    }
  }

  // Follaje de abeto en capas cónicas escalonadas (y = -148 a +76)
  const totalAgujas = 680;
  const verdes = ['#0b522c', '#0f6b3a', '#148347', '#199953', '#12703d'];
  for (let i = 0; i < totalAgujas; i++) {
    const t = Math.pow(i / totalAgujas, 0.78); // Más puntos en la base ancha
    const nivel = (t * 4.6) % 1;
    const radioBase = 6 + t * 94;
    const radioCapa = radioBase * (0.64 + 0.42 * nivel);
    const ang = i * 2.39996 + (Math.random() - 0.5) * 0.25; // Ángulo dorado
    const profundidadRelleno = 0.72 + Math.random() * 0.28;
    const rad = radioCapa * profundidadRelleno;

    const esPuntaNevada = nivel > 0.80 && profundidadRelleno > 0.90 && Math.random() > 0.35;
    elementosArbol.push({
      tipo: 'aguja',
      x: Math.cos(ang) * rad,
      y: -146 + t * 222,
      z: Math.sin(ang) * rad,
      r: esPuntaNevada ? 2.5 : (Math.random() * 2.6 + 2.2),
      color: esPuntaNevada ? '#dbeafe' : verdes[Math.floor(Math.random() * verdes.length)]
    });
  }

  // Guirnalda dorada en espiral
  const totalGuirnalda = 110;
  for (let i = 0; i < totalGuirnalda; i++) {
    const t = i / totalGuirnalda;
    const ang = t * Math.PI * 2 * 5.2;
    const nivel = (t * 4.6) % 1;
    const rad = (7 + t * 95) * (0.76 + 0.32 * nivel) + 2;
    elementosArbol.push({
      tipo: 'guirnalda',
      x: Math.cos(ang) * rad,
      y: -136 + t * 204,
      z: Math.sin(ang) * rad,
      r: 2.1
    });
  }

  // Luces cálidas parpadeantes
  const coloresLuz = ['#fef08a', '#fed7aa', '#fca5a5', '#bae6fd', '#fde047'];
  for (let i = 0; i < 54; i++) {
    const t = (i + 0.5) / 54;
    const ang = i * 2.39996 + 1.1;
    const nivel = (t * 4.6) % 1;
    const rad = (8 + t * 94) * (0.75 + 0.34 * nivel) + 4;
    elementosArbol.push({
      tipo: 'luz',
      x: Math.cos(ang) * rad,
      y: -138 + t * 206,
      z: Math.sin(ang) * rad,
      r: 2.6,
      color: coloresLuz[i % coloresLuz.length],
      fase: Math.random() * Math.PI * 2
    });
  }

  // Esferas brillantes
  const coloresEsfera = [
    { base: '#dc2626', brillo: '#fca5a5' },
    { base: '#eab308', brillo: '#fef9c3' },
    { base: '#db2777', brillo: '#f9a8d4' },
    { base: '#2563eb', brillo: '#93c5fd' },
    { base: '#cbd5e1', brillo: '#ffffff' }
  ];
  for (let i = 0; i < 24; i++) {
    const t = 0.14 + (i / 24) * 0.80;
    const ang = i * 2.1 + 0.4;
    const nivel = (t * 4.6) % 1;
    const rad = (8 + t * 94) * (0.75 + 0.36 * nivel) + 3;
    const col = coloresEsfera[i % coloresEsfera.length];
    elementosArbol.push({
      tipo: 'esfera',
      x: Math.cos(ang) * rad,
      y: -138 + t * 204,
      z: Math.sin(ang) * rad,
      r: 5.5,
      color: col.base,
      brillo: col.brillo
    });
  }

  // Definición de la caja de regalo 3D debajo del árbol
  const REGALO = { cx: 48, cy: 93, cz: 46, h: 19 };
  const verticesCubo = [
    [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
    [-1, -1,  1], [1, -1,  1], [1, 1,  1], [-1, 1,  1]
  ].map(([vx, vy, vz]) => ({
    x: REGALO.cx + vx * REGALO.h,
    y: REGALO.cy + vy * REGALO.h,
    z: REGALO.cz + vz * REGALO.h
  }));

  const carasCubo = [
    { idx: [0, 1, 2, 3], color: '#b91c1c', esTapa: false }, // Trasera
    { idx: [4, 5, 6, 7], color: '#dc2626', esTapa: false }, // Frontal
    { idx: [0, 4, 7, 3], color: '#991b1b', esTapa: false }, // Izquierda
    { idx: [1, 5, 6, 2], color: '#ef4444', esTapa: false }, // Derecha
    { idx: [3, 2, 6, 7], color: '#7f1d1d', esTapa: false }, // Base
    { idx: [0, 1, 5, 4], color: '#ef4444', esTapa: true }   // Tapa superior
  ];

  // =========================================================
  // 3. CONTROL DE ROTACIÓN Y CLIC EN EL REGALO
  // =========================================================
  let anguloY = -0.35;
  let inclinacionX = 0.22;
  let velocidadY = 0.0085;
  let arrastrando = false;
  let ultimoX = 0, ultimoY = 0;
  let downX = 0, downY = 0;
  let distanciaArrastre = 0;
  let regaloPantalla = { x: 0, y: 0, r: 34 };
  let tiempo = 0;

  canvas.addEventListener('pointerdown', (e) => {
    const rect = canvas.getBoundingClientRect();
    arrastrando = true;
    ultimoX = downX = e.clientX - rect.left;
    ultimoY = downY = e.clientY - rect.top;
    distanciaArrastre = 0;
  });

  window.addEventListener('pointermove', (e) => {
    if (!arrastrando) return;
    const rect = canvas.getBoundingClientRect();
    const mx = e.clientX - rect.left;
    const my = e.clientY - rect.top;
    const dx = mx - ultimoX;
    const dy = my - ultimoY;
    distanciaArrastre += Math.hypot(dx, dy);

    anguloY += dx * 0.012;
    velocidadY = dx * 0.006;
    inclinacionX = Math.max(-0.02, Math.min(0.48, inclinacionX + dy * 0.004));
    ultimoX = mx;
    ultimoY = my;
  });

  canvas.addEventListener('pointerup', (e) => {
    if (!arrastrando) return;
    const rect = canvas.getBoundingClientRect();
    const ux = e.clientX - rect.left;
    const uy = e.clientY - rect.top;
    if (distanciaArrastre < 10) {
      const distRegalo = Math.hypot(ux - regaloPantalla.x, uy - regaloPantalla.y);
      if (distRegalo <= regaloPantalla.r) {
        abrirRegalo();
      }
    }
    arrastrando = false;
  });

  window.addEventListener('pointerup', () => { arrastrando = false; });

  // =========================================================
  // 4. FUNCIONES DE PROYECCIÓN Y DIBUJO
  // =========================================================
  function proyectar(x, y, z, cosY, sinY, cosX, sinX, fov, cx, cy) {
    const x1 = x * cosY - z * sinY;
    const z1 = x * sinY + z * cosY;
    const y2 = y * cosX - z1 * sinX;
    const z2 = y * sinX + z1 * cosX;
    const escala = fov / (fov + z2 + 230);
    return { x: cx + x1 * escala, y: cy + y2 * escala, z: z2, escala };
  }

  function lerp2D(a, b, t) {
    return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t };
  }

  function dibujarEstrella(x, y, radioExt) {
    const pulso = 1 + Math.sin(tiempo * 3.5) * 0.08;
    const re = radioExt * pulso;
    const ri = re * 0.44;

    // Halo dorado
    const grad = ctx.createRadialGradient(x, y, 2, x, y, re * 2.2);
    grad.addColorStop(0, 'rgba(254, 240, 138, 0.75)');
    grad.addColorStop(1, 'rgba(254, 240, 138, 0)');
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(x, y, re * 2.2, 0, Math.PI * 2);
    ctx.fill();

    ctx.beginPath();
    for (let i = 0; i < 10; i++) {
      const ang = (i * Math.PI) / 5 - Math.PI / 2;
      const r = i % 2 === 0 ? re : ri;
      const px = x + Math.cos(ang) * r;
      const py = y + Math.sin(ang) * r;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.closePath();
    ctx.fillStyle = '#fef08a';
    ctx.fill();
    ctx.strokeStyle = '#f59e0b';
    ctx.lineWidth = 1.2;
    ctx.stroke();
  }

  function dibujarCaraRegalo(pts, cara) {
    ctx.beginPath();
    ctx.moveTo(pts[0].x, pts[0].y);
    for (let i = 1; i < 4; i++) ctx.lineTo(pts[i].x, pts[i].y);
    ctx.closePath();
    ctx.fillStyle = cara.color;
    ctx.fill();
    ctx.strokeStyle = 'rgba(0,0,0,0.22)';
    ctx.lineWidth = 1;
    ctx.stroke();

    // Listón dorado vertical
    const a1 = lerp2D(pts[0], pts[1], 0.37);
    const a2 = lerp2D(pts[0], pts[1], 0.63);
    const b1 = lerp2D(pts[3], pts[2], 0.37);
    const b2 = lerp2D(pts[3], pts[2], 0.63);
    ctx.beginPath();
    ctx.moveTo(a1.x, a1.y);
    ctx.lineTo(a2.x, a2.y);
    ctx.lineTo(b2.x, b2.y);
    ctx.lineTo(b1.x, b1.y);
    ctx.closePath();
    ctx.fillStyle = '#fbbf24';
    ctx.fill();

    // Listón cruzado en la tapa superior
    if (cara.esTapa) {
      const c1 = lerp2D(pts[0], pts[3], 0.37);
      const c2 = lerp2D(pts[0], pts[3], 0.63);
      const d1 = lerp2D(pts[1], pts[2], 0.37);
      const d2 = lerp2D(pts[1], pts[2], 0.63);
      ctx.beginPath();
      ctx.moveTo(c1.x, c1.y);
      ctx.lineTo(c2.x, c2.y);
      ctx.lineTo(d2.x, d2.y);
      ctx.lineTo(d1.x, d1.y);
      ctx.closePath();
      ctx.fillStyle = '#fde047';
      ctx.fill();
    }
  }

  // =========================================================
  // 5. BUCLE PRINCIPAL DE RENDERIZADO (60 FPS)
  // =========================================================
  function animarEscena() {
    tiempo += 0.025;
    ctx.clearRect(0, 0, ancho, alto);

    // Estrellas de fondo
    for (let i = 0; i < estrellasFondo.length; i++) {
      const s = estrellasFondo[i];
      const alfa = 0.25 + 0.55 * (0.5 + 0.5 * Math.sin(tiempo * 1.4 + s.fase));
      ctx.fillStyle = `rgba(248, 250, 252, ${alfa})`;
      ctx.beginPath();
      ctx.arc(s.x * ancho, s.y * alto, s.r, 0, Math.PI * 2);
      ctx.fill();
    }

    // Rotación suave automática + inercia tras arrastrar
    if (!arrastrando) {
      anguloY += velocidadY;
      // Regresa poco a poco hacia velocidad crucero agradable
      velocidadY += (0.0085 - velocidadY) * 0.04;
    }

    const cosY = Math.cos(anguloY);
    const sinY = Math.sin(anguloY);
    const cosX = Math.cos(inclinacionX);
    const sinX = Math.sin(inclinacionX);
    const fov = 380;
    const cx = ancho / 2;
    const cy = alto / 2 + 24;

    // Resplandor ambiental suave bajo el pino
    const baseP = proyectar(0, 112, 0, cosY, sinY, cosX, sinX, fov, cx, cy);
    const gradBase = ctx.createRadialGradient(baseP.x, baseP.y, 10, baseP.x, baseP.y, 155 * baseP.escala);
    gradBase.addColorStop(0, 'rgba(226, 232, 240, 0.22)');
    gradBase.addColorStop(0.55, 'rgba(148, 163, 184, 0.08)');
    gradBase.addColorStop(1, 'rgba(7, 17, 30, 0)');
    ctx.fillStyle = gradBase;
    ctx.beginPath();
    ctx.ellipse(baseP.x, baseP.y, 160 * baseP.escala, 44 * baseP.escala, 0, 0, Math.PI * 2);
    ctx.fill();

    // Lista unificada para ordenar profundidades (Painter's Algorithm)
    const colaDibujo = [];

    for (let i = 0; i < elementosArbol.length; i++) {
      const e = elementosArbol[i];
      const p = proyectar(e.x, e.y, e.z, cosY, sinY, cosX, sinX, fov, cx, cy);
      colaDibujo.push({ ...e, sx: p.x, sy: p.y, sz: p.z, esc: p.escala });
    }

    // Proyectar vértices de la caja de regalo 3D
    const vProj = verticesCubo.map(v => proyectar(v.x, v.y, v.z, cosY, sinY, cosX, sinX, fov, cx, cy));
    const giftCenter = proyectar(REGALO.cx, REGALO.cy, REGALO.cz, cosY, sinY, cosX, sinX, fov, cx, cy);
    regaloPantalla = { x: giftCenter.x, y: giftCenter.y, r: Math.max(30, 32 * giftCenter.escala) };

    for (let i = 0; i < carasCubo.length; i++) {
      const cara = carasCubo[i];
      const pts = cara.idx.map(idx => vProj[idx]);
      const avgZ = (pts[0].z + pts[1].z + pts[2].z + pts[3].z) / 4;
      colaDibujo.push({ tipo: 'caraRegalo', pts, cara, sz: avgZ });
    }

    // Moño superior sobre el regalo
    const bowP = proyectar(REGALO.cx, REGALO.cy - REGALO.h - 3, REGALO.cz, cosY, sinY, cosX, sinX, fov, cx, cy);
    colaDibujo.push({ tipo: 'mono', sx: bowP.x, sy: bowP.y, sz: bowP.z - 2, esc: bowP.escala });

    // Estrella superior del árbol
    const starP = proyectar(0, -158, 0, cosY, sinY, cosX, sinX, fov, cx, cy);
    colaDibujo.push({ tipo: 'estrella', sx: starP.x, sy: starP.y, sz: starP.z - 5, esc: starP.escala });

    // Ordenar del fondo hacia el frente
    colaDibujo.sort((a, b) => b.sz - a.sz);

    for (let i = 0; i < colaDibujo.length; i++) {
      const item = colaDibujo[i];
      switch (item.tipo) {
        case 'nieveBase':
          ctx.fillStyle = `rgba(226, 232, 240, ${item.alfa})`;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, item.r * item.esc, 0, Math.PI * 2);
          ctx.fill();
          break;

        case 'tronco':
          ctx.fillStyle = item.color;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, item.r * item.esc, 0, Math.PI * 2);
          ctx.fill();
          break;

        case 'aguja': {
          const rad = Math.max(1.2, item.r * item.esc);
          ctx.fillStyle = item.color;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, rad, 0, Math.PI * 2);
          ctx.fill();
          break;
        }

        case 'guirnalda':
          ctx.fillStyle = 'rgba(253, 224, 71, 0.78)';
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, Math.max(1.2, item.r * item.esc), 0, Math.PI * 2);
          ctx.fill();
          break;

        case 'luz': {
          const parp = 0.45 + 0.55 * (0.5 + 0.5 * Math.sin(tiempo * 2.8 + item.fase));
          const rad = Math.max(1.4, item.r * item.esc);
          ctx.globalAlpha = 0.25 * parp;
          ctx.fillStyle = item.color;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, rad * 2.7, 0, Math.PI * 2);
          ctx.fill();
          ctx.globalAlpha = 0.9 * parp + 0.1;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, rad, 0, Math.PI * 2);
          ctx.fill();
          ctx.globalAlpha = 1;
          break;
        }

        case 'esfera': {
          const rad = Math.max(1.8, item.r * item.esc);
          const g = ctx.createRadialGradient(
            item.sx - rad * 0.3, item.sy - rad * 0.3, rad * 0.1,
            item.sx, item.sy, rad
          );
          g.addColorStop(0, item.brillo);
          g.addColorStop(1, item.color);
          ctx.fillStyle = g;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, rad, 0, Math.PI * 2);
          ctx.fill();
          break;
        }

        case 'caraRegalo':
          dibujarCaraRegalo(item.pts, item.cara);
          break;

        case 'mono': {
          const r = 7.5 * item.esc;
          ctx.fillStyle = '#fde047';
          ctx.strokeStyle = '#b45309';
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.ellipse(item.sx - r * 0.85, item.sy, r, r * 0.55, -0.45, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
          ctx.beginPath();
          ctx.ellipse(item.sx + r * 0.85, item.sy, r, r * 0.55, 0.45, 0, Math.PI * 2);
          ctx.fill();
          ctx.stroke();
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, r * 0.42, 0, Math.PI * 2);
          ctx.fillStyle = '#f59e0b';
          ctx.fill();
          break;
        }

        case 'estrella':
          dibujarEstrella(item.sx, item.sy, 17 * item.esc);
          break;
      }
    }

    // Etiqueta discreta flotando sobre el regalo cuando está al frente
    if (giftCenter.z < 18) {
      const floatY = Math.sin(tiempo * 3) * 3;
      const ly = giftCenter.y - 34 * giftCenter.escala + floatY;
      ctx.font = 'bold 11px system-ui, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillStyle = 'rgba(15, 23, 42, 0.72)';
      const texto = `De: ${REMITENTE}`;
      const tw = ctx.measureText(texto).width + 14;
      ctx.beginPath();
      ctx.roundRect(giftCenter.x - tw / 2, ly - 10, tw, 18, 9);
      ctx.fill();
      ctx.strokeStyle = 'rgba(251, 191, 36, 0.6)';
      ctx.lineWidth = 1;
      ctx.stroke();
      ctx.fillStyle = '#fef3c7';
      ctx.fillText(texto, giftCenter.x, ly + 3);
    }

    // Nieve cayendo suavemente por toda la pantalla
    for (let i = 0; i < coposNieve.length; i++) {
      const c = coposNieve[i];
      c.y += c.velY;
      c.x += Math.sin(tiempo * 0.7 + c.vaiven) * 0.0005;
      if (c.y > 1.02) { c.y = -0.02; c.x = Math.random(); }
      ctx.fillStyle = 'rgba(241, 245, 249, 0.6)';
      ctx.beginPath();
      ctx.arc(c.x * ancho, c.y * alto, c.r, 0, Math.PI * 2);
      ctx.fill();
    }

    requestAnimationFrame(animarEscena);
  }
  animarEscena();

  // =========================================================
  // 6. SISTEMA DE CENIZA, HUMO Y CHISPAS (EFECTO BROMA)
  // =========================================================
  let particulasCeniza = [];

  function lanzarExplosionCeniza(x, y, cantidad) {
    for (let i = 0; i < cantidad; i++) {
      const ang = Math.random() * Math.PI * 2;
      const vel = Math.random() * 5.2 + 1.2;
      const esBrasa = Math.random() < 0.22;
      particulasCeniza.push({
        x, y,
        vx: Math.cos(ang) * vel,
        vy: Math.sin(ang) * vel - (esBrasa ? 2.2 : 1.0),
        r: esBrasa ? Math.random() * 2.5 + 1.5 : Math.random() * 9 + 4,
        alfa: esBrasa ? 1 : 0.65,
        dec: esBrasa ? 0.024 : 0.015,
        color: esBrasa ? '#fb923c' : (Math.random() > 0.5 ? '#475569' : '#64748b'),
        esBrasa
      });
    }
  }

  function animarCeniza() {
    ctxCeniza.clearRect(0, 0, ancho, alto);
    for (let i = particulasCeniza.length - 1; i >= 0; i--) {
      const p = particulasCeniza[i];
      p.vx *= 0.96;
      p.vy += p.esBrasa ? 0.06 : -0.02;
      p.x += p.vx;
      p.y += p.vy;
      p.alfa -= p.dec;
      if (p.alfa <= 0) {
        particulasCeniza.splice(i, 1);
        continue;
      }
      ctxCeniza.globalAlpha = p.alfa;
      ctxCeniza.fillStyle = p.color;
      ctxCeniza.beginPath();
      ctxCeniza.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctxCeniza.fill();
    }
    ctxCeniza.globalAlpha = 1;
    requestAnimationFrame(animarCeniza);
  }
  animarCeniza();

  // =========================================================
  // 7. CONTROLES DEL MODAL
  // =========================================================
  const modal = document.getElementById('modal');
  const txtBroma = document.getElementById('texto-broma');
  const txtDictamen = document.getElementById('dictamen');
  const svgCarbon = document.getElementById('svg-carbon');

  function actualizarLabels() {
    document.getElementById('etiqueta-remitente').textContent = `De: ${REMITENTE} • Navidad 2026`;
    document.getElementById('btn-abrir').textContent = `🎁 Abrir regalo de ${REMITENTE}`;
  }
  actualizarLabels();

  function abrirRegalo() {
    idxFrase = 0;
    txtBroma.textContent = FRASES_BROMA[0];
    txtDictamen.textContent = DICTAMENES[0];
    modal.classList.add('visible');
    lanzarExplosionCeniza(ancho / 2, alto / 2, 42);
  }

  function soplarCeniza() {
    idxFrase = (idxFrase + 1) % FRASES_BROMA.length;
    txtBroma.textContent = FRASES_BROMA[idxFrase];
    txtDictamen.textContent = DICTAMENES[idxFrase];
    svgCarbon.classList.remove('sacudir');
    void svgCarbon.offsetWidth;
    svgCarbon.classList.add('sacudir');
    lanzarExplosionCeniza(ancho / 2, alto / 2 - 40, 32);
  }

  function cerrarModal() {
    modal.classList.remove('visible');
  }
</script>
</body>
</html>
"""

components.html(arbolito_html, height=650)