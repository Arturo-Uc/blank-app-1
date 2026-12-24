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

  /* Lienzo superior para ceniza, humo y chispas */
  #lienzo-ceniza {
    position: fixed;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 30;
  }

  /* Leyenda inferior */
  .barra-inferior {
    position: absolute;
    bottom: 22px;
    left: 0;
    width: 100%;
    display: flex;
    justify-content: center;
    z-index: 6;
    pointer-events: none;
    transition: opacity 0.45s ease;
  }

  .barra-inferior.oculta {
    opacity: 0;
  }

  .pista {
    font-size: 13px;
    font-weight: 500;
    color: #cbd5e1;
    background: rgba(7, 17, 30, 0.62);
    padding: 6px 16px;
    border-radius: 999px;
    border: 1px solid rgba(148, 163, 184, 0.28);
    backdrop-filter: blur(6px);
  }

  /* Candado y cuenta regresiva de medianoche */
  #panel-candado {
    position: fixed;
    bottom: 18px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 15;
    pointer-events: none;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2px;
    padding: 8px 18px;
    border-radius: 999px;
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid rgba(251, 191, 36, 0.45);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.45);
    color: #f8fafc;
    text-align: center;
    max-width: calc(100vw - 28px);
    transition: opacity 0.5s ease, transform 0.3s ease, background 0.4s ease, border-color 0.4s ease;
  }

  #panel-candado .candado-titulo {
    font-size: 12px;
    letter-spacing: 0.02em;
    color: #fde68a;
  }

  #panel-candado .candado-reloj {
    font-size: 18px;
    font-weight: 700;
    font-variant-numeric: tabular-nums;
    letter-spacing: 0.08em;
    color: #ffffff;
  }

  #panel-candado.abierto {
    border-color: rgba(74, 222, 128, 0.65);
    background: rgba(20, 83, 45, 0.88);
  }

  #panel-candado.oculto {
    opacity: 0;
    transform: translate(-50%, 16px);
  }

  #panel-candado.sacudir-candado {
    animation: sacudirCandado 0.45s ease;
  }

  @keyframes sacudirCandado {
    0%, 100% { transform: translateX(-50%); }
    20% { transform: translateX(calc(-50% - 8px)); }
    40% { transform: translateX(calc(-50% + 8px)); }
    60% { transform: translateX(calc(-50% - 5px)); }
    80% { transform: translateX(calc(-50% + 5px)); }
  }

  #aviso-candado {
    position: fixed;
    top: 84px;
    left: 50%;
    transform: translate(-50%, -10px);
    z-index: 28;
    pointer-events: none;
    padding: 9px 16px;
    border-radius: 12px;
    background: rgba(15, 23, 42, 0.92);
    border: 1px solid rgba(251, 191, 36, 0.5);
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
    color: #fef3c7;
    font-size: 13.5px;
    text-align: center;
    max-width: calc(100vw - 32px);
    opacity: 0;
    transition: opacity 0.25s ease, transform 0.25s ease;
  }

  #aviso-candado.visible {
    opacity: 1;
    transform: translate(-50%, 0);
  }

  /* Modal con efecto flip 3D */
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
    visibility: hidden;
    pointer-events: none;
    transition: opacity 0.35s ease, visibility 0.35s ease;
  }

  .overlay-modal.visible {
    opacity: 1;
    visibility: visible;
    pointer-events: auto;
  }

  .tarjeta-flip-wrap {
    width: 100%;
    max-width: 330px;
    perspective: 1200px;
    -webkit-perspective: 1200px;
    transform: scale(0.82) translateY(20px);
    transition: transform 0.42s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  }

  .overlay-modal.visible .tarjeta-flip-wrap {
    transform: scale(1) translateY(0);
  }

  .tarjeta-inner {
    position: relative;
    width: 100%;
    transform-style: preserve-3d;
    -webkit-transform-style: preserve-3d;
    transition: transform 0.65s cubic-bezier(0.22, 1, 0.36, 1);
  }

  .tarjeta-inner.volteada {
    transform: rotateY(180deg);
  }

  .cara-frontal,
  .cara-trasera {
    border-radius: 24px;
    backface-visibility: hidden;
    -webkit-backface-visibility: hidden;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.75);
    pointer-events: none;
  }

  /* Cara frontal: Carbón (broma) */
  .cara-frontal {
    position: relative;
    transform: rotateY(0deg) translateZ(1px);
    background: linear-gradient(160deg, #1b2230, #10141c);
    border: 1.5px solid rgba(245, 158, 11, 0.55);
    padding: 20px 20px 18px;
    text-align: center;
  }

  .overlay-modal.visible .tarjeta-inner:not(.volteada) .cara-frontal {
    pointer-events: auto;
  }

  /* Cara trasera: Cartita de Santa (mensaje personal) */
  .cara-trasera {
    position: absolute;
    inset: 0;
    transform: rotateY(180deg) translateZ(1px);
    background: linear-gradient(165deg, #fffdf7 0%, #f5ebda 100%);
    border: 1.5px solid rgba(180, 130, 62, 0.48);
    padding: 20px 22px 18px;
    display: flex;
    flex-direction: column;
    color: #3f2e21;
  }

  .overlay-modal.visible .tarjeta-inner.volteada .cara-trasera {
    pointer-events: auto;
  }

  .contenedor-svg {
    width: 165px;
    height: 138px;
    margin: 0 auto 6px;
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
    min-height: 54px;
    margin-bottom: 14px;
    white-space: pre-line;
  }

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

  .btn-carta {
    width: 100%;
    margin-top: 8px;
    border: 1px solid rgba(253, 230, 138, 0.44);
    background: rgba(253, 230, 138, 0.10);
    color: #fef3c7;
    padding: 9.5px 12px;
    border-radius: 12px;
    font-size: 12.8px;
    font-weight: 600;
    letter-spacing: 0.2px;
    cursor: pointer;
    transition: transform 0.15s, background 0.2s, border-color 0.2s;
  }

  .btn-carta:hover {
    background: rgba(253, 230, 138, 0.18);
    border-color: rgba(253, 230, 138, 0.65);
  }

  .btn-sec:active,
  .btn-carta:active,
  .btn-papel:active { transform: scale(0.96); }

  /* Estilos internos de la Cartita de Santa */
  .encabezado-carta {
    text-align: center;
    flex-shrink: 0;
  }

  .sello-carta {
    width: 38px;
    height: 38px;
    margin: 0 auto 6px;
    display: block;
  }

  .titulo-carta {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 20px;
    font-weight: 700;
    color: #5c1d1d;
    letter-spacing: 0.2px;
  }

  .divisor-carta {
    width: 56px;
    height: 1.5px;
    background: linear-gradient(90deg, transparent, #c49a52, transparent);
    margin: 9px auto 12px;
    flex-shrink: 0;
  }

  .cuerpo-carta {
    flex: 1;
    min-height: 0;
    overflow-y: auto;
    -webkit-overflow-scrolling: touch;
    touch-action: pan-y;
    padding-right: 4px;
    margin-bottom: 12px;
    font-size: 13.8px;
    line-height: 1.6;
    color: #3f2e21;
    text-align: left;
    white-space: pre-line;
    user-select: text;
    -webkit-user-select: text;
  }

  .cuerpo-carta::-webkit-scrollbar {
    width: 4px;
  }
  .cuerpo-carta::-webkit-scrollbar-thumb {
    background: rgba(160, 120, 65, 0.35);
    border-radius: 4px;
  }

  .firma-carta {
    font-family: Georgia, 'Times New Roman', serif;
    font-style: italic;
    font-size: 14px;
    color: #6b3e1f;
    text-align: right;
    margin-bottom: 14px;
    flex-shrink: 0;
  }

  .acciones-carta {
    display: flex;
    gap: 8px;
    flex-shrink: 0;
  }

  .btn-papel {
    flex: 1;
    border: 1px solid rgba(120, 82, 42, 0.35);
    background: rgba(120, 82, 42, 0.08);
    color: #4a311e;
    padding: 9px 10px;
    border-radius: 12px;
    font-size: 12.5px;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.15s, background 0.2s;
  }

  .btn-papel.arbol {
    border-color: rgba(20, 83, 45, 0.45);
    background: #14532d;
    color: #f0fdf4;
  }
</style>
</head>
<body>

<div class="encabezado">
  <div class="titulo">🎄 Arbolito de Ingrid Salazar</div>
  <div class="subtitulo" id="subtitulo-arbol">1 regalo esperando debajo del pino</div>
</div>

<canvas id="lienzo-arbol"></canvas>
<canvas id="lienzo-ceniza"></canvas>

<div class="barra-inferior" id="barra-inferior">
  <div class="pista">Toca el regalo para abrirlo</div>
</div>

<div id="aviso-candado" aria-live="polite"></div>
<div id="panel-candado" aria-live="polite">
  <div class="candado-titulo" id="candado-titulo">🔒 Tu regalo se abre a medianoche</div>
  <div class="candado-reloj" id="candado-reloj">--:--:--</div>
</div>

<!-- Modal con dos caras: Carbón (frente) y Cartita de Santa (reverso) -->
<div class="overlay-modal" id="modal">
  <div class="tarjeta-flip-wrap">
    <div class="tarjeta-inner" id="tarjeta-inner">

      <!-- Cara frontal: broma del carbón -->
      <div class="cara-frontal">
        <div class="contenedor-svg">
          <svg id="svg-carbon" class="carbon-animado" viewBox="0 0 180 150" width="165" height="138" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <radialGradient id="grad-brasa" cx="50%" cy="55%" r="50%">
                <stop offset="0%" stop-color="#f97316" stop-opacity="0.72"/>
                <stop offset="55%" stop-color="#dc2626" stop-opacity="0.28"/>
                <stop offset="100%" stop-color="#dc2626" stop-opacity="0"/>
              </radialGradient>
            </defs>

            <!-- Halo de calor cuando se sopla la ceniza -->
            <ellipse id="halo-brasa" cx="90" cy="96" rx="68" ry="44" fill="url(#grad-brasa)" opacity="0"/>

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

            <!-- Reflejo de brasa en facetas inferiores -->
            <polygon id="brasa-faceta" points="62,84 96,76 104,112 68,125 48,108" fill="#ea580c" opacity="0"/>
            <polygon id="brasa-faceta-2" points="96,76 118,86 138,112 104,126 104,112" fill="#dc2626" opacity="0"/>

            <!-- Destellos/brillo mineral sutil -->
            <polyline points="56,64 87,51 94,74" fill="none" stroke="#64748b" stroke-width="1.5" opacity="0.65"/>
            <line x1="98" y1="77" x2="115" y2="85" stroke="#475569" stroke-width="1.3" opacity="0.5"/>

            <!-- Grietas que se encienden como brasa real -->
            <g id="brasa-glow" fill="none" stroke="#dc2626" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" opacity="0">
              <polyline points="78,94 86,102 82,114 91,120"/>
              <polyline points="86,102 102,99 114,108"/>
              <polyline points="68,100 61,109 64,116"/>
              <polyline points="102,99 107,89"/>
            </g>
            <g id="brasa-mid" fill="none" stroke="#f97316" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" opacity="0.22">
              <polyline points="78,94 86,102 82,114 91,120"/>
              <polyline points="86,102 102,99 114,108"/>
              <polyline points="68,100 61,109 64,116"/>
              <polyline points="102,99 107,89"/>
            </g>
            <g id="brasa-core" fill="none" stroke="#fef08a" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" opacity="0">
              <polyline points="78,94 86,102 82,114 91,120"/>
              <polyline points="86,102 102,99 114,108"/>
              <polyline points="68,100 61,109 64,116"/>
              <polyline points="102,99 107,89"/>
            </g>

            <!-- Moño rojo puesto encima -->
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

        <div class="acciones-modal">
          <button class="btn-sec ceniza" onclick="soplarCeniza()">💨 Soplar ceniza</button>
          <button class="btn-sec" onclick="cerrarModal()">🎄 Ver arbolito</button>
        </div>
        <button class="btn-carta" onclick="voltearACarta()">📬 Leer cartita de Santa</button>
      </div>

      <!-- Cara trasera: nota personal -->
      <div class="cara-trasera">
        <div class="encabezado-carta">
          <svg class="sello-carta" viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg">
            <circle cx="24" cy="24" r="20" fill="#991b1b"/>
            <circle cx="24" cy="24" r="15.5" fill="none" stroke="#fde68a" stroke-width="1" stroke-opacity="0.65"/>
            <path d="M13 18.5h22a1.5 1.5 0 0 1 1.5 1.5v10a1.5 1.5 0 0 1-1.5 1.5H13a1.5 1.5 0 0 1-1.5-1.5V20a1.5 1.5 0 0 1 1.5-1.5z" fill="#fffdf7" fill-opacity="0.95"/>
            <path d="M12.2 19.3 24 26.8l11.8-7.5" fill="none" stroke="#991b1b" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <div class="titulo-carta" id="titulo-carta"></div>
          <div class="divisor-carta"></div>
        </div>

        <div class="cuerpo-carta" id="texto-personal"></div>
        <div class="firma-carta" id="firma-carta"></div>

        <div class="acciones-carta">
          <button class="btn-papel" onclick="volverACarbon()">← Volver</button>
          <button class="btn-papel arbol" onclick="cerrarModal()">🎄 Ver arbolito</button>
        </div>
      </div>

    </div>
  </div>
</div>

<script>
  // =========================================================
  // CONFIGURACIÓN FÁCIL DE EDITAR
  // =========================================================
  const REMITENTE = "Arturo";
  const ESCALA_ARBOL = 1.45; // Sube (ej. 1.55) o baja (ej. 1.3) para ajustar el tamaño

  // Candado de medianoche:
  // Cambia MODO_PRUEBA a true para probar una cuenta regresiva de 10 segundos.
  // IMPORTANTE: regrésalo a false antes de subirlo y enviar el link.
  const MODO_PRUEBA = false;
  const FECHA_APERTURA_MS = MODO_PRUEBA
    ? Date.now() + 10000
    : new Date("2026-12-25T00:00:00-06:00").getTime();

  // Mensaje de broma (cara del carbón):
  const MENSAJE_BROMA = `¡Feliz Navidad, Ingrid!🎄
Santa te trajo carbón porque te portaste mal😞 pero siempre tendrás otra oportunidad el siguiente año 😁.`;

  // Cartita de Santa:
  const TITULO_CARTA = "Cartita de Santa";
  const MENSAJE_PERSONAL = `Me voy a poner cursi jaja pero quiero desearte una Feliz Navidad y espero al menos haberte sacado una sonrisa, con eso ya sería un gran regalo. 
  
Espero que puedas disfrutar todo lo que tienes y que siempre encuentres algún motivo para sonreír, y si no, aquí estaré para molestarte😁.

Aún te estoy conociendo, pero sé que eres una persona que se esfuerza mucho, eres muy apasionada y honesta, y eso es de admirarse.

Solo quería aprovechar la ocasión para decírtelo y desearte nuevamente una feliz navidad. Que te la pases increíble con las personas que te rodean y espero que a Canelo también le haya tocado regalo 😊.

Te mando un abrazo enorme.
Y recuerda, ten cuidado con lo que deseas que podrías obtenerlo :).`;
  const FIRMA_CARTA = "— Tu Secret Krampus";

  // =========================================================
  // 1. AUDIO NATIVO SINTETIZADO (WEB AUDIO API, SIN MP3)
  // =========================================================
  let audioCtx = null;

  function obtenerAudio() {
    try {
      if (!audioCtx) {
        const AC = window.AudioContext || window.webkitAudioContext;
        if (AC) audioCtx = new AC();
      }
      if (audioCtx && audioCtx.state === 'suspended') {
        audioCtx.resume().catch(() => {});
      }
      return audioCtx;
    } catch (e) {
      return null;
    }
  }

  function crearRuido(ac, duracion) {
    const bufferSize = Math.floor(ac.sampleRate * duracion);
    const buffer = ac.createBuffer(1, bufferSize, ac.sampleRate);
    const data = buffer.getChannelData(0);
    for (let i = 0; i < bufferSize; i++) {
      data[i] = Math.random() * 2 - 1;
    }
    const src = ac.createBufferSource();
    src.buffer = buffer;
    return src;
  }

  function reproducirGolpeRegalo(nivel) {
    const ac = obtenerAudio();
    if (!ac) return;
    try {
      const t = ac.currentTime;
      const golpes = nivel === 2 ? [0, 0.11] : [0];
      golpes.forEach((offset, idx) => {
        const osc = ac.createOscillator();
        const gain = ac.createGain();
        osc.type = 'triangle';
        const freqIni = (nivel === 2 ? 175 : 148) + idx * 18;
        osc.frequency.setValueAtTime(freqIni, t + offset);
        osc.frequency.exponentialRampToValueAtTime(50, t + offset + 0.12);
        gain.gain.setValueAtTime(0.001, t + offset);
        gain.gain.linearRampToValueAtTime(nivel === 2 ? 0.24 : 0.18, t + offset + 0.01);
        gain.gain.exponentialRampToValueAtTime(0.001, t + offset + 0.13);
        osc.connect(gain);
        gain.connect(ac.destination);
        osc.start(t + offset);
        osc.stop(t + offset + 0.14);
      });

      const ruido = crearRuido(ac, 0.16);
      const filtro = ac.createBiquadFilter();
      filtro.type = 'bandpass';
      filtro.frequency.setValueAtTime(420, t);
      filtro.Q.setValueAtTime(1.5, t);
      const gRuido = ac.createGain();
      gRuido.gain.setValueAtTime(0.06, t);
      gRuido.gain.exponentialRampToValueAtTime(0.001, t + 0.16);
      ruido.connect(filtro);
      filtro.connect(gRuido);
      gRuido.connect(ac.destination);
      ruido.start(t);
    } catch (e) {}
  }

  function reproducirRevelacionCarbon() {
    const ac = obtenerAudio();
    if (!ac) return;
    try {
      const t = ac.currentTime;

      const pop = ac.createOscillator();
      const popGain = ac.createGain();
      pop.type = 'sine';
      pop.frequency.setValueAtTime(220, t);
      pop.frequency.exponentialRampToValueAtTime(520, t + 0.09);
      popGain.gain.setValueAtTime(0.18, t);
      popGain.gain.exponentialRampToValueAtTime(0.001, t + 0.12);
      pop.connect(popGain);
      popGain.connect(ac.destination);
      pop.start(t);
      pop.stop(t + 0.13);

      const poof = crearRuido(ac, 0.32);
      const fPoof = ac.createBiquadFilter();
      fPoof.type = 'lowpass';
      fPoof.frequency.setValueAtTime(1400, t);
      fPoof.frequency.exponentialRampToValueAtTime(280, t + 0.32);
      const gPoof = ac.createGain();
      gPoof.gain.setValueAtTime(0.14, t);
      gPoof.gain.exponentialRampToValueAtTime(0.001, t + 0.32);
      poof.connect(fPoof);
      fPoof.connect(gPoof);
      gPoof.connect(ac.destination);
      poof.start(t);

      const notas = [
        { ini: 0.24, dur: 0.22, f1: 262, f2: 247 },
        { ini: 0.48, dur: 0.42, f1: 233, f2: 192 }
      ];
      notas.forEach(n => {
        const osc = ac.createOscillator();
        const filt = ac.createBiquadFilter();
        const gain = ac.createGain();
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(n.f1, t + n.ini);
        osc.frequency.linearRampToValueAtTime(n.f2, t + n.ini + n.dur);
        filt.type = 'lowpass';
        filt.frequency.setValueAtTime(680, t + n.ini);
        filt.frequency.linearRampToValueAtTime(360, t + n.ini + n.dur);
        gain.gain.setValueAtTime(0.001, t + n.ini);
        gain.gain.linearRampToValueAtTime(0.075, t + n.ini + 0.04);
        gain.gain.exponentialRampToValueAtTime(0.001, t + n.ini + n.dur);
        osc.connect(filt);
        filt.connect(gain);
        gain.connect(ac.destination);
        osc.start(t + n.ini);
        osc.stop(t + n.ini + n.dur + 0.02);
      });
    } catch (e) {}
  }

  function reproducirSoplido(calor) {
    const ac = obtenerAudio();
    if (!ac) return;
    try {
      const t = ac.currentTime;
      const ruido = crearRuido(ac, 0.36);
      const filtro = ac.createBiquadFilter();
      filtro.type = 'bandpass';
      filtro.frequency.setValueAtTime(650 + calor * 450, t);
      filtro.frequency.exponentialRampToValueAtTime(320, t + 0.36);
      filtro.Q.setValueAtTime(1.1, t);
      const gain = ac.createGain();
      gain.gain.setValueAtTime(0.001, t);
      gain.gain.linearRampToValueAtTime(0.16, t + 0.05);
      gain.gain.exponentialRampToValueAtTime(0.001, t + 0.36);
      ruido.connect(filtro);
      filtro.connect(gain);
      gain.connect(ac.destination);
      ruido.start(t);

      if (calor > 0.3) {
        const chispas = crearRuido(ac, 0.14);
        const fAlta = ac.createBiquadFilter();
        fAlta.type = 'highpass';
        fAlta.frequency.setValueAtTime(3200, t + 0.06);
        const gAlta = ac.createGain();
        gAlta.gain.setValueAtTime(0.05 * calor, t + 0.06);
        gAlta.gain.exponentialRampToValueAtTime(0.001, t + 0.2);
        chispas.connect(fAlta);
        fAlta.connect(gAlta);
        gAlta.connect(ac.destination);
        chispas.start(t + 0.06);
      }
    } catch (e) {}
  }

  function reproducirVolteoCarta() {
    const ac = obtenerAudio();
    if (!ac) return;
    try {
      const t = ac.currentTime;
      const ruido = crearRuido(ac, 0.22);
      const filtro = ac.createBiquadFilter();
      filtro.type = 'bandpass';
      filtro.frequency.setValueAtTime(920, t);
      filtro.frequency.exponentialRampToValueAtTime(420, t + 0.22);
      filtro.Q.setValueAtTime(0.9, t);
      const gain = ac.createGain();
      gain.gain.setValueAtTime(0.001, t);
      gain.gain.linearRampToValueAtTime(0.09, t + 0.04);
      gain.gain.exponentialRampToValueAtTime(0.001, t + 0.22);
      ruido.connect(filtro);
      filtro.connect(gain);
      gain.connect(ac.destination);
      ruido.start(t);
    } catch (e) {}
  }

  function reproducirChimeEstrella() {
    const ac = obtenerAudio();
    if (!ac) return;
    try {
      const t = ac.currentTime;
      [1046.5, 1318.5, 1568].forEach((freq, i) => {
        const osc = ac.createOscillator();
        const gain = ac.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(freq, t + i * 0.06);
        gain.gain.setValueAtTime(0.001, t + i * 0.06);
        gain.gain.linearRampToValueAtTime(0.055, t + i * 0.06 + 0.015);
        gain.gain.exponentialRampToValueAtTime(0.001, t + i * 0.06 + 0.55);
        osc.connect(gain);
        gain.connect(ac.destination);
        osc.start(t + i * 0.06);
        osc.stop(t + i * 0.06 + 0.58);
      });
    } catch (e) {}
  }

  // =========================================================
  // 2. CONFIGURACIÓN DE LIENZOS Y DPR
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
  // 3. GEOMETRÍA 3D DEL ARBOLITO, TRONCO, NIEVE Y REGALO
  // =========================================================
  const elementosArbol = [];
  const estrellasFondo = [];
  const coposNieve = [];
  const estrellasFugaces = [];
  const humoCaja = [];

  for (let i = 0; i < 45; i++) {
    estrellasFondo.push({
      x: Math.random(),
      y: Math.random() * 0.65,
      r: Math.random() * 1.4 + 0.5,
      fase: Math.random() * Math.PI * 2
    });
  }

  for (let i = 0; i < 60; i++) {
    coposNieve.push({
      x: Math.random(),
      y: Math.random(),
      r: Math.random() * 2.2 + 0.8,
      velY: Math.random() * 0.0011 + 0.0004,
      vaiven: Math.random() * Math.PI * 2,
      factorViento: 0.6 + Math.random() * 0.9
    });
  }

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

  const totalAgujas = 680;
  const verdes = ['#0b522c', '#0f6b3a', '#148347', '#199953', '#12703d'];
  for (let i = 0; i < totalAgujas; i++) {
    const t = Math.pow(i / totalAgujas, 0.78);
    const nivel = (t * 4.6) % 1;
    const radioBase = 6 + t * 94;
    const radioCapa = radioBase * (0.64 + 0.42 * nivel);
    const ang = i * 2.39996 + (Math.random() - 0.5) * 0.25;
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

  const REGALO = { cx: 48, cy: 93, cz: 46, h: 19 };
  const TAPA_DESTINO = { cx: 76, cy: 106, cz: -16, rx: 0.08, ry: 1.65, rz: 0.14 };

  const verticesLocalesCubo = [
    [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
    [-1, -1,  1], [1, -1,  1], [1, 1,  1], [-1, 1,  1]
  ];

  const carasCubo = [
    { idx: [0, 1, 2, 3], color: '#b91c1c', interior: '#151922', normal: [0, 0, -1], esTapa: false },
    { idx: [4, 5, 6, 7], color: '#dc2626', interior: '#1c212c', normal: [0, 0,  1], esTapa: false },
    { idx: [0, 4, 7, 3], color: '#991b1b', interior: '#12161e', normal: [-1, 0, 0], esTapa: false },
    { idx: [1, 5, 6, 2], color: '#ef4444', interior: '#202633', normal: [ 1, 0, 0], esTapa: false },
    { idx: [3, 2, 6, 7], color: '#7f1d1d', interior: '#0d1016', normal: [0,  1, 0], esTapa: false, esBase: true },
    { idx: [0, 1, 5, 4], color: '#ef4444', interior: '#181c26', normal: [0, -1, 0], esTapa: true }
  ];

  const carbonesCaja = [
    { ox: -5, oy: 6, oz: -3, r: 6.5, c: '#1f242e' },
    { ox: 6,  oy: 8, oz: 4,  r: 5.5, c: '#292f3b' },
    { ox: -1, oy: 3, oz: 2,  r: 7.2, c: '#161a22' },
    { ox: 5,  oy: 10, oz: -6, r: 5.0, c: '#1b1f29' }
  ];

  // =========================================================
  // 4. REFERENCIAS DEL DOM (MODAL, CANDADO Y BRASA) Y ESTADO
  // =========================================================
  const modal = document.getElementById('modal');
  const tarjetaInner = document.getElementById('tarjeta-inner');
  const txtBroma = document.getElementById('texto-broma');
  const tituloCarta = document.getElementById('titulo-carta');
  const txtPersonal = document.getElementById('texto-personal');
  const firmaCarta = document.getElementById('firma-carta');
  const svgCarbon = document.getElementById('svg-carbon');

  const haloBrasa = document.getElementById('halo-brasa');
  const brasaGlow = document.getElementById('brasa-glow');
  const brasaMid = document.getElementById('brasa-mid');
  const brasaCore = document.getElementById('brasa-core');
  const brasaFaceta = document.getElementById('brasa-faceta');
  const brasaFaceta2 = document.getElementById('brasa-faceta-2');

  const subtituloArbol = document.getElementById('subtitulo-arbol');
  const barraInferior = document.getElementById('barra-inferior');
  const panelCandado = document.getElementById('panel-candado');
  const tituloCandado = document.getElementById('candado-titulo');
  const relojCandado = document.getElementById('candado-reloj');
  const avisoCandado = document.getElementById('aviso-candado');

  let particulasCeniza = [];
  let timerResetCarta = null;

  let regaloDesbloqueado = false;
  let temporizadorAviso = null;
  let temporizadorCandado = null;
  let temporizadorOcultarCandado = null;

  let anguloY = -0.35;
  let inclinacionX = 0.22;
  let velocidadY = 0.0085;
  let vientoNieve = 0;
  let arrastrando = false;
  let ultimoX = 0, ultimoY = 0;
  let distanciaArrastre = 0;
  let regaloPantalla = { x: 0, y: 0, r: 44 };
  let estrellaPantalla = { x: 0, y: 0, r: 30 };
  let tiempo = 0;

  let estadoRegalo = 'cerrado';
  let toquesRegalo = 0;
  let shakeTiempo = 0;
  let shakeIntensidad = 0;
  let progresoApertura = 0;
  let pulsoEstrellaExtra = 0;
  let calorBrasa = 0;

  canvas.addEventListener('pointerdown', (e) => {
    obtenerAudio();
    const rect = canvas.getBoundingClientRect();
    arrastrando = true;
    ultimoX = e.clientX - rect.left;
    ultimoY = e.clientY - rect.top;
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
    velocidadY = dx * 0.007;
    inclinacionX = Math.max(-0.02, Math.min(0.48, inclinacionX + dy * 0.004));
    ultimoX = mx;
    ultimoY = my;
  });

  canvas.addEventListener('pointerup', (e) => {
    if (!arrastrando) return;
    const rect = canvas.getBoundingClientRect();
    const ux = e.clientX - rect.left;
    const uy = e.clientY - rect.top;
    if (distanciaArrastre < 12) {
      const distEstrella = Math.hypot(ux - estrellaPantalla.x, uy - estrellaPantalla.y);
      const distRegalo = Math.hypot(ux - regaloPantalla.x, uy - regaloPantalla.y);
      if (distEstrella <= estrellaPantalla.r) {
        lanzarEstrellaFugaz();
      } else if (distRegalo <= regaloPantalla.r) {
        manejarToqueRegalo();
      }
    }
    arrastrando = false;
  });

  window.addEventListener('pointerup', () => { arrastrando = false; });

  // =========================================================
  // 5. FUNCIONES DE PROYECCIÓN Y DIBUJO
  // =========================================================
  function proyectar(x, y, z, cosY, sinY, cosX, sinX, fov, cx, cy) {
    const x1 = x * cosY - z * sinY;
    const z1 = x * sinY + z * cosY;
    const y2 = y * cosX - z1 * sinX;
    const z2 = y * sinX + z1 * cosX;
    const escala = (fov / (fov + z2 + 230)) * ESCALA_ARBOL;
    return { x: cx + x1 * escala, y: cy + y2 * escala, z: z2, escala };
  }

  function rotarCamara(x, y, z, cosY, sinY, cosX, sinX) {
    const x1 = x * cosY - z * sinY;
    const z1 = x * sinY + z * cosY;
    const y2 = y * cosX - z1 * sinX;
    const z2 = y * sinX + z1 * cosX;
    return { x: x1, y: y2, z: z2 };
  }

  function rotarLocal(x, y, z, rx, ry, rz) {
    const cz = Math.cos(rz), sz = Math.sin(rz);
    const x1 = x * cz - y * sz;
    const y1 = x * sz + y * cz;
    const cx = Math.cos(rx), sx = Math.sin(rx);
    const y2 = y1 * cx - z * sx;
    const z2 = y1 * sx + z * cx;
    const cy = Math.cos(ry), sy = Math.sin(ry);
    return { x: x1 * cy + z2 * sy, y: y2, z: -x1 * sy + z2 * cy };
  }

  function lerp2D(a, b, t) {
    return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t };
  }

  function dibujarEstrella(x, y, radioExt) {
    const extra = pulsoEstrellaExtra * 0.45;
    const pulso = 1 + Math.sin(tiempo * 3.5) * 0.08 + extra;
    const re = radioExt * pulso;
    const ri = re * 0.44;

    const grad = ctx.createRadialGradient(x, y, 2, x, y, re * (2.2 + extra * 1.8));
    grad.addColorStop(0, `rgba(254, 240, 138, ${Math.min(1, 0.75 + pulsoEstrellaExtra * 0.25)})`);
    grad.addColorStop(1, 'rgba(254, 240, 138, 0)');
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(x, y, re * (2.2 + extra * 1.8), 0, Math.PI * 2);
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
    ctx.fillStyle = pulsoEstrellaExtra > 0.2 ? '#ffffff' : '#fef08a';
    ctx.fill();
    ctx.strokeStyle = '#f59e0b';
    ctx.lineWidth = 1.2;
    ctx.stroke();
  }

  function dibujarCaraRegalo(pts, color, conListon, esTapa) {
    ctx.beginPath();
    ctx.moveTo(pts[0].x, pts[0].y);
    for (let i = 1; i < 4; i++) ctx.lineTo(pts[i].x, pts[i].y);
    ctx.closePath();
    ctx.fillStyle = color;
    ctx.fill();
    ctx.strokeStyle = 'rgba(0,0,0,0.25)';
    ctx.lineWidth = 1;
    ctx.stroke();

    if (!conListon) return;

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

    if (esTapa) {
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

  function lanzarEstrellaFugaz() {
    pulsoEstrellaExtra = 1.0;
    reproducirChimeEstrella();
    const irDerecha = Math.random() > 0.5;
    estrellasFugaces.push({
      x: irDerecha ? -35 : ancho + 35,
      y: alto * (0.09 + Math.random() * 0.22),
      vx: (irDerecha ? 1 : -1) * (10.5 + Math.random() * 3.5),
      vy: 2.6 + Math.random() * 1.6,
      largo: 95 + Math.random() * 45,
      vida: 1,
      dec: 0.017
    });

    for (let i = 0; i < 16; i++) {
      const ang = (Math.PI * 2 * i) / 16 + Math.random() * 0.2;
      const vel = 1.8 + Math.random() * 2.8;
      particulasCeniza.push({
        x: estrellaPantalla.x,
        y: estrellaPantalla.y,
        vx: Math.cos(ang) * vel,
        vy: Math.sin(ang) * vel,
        r: 1.8 + Math.random() * 1.8,
        alfa: 1,
        dec: 0.032,
        color: i % 2 === 0 ? '#fef08a' : '#ffffff',
        esBrasa: true
      });
    }
  }

  // =========================================================
  // 6. BUCLE PRINCIPAL DE RENDERIZADO (60 FPS)
  // =========================================================
  function animarEscena() {
    tiempo += 0.025;
    ctx.clearRect(0, 0, ancho, alto);

    if (pulsoEstrellaExtra > 0) {
      pulsoEstrellaExtra = Math.max(0, pulsoEstrellaExtra - 0.035);
    }

    for (let i = 0; i < estrellasFondo.length; i++) {
      const s = estrellasFondo[i];
      const alfa = 0.25 + 0.55 * (0.5 + 0.5 * Math.sin(tiempo * 1.4 + s.fase));
      ctx.fillStyle = `rgba(248, 250, 252, ${alfa})`;
      ctx.beginPath();
      ctx.arc(s.x * ancho, s.y * alto, s.r, 0, Math.PI * 2);
      ctx.fill();
    }

    for (let i = estrellasFugaces.length - 1; i >= 0; i--) {
      const ef = estrellasFugaces[i];
      ef.x += ef.vx;
      ef.y += ef.vy;
      ef.vida -= ef.dec;
      if (ef.vida <= 0) {
        estrellasFugaces.splice(i, 1);
        continue;
      }
      const mag = Math.hypot(ef.vx, ef.vy);
      const tx = ef.x - (ef.vx / mag) * ef.largo;
      const ty = ef.y - (ef.vy / mag) * ef.largo;
      const grad = ctx.createLinearGradient(ef.x, ef.y, tx, ty);
      grad.addColorStop(0, `rgba(255, 253, 230, ${ef.vida})`);
      grad.addColorStop(0.35, `rgba(253, 224, 71, ${ef.vida * 0.55})`);
      grad.addColorStop(1, 'rgba(253, 224, 71, 0)');
      ctx.strokeStyle = grad;
      ctx.lineWidth = 2.6;
      ctx.lineCap = 'round';
      ctx.beginPath();
      ctx.moveTo(ef.x, ef.y);
      ctx.lineTo(tx, ty);
      ctx.stroke();

      ctx.fillStyle = `rgba(255, 255, 255, ${ef.vida})`;
      ctx.beginPath();
      ctx.arc(ef.x, ef.y, 2.4, 0, Math.PI * 2);
      ctx.fill();
    }

    if (!arrastrando) {
      anguloY += velocidadY;
      velocidadY += (0.0085 - velocidadY) * 0.04;
    }

    const objetivoViento = Math.max(-0.016, Math.min(0.016, (velocidadY - 0.0085) * 0.14));
    vientoNieve += (objetivoViento - vientoNieve) * 0.12;

    let shiftX = 0, liftBox = 0, tiltZ = 0, lidHop = 0;
    if (shakeTiempo > 0) {
      shakeTiempo = Math.max(0, shakeTiempo - 0.016);
      const tNorm = shakeTiempo / 0.45;
      const osc = Math.sin(tiempo * 52) * shakeIntensidad * tNorm;
      liftBox = Math.abs(Math.sin(tiempo * 26)) * shakeIntensidad * 5.8 * tNorm;
      shiftX = osc * 4.4;
      tiltZ = osc * 0.12;
      if (toquesRegalo === 2 && estadoRegalo === 'cerrado') {
        lidHop = liftBox * 1.15;
      }
    }

    if (estadoRegalo === 'abriendo') {
      progresoApertura = Math.min(1, progresoApertura + 0.042);
      if (progresoApertura >= 1) {
        estadoRegalo = 'abierto';
      }
    }

    const cosY = Math.cos(anguloY);
    const sinY = Math.sin(anguloY);
    const cosX = Math.cos(inclinacionX);
    const sinX = Math.sin(inclinacionX);
    const fov = 380;
    const cx = ancho / 2;
    const cy = alto / 2 + 18;

    const baseP = proyectar(0, 112, 0, cosY, sinY, cosX, sinX, fov, cx, cy);
    const gradBase = ctx.createRadialGradient(baseP.x, baseP.y, 10, baseP.x, baseP.y, 155 * baseP.escala);
    gradBase.addColorStop(0, 'rgba(226, 232, 240, 0.22)');
    gradBase.addColorStop(0.55, 'rgba(148, 163, 184, 0.08)');
    gradBase.addColorStop(1, 'rgba(7, 17, 30, 0)');
    ctx.fillStyle = gradBase;
    ctx.beginPath();
    ctx.ellipse(baseP.x, baseP.y, 160 * baseP.escala, 44 * baseP.escala, 0, 0, Math.PI * 2);
    ctx.fill();

    const colaDibujo = [];

    for (let i = 0; i < elementosArbol.length; i++) {
      const e = elementosArbol[i];
      const p = proyectar(e.x, e.y, e.z, cosY, sinY, cosX, sinX, fov, cx, cy);
      colaDibujo.push({ ...e, sx: p.x, sy: p.y, sz: p.z, esc: p.escala });
    }

    const vBoxWorld = verticesLocalesCubo.map(([vx, vy, vz]) => {
      const lx = vx * REGALO.h;
      const ly = REGALO.cy + vy * REGALO.h - 112;
      const lz = vz * REGALO.h;
      const cT = Math.cos(tiltZ), sT = Math.sin(tiltZ);
      const rx = lx * cT - ly * sT;
      const ry = lx * sT + ly * cT;
      return {
        x: REGALO.cx + rx + shiftX,
        y: 112 + ry - liftBox,
        z: REGALO.cz + lz
      };
    });

    const vBoxProj = vBoxWorld.map(v => proyectar(v.x, v.y, v.z, cosY, sinY, cosX, sinX, fov, cx, cy));
    const giftCenter = proyectar(REGALO.cx + shiftX, REGALO.cy - liftBox, REGALO.cz, cosY, sinY, cosX, sinX, fov, cx, cy);
    regaloPantalla = { x: giftCenter.x, y: giftCenter.y, r: Math.max(44, 44 * giftCenter.escala) };

    const mostrarTapaSeparada = (estadoRegalo !== 'cerrado') || (toquesRegalo === 2 && shakeTiempo > 0.02);

    for (let i = 0; i < carasCubo.length; i++) {
      const cara = carasCubo[i];
      if (mostrarTapaSeparada && cara.esTapa) continue;

      const pts = cara.idx.map(idx => vBoxProj[idx]);
      const avgZ = (pts[0].z + pts[1].z + pts[2].z + pts[3].z) / 4;

      if (!mostrarTapaSeparada) {
        colaDibujo.push({ tipo: 'caraRegalo', pts, color: cara.color, conListon: !cara.esBase, esTapa: cara.esTapa, sz: avgZ });
      } else {
        const wpts = cara.idx.map(idx => vBoxWorld[idx]);
        const fcx = (wpts[0].x + wpts[1].x + wpts[2].x + wpts[3].x) / 4;
        const fcy = (wpts[0].y + wpts[1].y + wpts[2].y + wpts[3].y) / 4;
        const fcz = (wpts[0].z + wpts[1].z + wpts[2].z + wpts[3].z) / 4;
        const fRot = rotarCamara(fcx, fcy, fcz, cosY, sinY, cosX, sinX);
        const nRot = rotarCamara(cara.normal[0], cara.normal[1], cara.normal[2], cosY, sinY, cosX, sinX);
        const camDot = nRot.x * (-fRot.x) + nRot.y * (-fRot.y) + nRot.z * (-(fov + 230) - fRot.z);

        if (cara.esBase) {
          colaDibujo.push({ tipo: 'caraRegalo', pts, color: cara.interior, conListon: false, esTapa: false, sz: avgZ + 1.5 });
        } else if (camDot > 0) {
          colaDibujo.push({ tipo: 'caraRegalo', pts, color: cara.color, conListon: true, esTapa: false, sz: avgZ - 0.6 });
        } else {
          colaDibujo.push({ tipo: 'caraRegalo', pts, color: cara.interior, conListon: false, esTapa: false, sz: avgZ + 0.8 });
        }
      }
    }

    if (estadoRegalo !== 'cerrado') {
      carbonesCaja.forEach(c => {
        const cp = proyectar(REGALO.cx + c.ox, REGALO.cy + c.oy, REGALO.cz + c.oz, cosY, sinY, cosX, sinX, fov, cx, cy);
        colaDibujo.push({ tipo: 'carbonCaja', sx: cp.x, sy: cp.y, r: c.r * cp.escala, color: c.c, sz: giftCenter.z });
      });
    }

    if (mostrarTapaSeparada) {
      let lcx, lcy, lcz, lrx, lry, lrz;
      if (estadoRegalo === 'cerrado') {
        lcx = REGALO.cx + shiftX;
        lcy = REGALO.cy - REGALO.h - liftBox - lidHop;
        lcz = REGALO.cz;
        lrx = 0.04;
        lry = 0;
        lrz = tiltZ * 1.3;
      } else {
        const e = 1 - Math.pow(1 - progresoApertura, 3);
        const arc = Math.sin(progresoApertura * Math.PI) * 58;
        lcx = REGALO.cx + (TAPA_DESTINO.cx - REGALO.cx) * e;
        lcy = (REGALO.cy - REGALO.h) + (TAPA_DESTINO.cy - (REGALO.cy - REGALO.h)) * e - arc;
        lcz = REGALO.cz + (TAPA_DESTINO.cz - REGALO.cz) * e;
        lrx = TAPA_DESTINO.rx * e;
        lry = TAPA_DESTINO.ry * e;
        lrz = Math.sin(progresoApertura * Math.PI) * 0.55 + TAPA_DESTINO.rz * e;
      }

      const lh = 20.5, lg = 3.2;
      const vLidProj = verticesLocalesCubo.map(([vx, vy, vz]) => {
        const r = rotarLocal(vx * lh, vy * lg, vz * lh, lrx, lry, lrz);
        return proyectar(lcx + r.x, lcy + r.y, lcz + r.z, cosY, sinY, cosX, sinX, fov, cx, cy);
      });

      for (let i = 0; i < carasCubo.length; i++) {
        const cara = carasCubo[i];
        const pts = cara.idx.map(idx => vLidProj[idx]);
        const avgZ = (pts[0].z + pts[1].z + pts[2].z + pts[3].z) / 4;
        const col = cara.esBase ? '#1c212c' : cara.color;
        colaDibujo.push({ tipo: 'caraRegalo', pts, color: col, conListon: !cara.esBase, esTapa: cara.esTapa, sz: avgZ });
      }

      const bowLocal = rotarLocal(0, -lg - 2.6, 0, lrx, lry, lrz);
      const bowP = proyectar(lcx + bowLocal.x, lcy + bowLocal.y, lcz + bowLocal.z, cosY, sinY, cosX, sinX, fov, cx, cy);
      colaDibujo.push({ tipo: 'mono', sx: bowP.x, sy: bowP.y, sz: bowP.z - 2, esc: bowP.escala });
    } else {
      const bowLocal = {
        x: REGALO.cx + shiftX + Math.sin(tiltZ) * (REGALO.h + 22),
        y: 112 - liftBox - Math.cos(tiltZ) * (REGALO.h + 22),
        z: REGALO.cz
      };
      const bowP = proyectar(bowLocal.x, bowLocal.y, bowLocal.z, cosY, sinY, cosX, sinX, fov, cx, cy);
      colaDibujo.push({ tipo: 'mono', sx: bowP.x, sy: bowP.y, sz: bowP.z - 2, esc: bowP.escala });
    }

    if (estadoRegalo === 'abierto' && Math.random() < 0.095 && humoCaja.length < 36) {
      humoCaja.push({
        x: REGALO.cx + (Math.random() - 0.5) * 10,
        y: REGALO.cy - REGALO.h + 4,
        z: REGALO.cz + (Math.random() - 0.5) * 10,
        vx: (Math.random() - 0.5) * 0.22,
        vy: 0.42 + Math.random() * 0.35,
        vz: (Math.random() - 0.5) * 0.22,
        r: 3.4 + Math.random() * 2.4,
        alfa: 0.36,
        dec: 0.0042,
        fase: Math.random() * Math.PI * 2
      });
    }

    for (let i = humoCaja.length - 1; i >= 0; i--) {
      const h = humoCaja[i];
      h.x += h.vx + Math.sin(tiempo * 2.2 + h.fase) * 0.14;
      h.y -= h.vy;
      h.z += h.vz;
      h.r += 0.09;
      h.alfa -= h.dec;
      if (h.alfa <= 0) {
        humoCaja.splice(i, 1);
        continue;
      }
      const hp = proyectar(h.x, h.y, h.z, cosY, sinY, cosX, sinX, fov, cx, cy);
      colaDibujo.push({ tipo: 'humoCaja', sx: hp.x, sy: hp.y, r: h.r * hp.escala, alfa: h.alfa, sz: hp.z - 1 });
    }

    const starP = proyectar(0, -158, 0, cosY, sinY, cosX, sinX, fov, cx, cy);
    estrellaPantalla = { x: starP.x, y: starP.y, r: Math.max(28, 28 * starP.escala) };
    colaDibujo.push({ tipo: 'estrella', sx: starP.x, sy: starP.y, sz: starP.z - 5, esc: starP.escala });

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
          dibujarCaraRegalo(item.pts, item.color, item.conListon, item.esTapa);
          break;

        case 'carbonCaja':
          ctx.fillStyle = item.color;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, Math.max(2, item.r), 0, Math.PI * 2);
          ctx.fill();
          break;

        case 'humoCaja':
          ctx.fillStyle = `rgba(148, 163, 184, ${item.alfa})`;
          ctx.beginPath();
          ctx.arc(item.sx, item.sy, Math.max(1.5, item.r), 0, Math.PI * 2);
          ctx.fill();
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

    if (giftCenter.z < 18 && estadoRegalo === 'cerrado') {
      const floatY = Math.sin(tiempo * 3) * 3;
      const ly = giftCenter.y - 36 * giftCenter.escala + floatY - lidHop * giftCenter.escala;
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

    const intensidadViento = Math.abs(vientoNieve);
    for (let i = 0; i < coposNieve.length; i++) {
      const c = coposNieve[i];
      c.y += c.velY + intensidadViento * 0.08;
      c.x += Math.sin(tiempo * 0.7 + c.vaiven) * 0.0005 + vientoNieve * c.factorViento;
      if (c.y > 1.02) { c.y = -0.02; c.x = Math.random(); }
      if (c.x > 1.03) c.x = -0.03;
      if (c.x < -0.03) c.x = 1.03;

      const px = c.x * ancho;
      const py = c.y * alto;
      if (intensidadViento > 0.0022) {
        const dx = vientoNieve * c.factorViento * ancho * 1.4;
        ctx.strokeStyle = 'rgba(241, 245, 249, 0.62)';
        ctx.lineWidth = c.r * 0.9;
        ctx.lineCap = 'round';
        ctx.beginPath();
        ctx.moveTo(px - dx, py - 2);
        ctx.lineTo(px, py);
        ctx.stroke();
      } else {
        ctx.fillStyle = 'rgba(241, 245, 249, 0.6)';
        ctx.beginPath();
        ctx.arc(px, py, c.r, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    requestAnimationFrame(animarEscena);
  }

  // =========================================================
  // 7. SISTEMA DE CENIZA, HUMO, CHISPAS Y BRASA VIVA
  // =========================================================
  function actualizarBrasaVisual() {
    const parpadeo = 0.88 + 0.12 * Math.sin(tiempo * 9.5) * Math.cos(tiempo * 4.8);
    const h = Math.min(1, calorBrasa * parpadeo);
    haloBrasa.setAttribute('opacity', (h * 0.92).toFixed(3));
    brasaGlow.setAttribute('opacity', (h * 0.85).toFixed(3));
    brasaMid.setAttribute('opacity', (0.22 + h * 0.78).toFixed(3));
    brasaCore.setAttribute('opacity', Math.max(0, (h - 0.12) * 1.12).toFixed(3));
    brasaFaceta.setAttribute('opacity', (h * 0.36).toFixed(3));
    brasaFaceta2.setAttribute('opacity', (h * 0.28).toFixed(3));
  }

  function lanzarExplosionCeniza(x, y, cantidad, calorExtra = 0) {
    for (let i = 0; i < cantidad; i++) {
      const ang = Math.random() * Math.PI * 2;
      const vel = Math.random() * 5.2 + 1.2;
      const probBrasa = 0.22 + calorExtra * 0.38;
      const esBrasa = Math.random() < probBrasa;
      const colorBrasa = Math.random() < calorExtra ? '#fde047' : (Math.random() > 0.35 ? '#fb923c' : '#ef4444');
      particulasCeniza.push({
        x, y,
        vx: Math.cos(ang) * vel,
        vy: Math.sin(ang) * vel - (esBrasa ? 2.4 : 1.0),
        r: esBrasa ? Math.random() * 2.5 + 1.3 : Math.random() * 9 + 4,
        alfa: esBrasa ? 1 : 0.65,
        dec: esBrasa ? 0.022 : 0.015,
        color: esBrasa ? colorBrasa : (Math.random() > 0.5 ? '#475569' : '#64748b'),
        esBrasa
      });
    }
  }

  function lanzarPolvoCaja(x, y, cantidad) {
    for (let i = 0; i < cantidad; i++) {
      const ang = -Math.PI * 0.1 - Math.random() * Math.PI * 0.8;
      const vel = Math.random() * 3.0 + 1.0;
      particulasCeniza.push({
        x: x + (Math.random() - 0.5) * 28,
        y: y + (Math.random() - 0.5) * 14,
        vx: Math.cos(ang) * vel,
        vy: Math.sin(ang) * vel - 0.5,
        r: Math.random() * 5 + 2.5,
        alfa: 0.58,
        dec: 0.025,
        color: Math.random() > 0.45 ? '#e2e8f0' : '#94a3b8',
        esBrasa: false
      });
    }
  }

  function animarCeniza() {
    ctxCeniza.clearRect(0, 0, ancho, alto);

    const enCarta = tarjetaInner.classList.contains('volteada');

    if (calorBrasa > 0) {
      calorBrasa = Math.max(0, calorBrasa - 0.0026);
      actualizarBrasaVisual();
      if (!enCarta && calorBrasa > 0.35 && modal.classList.contains('visible') && Math.random() < calorBrasa * 0.25) {
        particulasCeniza.push({
          x: ancho / 2 + (Math.random() - 0.5) * 44,
          y: alto / 2 - 42 + (Math.random() - 0.5) * 16,
          vx: (Math.random() - 0.5) * 1.1,
          vy: -(1.4 + Math.random() * 1.6),
          r: Math.random() * 1.9 + 1.0,
          alfa: 0.92,
          dec: 0.026,
          color: Math.random() > 0.4 ? '#fde047' : '#fb923c',
          esBrasa: true
        });
      }
    }

    for (let i = particulasCeniza.length - 1; i >= 0; i--) {
      const p = particulasCeniza[i];
      p.vx *= 0.96;
      p.vy += p.esBrasa ? 0.055 : -0.02;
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

  // =========================================================
  // 8. CANDADO Y CUENTA REGRESIVA DE MEDIANOCHE
  // =========================================================
  function dosDigitos(n) {
    return String(Math.max(0, n)).padStart(2, '0');
  }

  function calcularRestante() {
    return Math.max(0, FECHA_APERTURA_MS - Date.now());
  }

  function formatearTiempo(ms) {
    const totalSeg = Math.ceil(ms / 1000);
    const horas = Math.floor(totalSeg / 3600);
    const minutos = Math.floor((totalSeg % 3600) / 60);
    const segundos = totalSeg % 60;
    return dosDigitos(horas) + ':' + dosDigitos(minutos) + ':' + dosDigitos(segundos);
  }

  function regaloBloqueado() {
    return calcularRestante() > 0;
  }

  function mostrarAvisoCandado() {
    const ms = calcularRestante();
    const totalMin = Math.ceil(ms / 60000);
    let mensaje = 'Todavía no es hora 🎅 Faltan ' + formatearTiempo(ms);
    if (totalMin <= 1) {
      mensaje = '¡Ya casi! Falta menos de un minuto 🎁';
    }

    if (avisoCandado) {
      avisoCandado.textContent = mensaje;
      avisoCandado.classList.add('visible');
      clearTimeout(temporizadorAviso);
      temporizadorAviso = setTimeout(() => {
        avisoCandado.classList.remove('visible');
      }, 2600);
    }

    if (panelCandado) {
      panelCandado.classList.remove('sacudir-candado');
      void panelCandado.offsetWidth;
      panelCandado.classList.add('sacudir-candado');
    }
  }

  function actualizarCandado() {
    if (!panelCandado || !tituloCandado || !relojCandado) return;

    const restante = calcularRestante();

    if (restante > 0) {
      regaloDesbloqueado = false;
      tituloCandado.textContent = '🔒 Tu regalo se abre a medianoche';
      relojCandado.textContent = formatearTiempo(restante);
      if (subtituloArbol) subtituloArbol.textContent = '1 regalo esperando la medianoche';
      if (barraInferior) barraInferior.classList.add('oculta');
      return;
    }

    if (temporizadorCandado) {
      clearInterval(temporizadorCandado);
      temporizadorCandado = null;
    }

    if (!regaloDesbloqueado) {
      regaloDesbloqueado = true;
      if (subtituloArbol) subtituloArbol.textContent = '1 regalo esperando debajo del pino';

      if (panelCandado.dataset.esperando === '1') {
        panelCandado.classList.add('abierto');
        tituloCandado.textContent = '🎄 ¡Ya es Navidad!';
        relojCandado.textContent = 'Toca tu regalo 🎁';
        clearTimeout(temporizadorOcultarCandado);
        temporizadorOcultarCandado = setTimeout(() => {
          panelCandado.classList.add('oculto');
          if (barraInferior) barraInferior.classList.remove('oculta');
        }, 5500);
      } else {
        panelCandado.style.display = 'none';
        if (barraInferior) barraInferior.classList.remove('oculta');
      }
    }
  }

  if (panelCandado) {
    if (regaloBloqueado()) {
      panelCandado.dataset.esperando = '1';
      actualizarCandado();
      temporizadorCandado = setInterval(actualizarCandado, 250);
    } else {
      actualizarCandado();
    }
  }

  // =========================================================
  // 9. CONTROLES DEL MODAL, FLIP Y SECUENCIA DE APERTURA
  // =========================================================
  function mostrarModalCarbon() {
    clearTimeout(timerResetCarta);
    txtBroma.textContent = MENSAJE_BROMA;
    tituloCarta.textContent = TITULO_CARTA;
    txtPersonal.textContent = MENSAJE_PERSONAL;
    firmaCarta.textContent = FIRMA_CARTA;
    tarjetaInner.classList.remove('volteada');
    modal.classList.add('visible');
    lanzarExplosionCeniza(ancho / 2, alto / 2, 42, 0.25);
  }

  function manejarToqueRegalo() {
    if (regaloBloqueado()) {
      mostrarAvisoCandado();
      shakeTiempo = 0.25;
      shakeIntensidad = 0.5;
      reproducirGolpeRegalo(1);
      return;
    }

    if (estadoRegalo === 'abriendo') return;

    if (panelCandado && !panelCandado.classList.contains('oculto') && panelCandado.style.display !== 'none') {
      clearTimeout(temporizadorOcultarCandado);
      panelCandado.classList.add('oculto');
      if (barraInferior) barraInferior.classList.remove('oculta');
    }

    if (estadoRegalo === 'abierto') {
      reproducirRevelacionCarbon();
      mostrarModalCarbon();
      return;
    }

    toquesRegalo++;
    if (toquesRegalo === 1) {
      shakeTiempo = 0.45;
      shakeIntensidad = 1.0;
      reproducirGolpeRegalo(1);
      lanzarPolvoCaja(regaloPantalla.x, regaloPantalla.y, 10);
    } else if (toquesRegalo === 2) {
      shakeTiempo = 0.45;
      shakeIntensidad = 1.65;
      reproducirGolpeRegalo(2);
      lanzarPolvoCaja(regaloPantalla.x, regaloPantalla.y - 10, 18);
    } else {
      estadoRegalo = 'abriendo';
      progresoApertura = 0;
      reproducirRevelacionCarbon();
      lanzarExplosionCeniza(regaloPantalla.x, regaloPantalla.y - 12, 30, 0.15);
      setTimeout(mostrarModalCarbon, 380);
    }
  }

  function soplarCeniza() {
    if (!modal.classList.contains('visible') || tarjetaInner.classList.contains('volteada')) return;
    calorBrasa = Math.min(1, calorBrasa + 0.40);
    actualizarBrasaVisual();
    reproducirSoplido(calorBrasa);
    svgCarbon.classList.remove('sacudir');
    void svgCarbon.offsetWidth;
    svgCarbon.classList.add('sacudir');
    lanzarExplosionCeniza(ancho / 2, alto / 2 - 40, 34, calorBrasa);
  }

  function voltearACarta() {
    if (!modal.classList.contains('visible')) return;
    clearTimeout(timerResetCarta);
    particulasCeniza.length = 0;
    tarjetaInner.classList.add('volteada');
    reproducirVolteoCarta();
  }

  function volverACarbon() {
    if (!modal.classList.contains('visible')) return;
    clearTimeout(timerResetCarta);
    tarjetaInner.classList.remove('volteada');
    reproducirVolteoCarta();
  }

  function cerrarModal() {
    modal.classList.remove('visible');
    clearTimeout(timerResetCarta);
    timerResetCarta = setTimeout(() => {
      tarjetaInner.classList.remove('volteada');
    }, 380);
  }

  // Iniciar ambos bucles ya que todas las referencias están listas
  animarEscena();
  animarCeniza();
</script>
</body>
</html>
"""

components.html(arbolito_html, height=650)