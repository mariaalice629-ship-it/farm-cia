index_html = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Convite de Formatura - Maria Alice Ramos</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400&family=Great+Vibes&family=Montserrat:wght@300;400;500;600&display=swap" rel="stylesheet">
  <script src="https://unpkg.com/lucide@latest"></script>
  <style>
    :root {
      --gold-light: #f3e5ab;
      --gold: #c9a24b;
      --gold-dark: #9c7a2c;
      --ivory: #fdfbf7;
      --paper: #f9f5ee;
    }

    body {
      font-family: 'Montserrat', sans-serif;
      background-color: var(--ivory);
      color: #4a3f35;
      overflow-x: hidden;
    }

    .font-cursive {
      font-family: 'Great Vibes', cursive;
    }

    .font-serif-elegant {
      font-family: 'Cormorant Garamond', serif;
    }

    .floral-paper {
      background-color: var(--paper);
      background-image:
        radial-gradient(circle at 20% 20%, rgba(201, 162, 75, 0.06) 0%, transparent 45%),
        radial-gradient(circle at 80% 30%, rgba(201, 162, 75, 0.05) 0%, transparent 40%),
        radial-gradient(circle at 40% 80%, rgba(201, 162, 75, 0.06) 0%, transparent 45%),
        url("data:image/svg+xml,%3Csvg width='120' height='120' viewBox='0 0 120 120' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' stroke='%23c9a24b' stroke-opacity='0.11' stroke-width='1'%3E%3Cpath d='M60 20c8 12 8 24 0 36-8-12-8-24 0-36zm0 44c8 12 8 24 0 36-8-12-8-24 0-36zM20 60c12-8 24-8 36 0-12 8-24 8-36 0zm44 0c12-8 24-8 36 0-12 8-24 8-36 0z'/%3E%3Ccircle cx='60' cy='60' r='5'/%3E%3Cpath d='M32 32c10 4 16 10 20 20-10-4-16-10-20-20zm56 0c-4 10-10 16-20 20 4-10 10-16 20-20zM32 88c10-4 16-10 20-20-10 4-16 10-20 20zm56 0c-4-10-10-16-20-20 4 10 10 16 20 20z'/%3E%3C/g%3E%3C/svg%3E");
    }

    .text-gold-gradient {
      background: linear-gradient(135deg, #b88b32 0%, #e5c77b 45%, #a67c2e 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }

    .bg-gold-gradient {
      background: linear-gradient(135deg, #b88b32 0%, #e5c77b 50%, #9c7a2c 100%);
    }

    .border-gold {
      border-color: rgba(201, 162, 75, 0.45);
    }

    #envelope-overlay {
      position: fixed;
      inset: 0;
      z-index: 50;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: opacity 0.9s ease, visibility 0.9s ease;
    }

    #envelope-overlay.opened {
      opacity: 0;
      visibility: hidden;
      pointer-events: none;
    }

    .envelope-container {
      position: relative;
      width: min(92vw, 420px);
      height: 560px;
      perspective: 1200px;
      cursor: pointer;
    }

    .envelope-body {
      position: relative;
      width: 100%;
      height: 100%;
      border-radius: 18px;
      box-shadow: 0 25px 60px rgba(80, 60, 20, 0.22), inset 0 0 0 1px rgba(201, 162, 75, 0.35);
      overflow: hidden;
    }

    .envelope-flap {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 52%;
      background: linear-gradient(180deg, #fffdf9 0%, #f5efe4 100%);
      clip-path: polygon(0 0, 100% 0, 50% 100%);
      transform-origin: top center;
      transition: transform 0.9s cubic-bezier(0.4, 0, 0.2, 1);
      z-index: 3;
      filter: drop-shadow(0 8px 16px rgba(130, 100, 40, 0.16));
    }

    .envelope-container.opening .envelope-flap {
      transform: rotateX(180deg);
    }

    .wax-seal {
      position: absolute;
      top: 48%;
      left: 50%;
      transform: translate(-50%, -50%);
      z-index: 5;
      width: 92px;
      height: 92px;
      border-radius: 50%;
      background: radial-gradient(circle at 30% 30%, #f7e49e 0%, #cfa447 45%, #8f6b22 100%);
      box-shadow: 0 10px 25px rgba(90, 65, 15, 0.4), inset 0 2px 6px rgba(255, 250, 220, 0.7), inset 0 -4px 10px rgba(70, 50, 10, 0.45);
      display: flex;
      align-items: center;
      justify-content: center;
      transition: transform 0.4s ease, opacity 0.4s ease;
      animation: pulse-seal 2.2s infinite;
    }

    .envelope-container.opening .wax-seal {
      transform: translate(-50%, -50%) scale(0.7);
      opacity: 0;
    }

    @keyframes pulse-seal {
      0%, 100% { transform: translate(-50%, -50%) scale(1); }
      50% { transform: translate(-50%, -50%) scale(1.06); }
    }

    .satin-ribbon-h {
      position: absolute;
      top: 48%;
      left: 0;
      width: 100%;
      height: 20px;
      transform: translateY(-50%);
      background: linear-gradient(180deg, #fffcf6 0%, #efe6d5 50%, #e4d5b7 100%);
      box-shadow: 0 2px 8px rgba(120, 95, 45, 0.15);
      z-index: 2;
    }

    .fade-in-section {
      opacity: 0;
      transform: translateY(20px);
      transition: opacity 0.8s ease, transform 0.8s ease;
    }

    .fade-in-section.visible {
      opacity: 1;
      transform: translateY(0);
    }
  </style>
</head>
<body class="floral-paper min-h-screen">

  <div id="envelope-overlay" class="floral-paper">
    <div class="envelope-container" id="envelope" onclick="openEnvelope()">
      <div class="envelope-body floral-paper border border-gold flex flex-col items-center justify-end pb-12 px-6 text-center">
        <div class="envelope-flap"></div>
        <div class="satin-ribbon-h"></div>

        <svg class="absolute top-[42%] left-1/2 -translate-x-1/2 -translate-y-1/2 w-44 h-28 z-4 pointer-events-none drop-shadow-md" viewBox="0 0 200 120" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M98 56 C70 28, 25 22, 30 56 C33 76, 75 68, 98 56Z" fill="#f7f1e6" stroke="#c9a24b" stroke-width="1.2"/>
          <path d="M102 56 C130 28, 175 22, 170 56 C167 76, 125 68, 102 56Z" fill="#f7f1e6" stroke="#c9a24b" stroke-width="1.2"/>
          <path d="M94 60 L66 112 L84 102 L98 66Z" fill="#efe6d5" stroke="#c9a24b" stroke-width="1"/>
          <path d="M106 60 L134 112 L116 102 L102 66Z" fill="#efe6d5" stroke="#c9a24b" stroke-width="1"/>
          <ellipse cx="100" cy="56" rx="10" ry="8" fill="#fdfaf5" stroke="#c9a24b" stroke-width="1.2"/>
        </svg>

        <div class="wax-seal">
          <div class="w-[74px] h-[74px] rounded-full border border-[#8f6b22]/40 flex flex-col items-center justify-center text-[#5e4410]">
            <span class="font-cursive text-3xl leading-none">MA</span>
          </div>
        </div>

        <div class="relative z-10 mt-10">
          <p class="text-[11px] uppercase tracking-[0.28em] text-[#9c7a2c] mb-2">Convite de Formatura</p>
          <h2 class="font-cursive text-4xl text-gold-gradient mb-3">Maria Alice Ramos</h2>
          <p class="text-xs text-[#6f5d48] tracking-wide flex items-center justify-center gap-1.5">
            <i data-lucide="sparkles" class="w-3.5 h-3.5 text-[#c9a24b]"></i>
            Toque no lacre para abrir
          </p>
        </div>
      </div>
    </div>
  </div>

  <main class="max-w-lg mx-auto px-4 py-8 sm:py-12">
    <div class="bg-white/85 backdrop-blur-sm border border-gold rounded-3xl shadow-xl overflow-hidden relative">
      
      <div class="pt-7 flex flex-col items-center justify-center text-center px-6">
        <svg class="w-24 h-12 mb-2" viewBox="0 0 120 60" fill="none" xmlns="http://www.w3.org/2000/svg">
          <path d="M58 28 C42 12, 16 10, 18 28 C20 40, 44 35, 58 28Z" fill="#f7f1e6" stroke="#c9a24b" stroke-width="1"/>
          <path d="M62 28 C78 12, 104 10, 102 28 C100 40, 76 35, 62 28Z" fill="#f7f1e6" stroke="#c9a24b" stroke-width="1"/>
          <path d="M56 30 L42 54 L52 49 L59 33Z" fill="#efe6d5" stroke="#c9a24b" stroke-width="0.9"/>
          <path d="M64 30 L78 54 L68 49 L61 33Z" fill="#efe6d5" stroke="#c9a24b" stroke-width="0.9"/>
          <circle cx="60" cy="28" r="5" fill="#fdfaf5" stroke="#c9a24b" stroke-width="1"/>
        </svg>

        <p class="text-[11px] uppercase tracking-[0.28em] text-[#9c7a2c] font-medium">
          Farmácia • UNIVASF • Turma 2026.2
        </p>

        <h1 class="font-cursive text-5xl sm:text-6xl text-gold-gradient mt-3 leading-tight">
          Maria Alice Ramos
        </h1>
        <p class="font-serif-elegant text-lg tracking-wider text-[#6f5d48] -mt-1">
          Bezerra Sousa
        </p>

        <div class="w-24 h-[1px] bg-gradient-to-r from-transparent via-[#c9a24b] to-transparent my-5"></div>

        <p class="font-serif-elegant italic text-xl leading-relaxed text-[#4a3f35] px-2">
          “Com imensa alegria, tenho a honra de convidar você para celebrar a minha formatura.”
        </p>
        <p class="text-xs uppercase tracking-[0.22em] text-[#9c7a2c] mt-3 font-medium">
          Maria Alice Ramos — Farmacêutica
        </p>
      </div>

      <div class="px-6 my-8 fade-in-section">
        <div class="p-2 rounded-[26px] border border-gold bg-gradient-to-b from-[#fffdf8] to-[#f4ecdd] shadow-md">
          <div class="aspect-[3/4] w-full rounded-[20px] overflow-hidden bg-[#1e1e1e] relative">
            <img
              src="foto.png"
              alt="Maria Alice Ramos - Farmacêutica"
              class="w-full h-full object-cover object-top"
            />
          </div>
        </div>
      </div>

      <section class="px-7 pb-8 text-center fade-in-section">
        <div class="flex items-center justify-center gap-2 mb-4">
          <span class="w-8 h-[1px] bg-[#c9a24b]/60"></span>
          <i data-lucide="heart" class="w-4 h-4 text-[#c9a24b]"></i>
          <span class="w-8 h-[1px] bg-[#c9a24b]/60"></span>
        </div>
        <h3 class="font-cursive text-4xl text-gold-gradient mb-4">Agradecimento</h3>
        <div class="font-serif-elegant text-[17px] leading-relaxed text-[#4e4237] space-y-3 text-justify sm:text-center">
          <p>
            Primeiramente, agradeço a Deus, por ter guiado meus passos, fortalecido minha fé e permanecido ao meu lado durante toda essa caminhada.
          </p>
          <p>
            À minha Santa Teresinha, minha intercessora e amiga no céu, agradeço por sua presença e intercessão em cada etapa dessa trajetória.
          </p>
          <p>
            Aos meus pais, <strong>Francisco Erivaldo</strong> e <strong>Janaina Ramos</strong>, minha eterna gratidão. Sem o amor, o apoio, os esforços e os ensinamentos de vocês, nada disso seria possível. Obrigada por acreditarem em mim, por não medirem esforços para que eu realizasse meus sonhos e por serem meu porto seguro em todos os momentos.
          </p>
          <p>
            A todos que, de alguma maneira, contribuíram para que eu chegasse até aqui, minha sincera gratidão. Esta conquista também é de vocês!
          </p>
        </div>
      </section>

      <div class="px-10">
        <div class="w-full h-[1px] bg-gradient-to-r from-transparent via-[#c9a24b]/50 to-transparent"></div>
      </div>

      <section class="px-6 py-8 fade-in-section">
        <h3 class="font-cursive text-4xl text-gold-gradient text-center mb-6">Programação</h3>

        <div class="space-y-4">
          <div class="bg-[#fcfaf5] border border-gold rounded-2xl p-5 text-center shadow-sm">
            <div class="w-10 h-10 rounded-full bg-gold-gradient text-white flex items-center justify-center mx-auto mb-3 shadow">
              <i data-lucide="graduation-cap" class="w-5 h-5"></i>
            </div>
            <h4 class="font-serif-elegant text-2xl font-bold text-[#4a3f35]">Colação de Grau</h4>
            <div class="mt-3 space-y-1.5 text-sm text-[#635443]">
              <p class="flex items-center justify-center gap-2">
                <i data-lucide="calendar" class="w-4 h-4 text-[#c9a24b]"></i>
                <strong>19/02/2026</strong> às <strong>19:00h</strong>
              </p>
              <p class="flex items-center justify-center gap-2">
                <i data-lucide="map-pin" class="w-4 h-4 text-[#c9a24b]"></i>
                Auditório da Univasf, Juazeiro-BA
              </p>
            </div>
            <a
              href="https://www.google.com/maps/search/?api=1&query=Audit%C3%B3rio+da+Univasf+Juazeiro+BA"
              target="_blank"
              class="inline-flex items-center gap-1.5 mt-4 text-xs uppercase tracking-widest text-[#9c7a2c] border border-gold rounded-full px-4 py-1.5 hover:bg-[#c9a24b] hover:text-white transition"
            >
              <i data-lucide="navigation" class="w-3.5 h-3.5"></i>
              Ver no mapa
            </a>
          </div>

          <div class="bg-[#fcfaf5] border border-gold rounded-2xl p-5 text-center shadow-sm">
            <div class="w-10 h-10 rounded-full bg-gold-gradient text-white flex items-center justify-center mx-auto mb-3 shadow">
              <i data-lucide="party-popper" class="w-5 h-5"></i>
            </div>
            <h4 class="font-serif-elegant text-2xl font-bold text-[#4a3f35]">Comemoração</h4>
            <div class="mt-3 space-y-1.5 text-sm text-[#635443]">
              <p class="flex items-center justify-center gap-2">
                <i data-lucide="calendar" class="w-4 h-4 text-[#c9a24b]"></i>
                <strong>19/02/2026</strong> às <strong>22:00h</strong>
              </p>
              <p class="flex items-center justify-center gap-2">
                <i data-lucide="map-pin" class="w-4 h-4 text-[#c9a24b]"></i>
                Chácara Bem Estar, Estrada do Rodeadouro, Petrolina-PE
              </p>
            </div>
            <a
              href="https://www.google.com/maps/search/?api=1&query=Ch%C3%A1cara+Bem+Estar+Estrada+do+Rodeadouro+Petrolina+PE"
              target="_blank"
              class="inline-flex items-center gap-1.5 mt-4 text-xs uppercase tracking-widest text-[#9c7a2c] border border-gold rounded-full px-4 py-1.5 hover:bg-[#c9a24b] hover:text-white transition"
            >
              <i data-lucide="navigation" class="w-3.5 h-3.5"></i>
              Ver no mapa
            </a>
          </div>
        </div>
      </section>

      <section class="px-6 pb-10 fade-in-section">
        <div class="bg-gradient-to-b from-[#faf6ee] to-[#f4ecdd] border border-gold rounded-2xl p-6 text-center shadow-inner">
          <h3 class="font-cursive text-4xl text-gold-gradient mb-1">Confirme sua Presença</h3>
          <p class="text-xs text-[#6f5d48] mb-5">Digite seu nome abaixo para confirmar pelo WhatsApp</p>

          <input
            type="text"
            id="guest-name"
            placeholder="Seu nome completo"
            class="w-full px-4 py-3 rounded-xl border border-gold bg-white/90 text-[#4a3f35] text-sm focus:outline-none focus:ring-2 focus:ring-[#c9a24b]/50 mb-4 text-center"
          />

          <button
            onclick="confirmRSVP()"
            class="w-full py-3.5 rounded-xl bg-gold-gradient text-white font-medium text-sm uppercase tracking-wider shadow-md hover:brightness-105 active:scale-[0.98] transition flex items-center justify-center gap-2"
          >
            <i data-lucide="message-circle" class="w-4 h-4"></i>
            Confirmar Presença
          </button>
        </div>
      </section>

      <footer class="pb-8 text-center text-[11px] text-[#8c785f] tracking-wider">
        <p class="font-cursive text-2xl text-[#c9a24b] mb-1">Maria Alice Ramos</p>
        <p>Farmácia • UNIVASF • 2026.2</p>
      </footer>
    </div>
  </main>

  <script>
    lucide.createIcons();

    function openEnvelope() {
      const envelope = document.getElementById('envelope');
      const overlay = document.getElementById('envelope-overlay');
      envelope.classList.add('opening');
      setTimeout(() => {
        overlay.classList.add('opened');
        revealSections();
      }, 650);
    }

    function revealSections() {
      document.querySelectorAll('.fade-in-section').forEach((el, idx) => {
        setTimeout(() => el.classList.add('visible'), idx * 180);
      });
    }

    function confirmRSVP() {
      const nameInput = document.getElementById('guest-name').value.trim();
      if (!nameInput) {
        alert('Por favor, digite seu nome antes de confirmar!');
        return;
      }
      const phone = '5589981287375';
      const message = encodeURIComponent(
        `Olá, Maria Alice! Aqui é ${nameInput}. Confirmo minha presença na sua formatura! 🎉🎓`
      );
      window.open(`https://wa.me/${phone}?text=${message}`, '_blank');
    }
  </script>
</body>
</html>
"""

festa_html = index_html.replace(
    "<title>Convite de Formatura - Maria Alice Ramos</title>",
    "<title>Comemoração de Formatura - Maria Alice Ramos</title>"
).replace(
    """        <h3 class="font-cursive text-4xl text-gold-gradient text-center mb-6">Programação</h3>

        <div class="space-y-4">
          <div class="bg-[#fcfaf5] border border-gold rounded-2xl p-5 text-center shadow-sm">
            <div class="w-10 h-10 rounded-full bg-gold-gradient text-white flex items-center justify-center mx-auto mb-3 shadow">
              <i data-lucide="graduation-cap" class="w-5 h-5"></i>
            </div>
            <h4 class="font-serif-elegant text-2xl font-bold text-[#4a3f35]">Colação de Grau</h4>
            <div class="mt-3 space-y-1.5 text-sm text-[#635443]">
              <p class="flex items-center justify-center gap-2">
                <i data-lucide="calendar" class="w-4 h-4 text-[#c9a24b]"></i>
                <strong>19/02/2026</strong> às <strong>19:00h</strong>
              </p>
              <p class="flex items-center justify-center gap-2">
                <i data-lucide="map-pin" class="w-4 h-4 text-[#c9a24b]"></i>
                Auditório da Univasf, Juazeiro-BA
              </p>
            </div>
            <a
              href="https://www.google.com/maps/search/?api=1&query=Audit%C3%B3rio+da+Univasf+Juazeiro+BA"
              target="_blank"
              class="inline-flex items-center gap-1.5 mt-4 text-xs uppercase tracking-widest text-[#9c7a2c] border border-gold rounded-full px-4 py-1.5 hover:bg-[#c9a24b] hover:text-white transition"
            >
              <i data-lucide="navigation" class="w-3.5 h-3.5"></i>
              Ver no mapa
            </a>
          </div>

          <div class="bg-[#fcfaf5] border border-gold rounded-2xl p-5 text-center shadow-sm">""",
    """        <h3 class="font-cursive text-4xl text-gold-gradient text-center mb-6">Comemoração</h3>

        <div class="space-y-4">
          <div class="bg-[#fcfaf5] border border-gold rounded-2xl p-6 text-center shadow-sm">"""
).replace(
    "Confirmo minha presença na sua formatura! 🎉🎓",
    "Confirmo minha presença na sua comemoração de formatura! 🎉🥂"
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(index_html)

with open("festa.html", "w", encoding="utf-8") as f:
    f.write(festa_html)

print("Arquivos index.html e festa.html criados com sucesso!")