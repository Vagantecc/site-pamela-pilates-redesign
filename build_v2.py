"""Gera v2.html, a versão em palco contínuo com rolagem infinita. Rode: python3 build_v2.py
Usa os mesmos dados do build.py (textos, horários, dúvidas, links), então basta editar em um lugar."""
import json
from build import RAIZ, SITE, NEGOCIO, DEPO, FAQ, HORAS, MAPA, DEST, INSTA, FONE_V, ESTRELAS, QUEM, ABAS, wa, op

def bt(t, msg, cta, cls=""): return f'<a class="bt {cls}" href="{wa(msg)}" data-cta="{cta}">{t}<b aria-hidden="true"></b></a>'
def fx(n, alt, w, h): return f'<img class="fx" src="{n}" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
chip = lambda t: f'<p class="chip">{t}</p>'
marca = lambda n: f'<div class="marca" aria-hidden="true">{"<i></i>" * n}</div>'
on = lambda i: ' class="on"' if i == 0 else ""

quem = "".join(f'<div data-p{on(i)}><h3>{t}</h3><p>{p}</p>{l.replace("class=\"lk\"", "class=\"lk\"")}</div>' for i, (_, _, t, p, l) in enumerate(QUEM))
depo = "".join(f'<blockquote data-p{on(i)} class="{"on " if i == 0 else ""}{"longo" if len(DEPO[k]) > 150 else ""}"><p>“{DEPO[k]}”</p></blockquote>' for i, k in enumerate(("achado", "gest", "terapia", "grata")))
depo = depo.replace(' class="on" class="on ', ' class="on ')
met = (("Avaliação individual", "A queixa, a rotina e os seus limites."), ("Plano personalizado", "Cada exercício com um objetivo claro."), ("Ajustes conforme a evolução", "Você progride e o plano muda junto."), ("Acompanhamento próximo", "Quem avalia é quem acompanha."))
metodo = "".join(f'<div data-p{on(i)}><h2>{a}</h2><p>{b}</p></div>' for i, (a, b) in enumerate(met))
est = (("Claro, amplo e climatizado", "Uma sala inteira de aparelhos no Centro de Novo Hamburgo."), ("Movimento que cura", "Está escrito na parede do estúdio."), ("Cada canto do espaço", "Cadillac, Reformer, cadeira, bolas e muita planta."))
estudio = "".join(f'<div data-p{on(i)}><h2>{a}</h2><p>{b}</p></div>' for i, (a, b) in enumerate(est))
serv = "".join(f'<div data-p{on(i)}><h3>{t}</h3><p>{p}</p></div>' for i, (t, p, *_) in enumerate(ABAS))
duv = "".join(f'<div data-p{on(i)}><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(FAQ))

corpo = f"""
<section id="inicio" class="on"><div class="tx"><h1>Pilates em Novo&nbsp;Hamburgo</h1><p>Avaliação individual e acompanhamento próximo, com a Pâmela, do começo ao fim.</p>{bt("Agendar avaliação", "Quero agendar uma avaliação.", "v2-hero")}</div>{fx("v2/a/001.webp", "Pâmela Scarpatti em um alongamento lateral de Pilates sobre o tapete", 1101, 1360)}</section>
<section id="para-quem"><div class="tx">{chip("Para quem é")}<div class="ps">{quem}</div>{marca(4)}</div>{fx("v2/sobe.webp", "Pâmela Scarpatti com os braços alongados para o alto", 612, 2000)}</section>
<section id="depoimentos"><div class="tx"><h2 class="chip">O que as alunas contam</h2><div class="ps">{depo}</div><a class="nota" href="{MAPA}" data-cta="v2-google"><strong>5,0</strong>{ESTRELAS}<u>Ver no Google</u></a>{marca(4)}</div>{fx("v2/senta.webp", "Pâmela Scarpatti sorrindo, sentada em uma cadeira", 627, 1400)}</section>
<section id="metodo"><div class="tx">{chip("Como funciona")}<div class="ps">{metodo}</div>{marca(4)}</div>{fx("v2/b/001.webp", "Pâmela Scarpatti em apoio sobre o tapete de Pilates", 1152, 1400)}</section>
<section id="estudio"><div class="tx">{chip("O estúdio")}<div class="ps">{estudio}</div>{marca(3)}</div>{fx("img/estudio-pilates-sala-aparelhos.webp", "Sala do estúdio de Pilates em Novo Hamburgo, com Cadillac, Reformer, cadeira e bolas", 2000, 1350)}</section>
<section id="servicos"><div class="tx"><h2 class="chip">Serviços</h2><div class="ps lista">{serv}</div>{bt("Consultar valores", "Quero consultar valores e horários.", "v2-servicos", "claro")}</div>{fx("img/pilates-aparelhos-cadillac.webp", "Exercício invertido no Cadillac", 1100, 1053)}</section>
<section id="sobre"><div class="tx">{chip("A profe")}<h2>Prazer, Pâmela</h2><p>Trabalho com Pilates desde 2014 e recebo gestantes, adultos e idosos no meu estúdio.</p><p>Acredito que a prevenção sempre vai ser o melhor remédio para um corpo forte e saudável. E ela começa com movimento.</p>{bt("Conversar comigo", "Quero conversar sobre o Pilates.", "v2-sobre")}</div>{fx("v2/anda.webp", "Pâmela Scarpatti caminhando, de branco", 641, 1500)}</section>
<section id="duvidas"><div class="tx"><h2 class="chip">Antes de começar</h2><div class="ps">{duv}</div>{marca(6)}</div></section>
<section id="comece"><div class="tx"><h2>Vamos começar?</h2><p>Três perguntas rápidas e a sua mensagem fica pronta.</p></div>
<form class="cartao" id="triagem-form"><div class="et"><span id="et-n">Três perguntas rápidas</span><button type="button" id="et-v" hidden>Voltar</button></div>
<div class="q on"><fieldset><legend>O que traz você aqui?</legend><div class="op">{op("motivo", (("Dor nas costas", "dor nas costas"), ("Dor em outra região", "dor em outra região"), ("Gestação", "gestação"), ("Pós-parto", "pós-parto"), ("Postura e mobilidade", "postura e mobilidade"), ("Retorno de lesão", "retorno de lesão"), ("Bem-estar", "bem-estar")))}</div></fieldset></div>
<div class="q"><fieldset><legend>Qual turno funciona melhor?</legend><div class="op">{op("turno", (("Manhã", "de manhã"), ("Tarde", "à tarde"), ("Fim do dia", "no fim do dia")))}</div></fieldset></div>
<div class="q"><fieldset><legend>De onde você vem?</legend><div class="op">{op("cidade", tuple((c, c) for c in ("Novo Hamburgo", "Estância Velha", "Ivoti", "Campo Bom")) + (("Outra cidade", "outra cidade"),))}</div></fieldset></div>
<div class="q"><p class="previa" id="triagem-msg" aria-live="polite">Olá, Pâmela! Vim pelo site. Quero agendar uma avaliação.</p><a class="bt" id="triagem-ir" href="{wa('Quero agendar uma avaliação.')}" data-cta="v2-triagem">Enviar no WhatsApp<b aria-hidden="true"></b></a></div>
<p class="nt"><button type="button" id="et-p">Pular pergunta</button><span>Você revisa a mensagem antes de enviar.</span></p></form></section>
<section id="visita"><div class="tx"><h2>No Centro, perto de toda a região</h2><div class="info">
<div><h3>Endereço</h3><address>R. Côrte Real, 61, sala 404<br>Centro, Novo Hamburgo/RS</address><a class="lk" href="https://www.google.com/maps/dir/?api=1&amp;destination={DEST}" data-cta="v2-rota">Ver rota</a></div>
<div><h3>Horários</h3>{HORAS}</div>
<div><h3>Fale com a Pâmela</h3><a class="lk" href="{wa('Quero saber mais sobre o Pilates.')}" data-cta="v2-fone">WhatsApp {FONE_V}</a><br><a class="lk" href="{INSTA}" rel="me">@pilatespamelascarpatti</a></div></div>
<nav aria-label="Páginas"><a href="pilates-para-gestantes-novo-hamburgo.html">Pilates para gestantes</a><a href="pilates-para-dor-nas-costas-novo-hamburgo.html">Pilates para dor nas costas</a><a href="pilates-estancia-velha.html">Estância Velha</a><a href="pilates-ivoti.html">Ivoti</a><a href="pilates-campo-bom.html">Campo Bom</a></nav>
<img class="cura" src="img/movimento-que-cura-claro.svg" alt="Movimento que cura" width="294" height="100"></div></section>"""

TIT = "Pilates em Novo Hamburgo | Pâmela Scarpatti"
DESC = "Estúdio de Pilates e fisioterapia no Centro de Novo Hamburgo. Avaliação individual e acompanhamento próximo para gestantes, adultos e idosos. Agende pelo WhatsApp."
grafo = [NEGOCIO, {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in FAQ]}]
seo = f'<link rel="canonical" href="{SITE}/"><meta property="og:url" content="{SITE}/"><meta property="og:image" content="{SITE}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">' if SITE else ""
itens = (("para-quem", "Para quem é"), ("depoimentos", "Depoimentos"), ("metodo", "Como funciona"), ("estudio", "O estúdio"), ("servicos", "Serviços"), ("sobre", "A Pâmela"), ("duvidas", "Dúvidas"), ("visita", "Horários e endereço"))
(RAIZ / "v2.html").write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>{TIT}</title>
<meta name="claude:search" content="Segunda versão do site do estúdio de Pilates Pâmela Scarpatti, em Novo Hamburgo: um palco contínuo com rolagem infinita, figuras recortadas sobre campos de verde e rosa, sol em retícula de impressão e cenas que se transformam uma na outra.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{DESC}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Pâmela Scarpatti Pilates"><meta property="og:title" content="{TIT}"><meta property="og:description" content="{DESC}">{seo}
<meta name="theme-color" content="#ffffff"><link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&amp;display=swap">
<link rel="stylesheet" href="v2/v2.css">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False)}</script>
</head><body>
<a class="pular" href="#inicio">Pular para o conteúdo</a>
<header class="topo"><button class="ab" type="button" aria-label="Abrir menu">Menu</button><a class="logo" href="#inicio"><img src="img/logo-pamela-scarpatti.svg" alt="Pâmela Scarpatti, Pilates e Fisioterapia" width="194" height="66"></a>
<a class="bt" href="{wa('Quero agendar uma avaliação.')}" data-cta="v2-topo" aria-label="Agendar avaliação pelo WhatsApp"><span>Agendar</span><b aria-hidden="true"></b></a></header>
<dialog id="menu" aria-label="Menu" data-lenis-prevent><div><button class="fe" type="button">Fechar</button><nav>{"".join(f'<a href="#{i}">{t}</a>' for i, t in itens)}</nav>
<p>R. Côrte Real, 61, sala 404, Centro<br>WhatsApp <a href="{wa('Quero saber mais sobre o Pilates.')}" data-cta="v2-menu">{FONE_V}</a><br><a href="{INSTA}">@pilatespamelascarpatti</a></p></div></dialog>
<canvas id="palco" aria-hidden="true"></canvas><div id="linhas" aria-hidden="true" data-c="inicio"><i></i><i></i><i></i><i></i><b></b><b></b><b></b></div>
<main>{corpo}</main><div id="trilho"></div>
<script src="lenis.min.js"></script><script src="v2/v2.js"></script></body></html>""", encoding="utf-8")
print("ok v2.html")
