# Site Pâmela Scarpatti

Site estático. As páginas `.html` e o `robots.txt` não ficam no repositório: rode `python3 build.py` (só precisa do Python 3) para criá-los. Depois envie a pasta para a hospedagem (Vercel, Netlify, Hostinger etc.).

- Textos e páginas: `build.py`. Depois de editar, rode `python3 build.py`.
- Domínio: preencha `SITE` no topo do `build.py` e rode de novo. Isso cria canonical, og:url e sitemap.
- Abertura: `frames/a/fundo.webp` (computador) e `fundo-alto.webp` (celular) são o cenário fixo; os quadros `001–078` são só o trecho em movimento, encaixado pelas medidas em `data-reg`. Método: quadros em `frames/b`. A velocidade está na altura de `.abertura` e `.metodo` no `style.css`: menor altura, mais rápido.
- Medição: cada clique envia `clique_whatsapp` ou `clique_mapa` ao `dataLayer`, com a origem do botão. Falta instalar GTM ou GA4.
- Galeria do espaço: lista `GALERIA` no `build.py`; as fotos ficam em `img/`.
- Rolagem suave: `lenis.min.js` 1.1.20 (licença MIT, darkroom.engineering), só em computadores.
