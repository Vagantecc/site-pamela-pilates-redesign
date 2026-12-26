#!/usr/bin/env python3
"""Gera as páginas do site. Uso: python3 build.py
Quando o domínio existir, preencha SITE e rode de novo: canonical, og:url e sitemap são criados."""
import json, html, pathlib
from urllib.parse import quote
SITE = ""  # ex.: "https://www.seudominio.com.br"
RAIZ = pathlib.Path(__file__).parent
FONE = "5551992831379"; FONE_V = "(51) 99283-1379"
INSTA = "https://www.instagram.com/pilatespamelascarpatti/"
MAPA = "https://www.google.com/maps/search/?api=1&query=" + quote("Pâmela Scarpatti Pilates, R. Côrte Real, 61, Centro, Novo Hamburgo - RS")
DEST = quote("R. Côrte Real, 61, Centro, Novo Hamburgo - RS")

def wa(m): return f"https://wa.me/{FONE}?text={quote('Olá, Pâmela! Vim pelo site. ' + m)}"
def bt(txt, msg, cta, cls=""): return f'<a class="bt {cls}" href="{wa(msg)}" data-cta="{cta}"><span>{txt}</span><b aria-hidden="true"></b></a>'
def img(n, alt, w, h, lazy=True): return f'<img src="img/{n}.webp" alt="{alt}" width="{w}" height="{h}"' + (' loading="lazy" decoding="async">' if lazy else ' fetchpriority="high">')
def faq(q): return "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in q)

NEGOCIO = {"@type": ["HealthAndBeautyBusiness", "ExerciseGym"], "@id": (SITE or "") + "/#estudio", "name": "Pâmela Scarpatti - Estúdio de Pilates & Fisioterapia",
 "slogan": "Movimento que cura", "description": "Estúdio de Pilates e fisioterapia no Centro de Novo Hamburgo, com avaliação individual e acompanhamento próximo para gestantes, adultos e idosos.",
 "telephone": "+55 51 99283-1379",
 "address": {"@type": "PostalAddress", "streetAddress": "R. Côrte Real, 61, sala 404, Centro", "addressLocality": "Novo Hamburgo", "addressRegion": "RS", "postalCode": "93410-170", "addressCountry": "BR"},
 "geo": {"@type": "GeoCoordinates", "latitude": -29.6895853, "longitude": -51.1282609}, "hasMap": MAPA, "sameAs": [INSTA],
 "areaServed": [{"@type": "City", "name": c} for c in ("Novo Hamburgo", "Estância Velha", "Ivoti", "Campo Bom")],
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": a, "closes": b} for d, a, b in (
   (["Monday", "Wednesday"], "07:30", "10:00"), (["Monday", "Wednesday"], "15:00", "19:30"), (["Tuesday", "Thursday"], "07:30", "13:00"), (["Tuesday", "Thursday"], "16:00", "19:30"), (["Friday"], "07:30", "13:30"))],
 "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Serviços", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s}} for s in ("Pilates", "Pilates para gestantes", "Fisioterapia", "Liberação miofascial", "Dry needling", "Ventosaterapia", "Laser ILIB", "Massoterapia")]}}
if SITE: NEGOCIO |= {"url": SITE + "/", "image": SITE + "/img/og.jpg", "logo": SITE + "/img/logo-pamela-scarpatti.svg"}

HORAS = """<table><caption style="position:absolute;clip-path:inset(50%)">Horários do estúdio</caption><tbody>
<tr data-d="Mon Wed"><th scope="row">Segunda e quarta</th><td>7h30 às 10h<br>15h às 19h30</td></tr>
<tr data-d="Tue Thu"><th scope="row">Terça e quinta</th><td>7h30 às 13h<br>16h às 19h30</td></tr>
<tr data-d="Fri"><th scope="row">Sexta</th><td>7h30 às 13h30</td></tr></tbody></table>"""

def pagina(arq, titulo, desc, corpo, perguntas=(), trilha=None, preload=""):
    url = SITE + "/" + ("" if arq == "index.html" else arq)
    grafo = [NEGOCIO]
    if perguntas: grafo.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in perguntas]})
    if trilha and SITE: grafo.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": trilha, "item": url}]})
    seo = f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/img/og.jpg"><meta name="twitter:card" content="summary_large_image">' if SITE else ""
    b = "" if arq == "index.html" else "index.html"
    (RAIZ / arq).write_text(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>{titulo}</title>
<meta name="claude:search" content="Site do estúdio de Pilates Pâmela Scarpatti, em Novo Hamburgo. A visitante conhece o método, os serviços e o estúdio e chama no WhatsApp. Visual limpo em areia, verde e rosa, com cenas de Pilates que se movem conforme a rolagem, depoimentos e galeria do espaço.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Pâmela Scarpatti Pilates"><meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}">{seo}
<meta name="theme-color" content="#547e6a"><link rel="icon" href="img/favicon.svg" type="image/svg+xml">
{preload}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&amp;display=swap">
<link rel="stylesheet" href="style.css"><script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False)}</script>
</head><body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo"><button class="ab" type="button" aria-label="Abrir menu">Menu</button><a class="logo" href="index.html"><img src="img/logo-pamela-scarpatti.svg" alt="Pâmela Scarpatti, Pilates e Fisioterapia" width="194" height="66"></a>
<a class="bt" href="{wa('Quero agendar uma avaliação.')}" data-cta="topo" aria-label="Agendar avaliação pelo WhatsApp"><span>Agendar</span><b aria-hidden="true"></b></a></header>
<dialog id="menu" aria-label="Menu" data-lenis-prevent><div><button class="fe" type="button">Fechar</button><nav><a href="{b}#para-quem">Para quem é</a><a href="{b}#depoimentos">Depoimentos</a><a href="{b}#metodo">Como funciona</a><a href="{b}#servicos">Serviços</a><a href="{b}#estudio">O estúdio</a><a href="{b}#sobre">A Pâmela</a><a href="{b}#visita">Horários e endereço</a></nav>
<p>WhatsApp <a href="{wa('Quero saber mais sobre o Pilates.')}" data-cta="menu">{FONE_V}</a><br><a href="{INSTA}">@pilatespamelascarpatti</a></p></div></dialog>
<main id="conteudo">{corpo}</main>
<div class="fim"><footer><h2 data-t>Pilates e fisioterapia no Centro de Novo Hamburgo</h2>
<address style="font-style:normal">R. Côrte Real, 61, sala 404<br>Centro, Novo Hamburgo/RS<br><a href="{MAPA}" data-cta="rodape-mapa">Ver no mapa</a></address>
<div><a href="{wa('Quero saber mais sobre o Pilates.')}" data-cta="rodape-fone">WhatsApp {FONE_V}</a><br><a href="{INSTA}" rel="me">@pilatespamelascarpatti</a></div>
<nav aria-label="Páginas"><a href="pilates-para-gestantes-novo-hamburgo.html">Pilates para gestantes</a><br><a href="pilates-para-dor-nas-costas-novo-hamburgo.html">Pilates para dor nas costas</a><br><a href="pilates-estancia-velha.html">Estância Velha</a> · <a href="pilates-ivoti.html">Ivoti</a> · <a href="pilates-campo-bom.html">Campo Bom</a></nav></footer>
<img class="marca" src="img/movimento-que-cura.svg" alt="Movimento que cura" width="294" height="100" loading="lazy"></div>
<a class="zap-so" href="{wa('Quero agendar uma avaliação.')}" data-cta="flutuante" aria-label="Agendar pelo WhatsApp"></a>
<script src="lenis.min.js"></script><script src="site.js"></script></body></html>""", encoding="utf-8")

DEPO = {"achado": "Nunca havia feito pilates na vida, e a Pamela me acolheu tão bem! Estou grávida e as dores vieram junto, em um mês de acompanhamento já não tinha mais dor! O estúdio da Pam foi um achado.",
 "gest": "Pâmela é uma excelente professora. Me ajudou muito durante a gestação e continua sendo incrível! Além disso, o estúdio é amplo e tem ótimos aparelhos.",
 "terapia": "A Pâmela, além de uma profissional super competente, é dedicada, carinhosa, sempre preocupada com nossos dodóis, as aulas são proveitosas e até divertidas. Uma terapia!",
 "grata": "Pâmela, sou mt grata a você!!! Como deu uma aliviada na dor... não tô nem acreditando rs obrigada demais"}

CIDADES = (("Estância Velha", "pilates-estancia-velha.html", "8 km"), ("Ivoti", "pilates-ivoti.html", "14 km"), ("Campo Bom", "pilates-campo-bom.html", "9 km"))
def cidades(fora=""):
    li = "".join(f'<li><a href="{a}">{c}<span>cerca de {k}</span></a></li>' for c, a, k in CIDADES if c != fora)
    return f"""<section class="visita faixa" id="visita"><h2 data-t>No Centro, perto de toda a região</h2><div class="info">
<div data-f><h3>Endereço</h3><p>R. Côrte Real, 61, sala 404<br>Centro, Novo Hamburgo/RS<br>Entre a Pedro Adams Filho e a Bento Gonçalves</p><a class="bt seta" style="margin-top:26px" href="https://www.google.com/maps/dir/?api=1&amp;destination={DEST}" data-cta="rota"><span>Ver rota</span><b aria-hidden="true"></b></a></div>
<div data-f><h3>Horários</h3>{HORAS}</div><div data-f><h3>Vem de outra cidade?</h3><ul class="cids">{li}</ul></div></div></section>"""

FAQ = [("Preciso ter experiência com Pilates?", "Não. Tudo começa por uma avaliação individual, e os exercícios são escolhidos a partir do que o seu corpo consegue fazer hoje. Algumas alunas chegaram sem nunca ter feito uma aula."),
 ("Pilates serve para gestantes?", "Gestantes são parte importante do público do estúdio. Antes de começar, converse com quem acompanha o seu pré-natal e conte isso na avaliação, para o plano respeitar a sua fase."),
 ("Como funciona a avaliação?", "A Pâmela conversa com você, entende a sua queixa, a sua rotina e os seus limites e, a partir disso, monta um plano personalizado. Quem avalia é quem acompanha."),
 ("Estou com dor. Posso começar?", "Conte na primeira mensagem onde dói e há quanto tempo. A avaliação existe para definir por onde começar. Se a dor for forte, recente ou veio depois de uma queda, procure atendimento médico primeiro."),
 ("Quais são os valores e os horários disponíveis?", "Valores e vagas são informados diretamente pela Pâmela no WhatsApp, de acordo com o que você precisa."),
 ("Onde fica o estúdio?", "Na R. Côrte Real, 61, sala 404, no Centro de Novo Hamburgo, entre a Pedro Adams Filho e a Bento Gonçalves.")]

def cena(pasta, foco, curso, alt):
    return f'<div class="tela"><img class="capa" src="frames/{pasta}/001.webp" alt="{alt}" width="1152" height="1728" loading="lazy"><canvas data-quadros="frames/{pasta}" data-total="78" data-foco="{foco}" data-curso="{curso}" aria-hidden="true"></canvas></div>'

op = lambda nome, itens: "".join(f'<label><input type="radio" name="{nome}" id="{nome}-{i}" value="{v}"><span>{t}</span></label>' for i, (t, v) in enumerate(itens))

QUEM = (("pilates-dor-nas-costas-alongamento", "Alongamento lateral de Pilates no solo", "Dor e limitação", "Coluna, articulações, retorno de lesão. O tratamento precisa ser específico.", '<a class="lk" href="pilates-para-dor-nas-costas-novo-hamburgo.html">Pilates para dor nas costas</a>'),
 ("pamela-scarpatti-pilates-novo-hamburgo", "Pâmela Scarpatti sorrindo, sentada ao lado de uma planta", "Gestação e pós-parto", "Um corpo que muda toda semana pede um plano que muda junto.", '<a class="lk" href="pilates-para-gestantes-novo-hamburgo.html">Pilates para gestantes</a>'),
 ("pilates-mobilidade-alongamento-lateral", "Pâmela Scarpatti em alongamento lateral sobre o tapete", "Mobilidade e força depois dos 40", "Força e equilíbrio para levantar, carregar e subir escada com segurança.", f'<a class="lk" href="{wa("Quero saber sobre Pilates para ganhar mobilidade e força.")}" data-cta="quem-40">Perguntar à Pâmela</a>'),
 ("pilates-respiracao-bem-estar", "Pâmela Scarpatti em pausa de respiração, ajoelhada no tapete", "Bem-estar e constância", "Aqui a gente treina, trabalha, se diverte e faz terapia.", f'<a class="lk" href="{wa("Quero saber sobre Pilates para bem-estar.")}" data-cta="quem-bem-estar">Perguntar à Pâmela</a>'))

ESTRELAS = '<svg viewBox="0 0 104 20" aria-hidden="true" fill="currentColor">' + "".join(f'<path transform="translate({i*21})" d="M10 1l2.7 5.8 6.3.8-4.6 4.4 1.2 6.3L10 15.200l-5.600 3.100 1.200-6.300L1 7.600l6.300-.8z"/>' for i in range(5)) + "</svg>"
SLIDES = (("achado", "pamela-scarpatti-estudio-aparelhos", "Pâmela Scarpatti sorrindo entre os aparelhos do estúdio", 1100, 1152), ("gest", "pamela-scarpatti-sorrindo", "Pâmela Scarpatti sorrindo, com a mão no rosto", 1100, 1650), ("terapia", "pilates-solo-extensao", "Pâmela Scarpatti sorrindo em um exercício no tapete", 1000, 1500), ("grata", "pamela-scarpatti-conversa", "Pâmela Scarpatti sorrindo com uma xícara na mão", 1000, 1500))
GALERIA = (("estudio-pilates-centro-novo-hamburgo", "Parede do estúdio com a frase movimento que cura, espelhos em arco e aparelhos", 2200, 1091), ("pamela-scarpatti-estudio-aparelhos", "Pâmela Scarpatti no estúdio, ao lado do Cadillac", 1100, 1152), ("estudio-pilates-cadillac-reformer", "Cadillac, Reformer e cadeira do estúdio de Pilates", 950, 1190), ("estudio-pilates-bola-trapezio", "Bola, trapézio e espelho em arco na parede do estúdio", 1000, 1338), ("pilates-aparelhos-cadillac", "Exercício invertido no Cadillac", 1100, 1053), ("estudio-pilates-plantas-parede-verde", "Plantas junto à parede verde do estúdio", 900, 1200), ("estudio-pilates-movimento-que-cura-espelho", "Letreiro movimento que cura acima de um espelho em arco", 1000, 1293))
ABAS = (("Pilates em aparelhos", "Cadillac, Reformer e outros aparelhos que apoiam e desafiam o corpo na medida certa.", "pilates-aparelhos-cadillac", "Exercício invertido no Cadillac", 1100, 1053), ("Pilates no solo", "Força, mobilidade e respiração usando o peso do próprio corpo.", "pilates-no-solo-tapete", "Pâmela Scarpatti preparando o tapete para a aula de solo", 1100, 1650), ("Fisioterapia e recursos complementares", "Liberação miofascial, dry needling, ventosaterapia, massoterapia e laser ILIB, indicados conforme a avaliação.", "pamela-scarpatti-estudio-aparelhos", "Pâmela Scarpatti no estúdio", 1100, 1152))
home = f"""
<section class="cena abertura" aria-label="Apresentação"><div class="palco"><div class="tela"><picture><source media="(max-aspect-ratio:1/1)" srcset="frames/a/fundo-alto.webp"><img class="capa" src="frames/a/fundo.webp" alt="Pâmela Scarpatti em um alongamento lateral de Pilates, ao lado de uma planta" width="3081" height="2044" fetchpriority="high"></picture><canvas data-quadros="frames/a" data-total="78" data-foco=".6" data-curso=".8" data-reg="2252,305" data-reg-alto="1159,674" aria-hidden="true"></canvas></div>
<div class="txt"><h1 data-t>Pilates em Novo Hamburgo</h1><p>Avaliação individual e acompanhamento próximo, com a Pâmela, do começo ao fim.</p>{bt("Agendar avaliação", "Quero agendar uma avaliação.", "hero", "cheio")}</div></div></section>

<div class="sobe"><section class="mani faixa"><p>Quando dói, <img src="img/pilates-dor-nas-costas-alongamento.webp" alt="" width="1000" height="1500" loading="lazy"> a gente para de se mover. Com o cuidado certo, <img src="img/pilates-respiracao-bem-estar.webp" alt="" width="1000" height="1500" loading="lazy" style="object-position:50% 42%"> o corpo reaprende o caminho.</p></section>

<section class="faixa" id="para-quem" style="padding-top:0"><div class="dupla"><div class="fixo"><span class="rot">Para quem é</span><h2 data-t>Movimento sem dor começa com o tratamento certo</h2>{bt("Contar o meu caso", "Quero contar o meu caso e saber se o Pilates pode me ajudar.", "para-quem")}</div>
<ul class="quem">{"".join(f'<li><figure data-i>{img(i, alt, 1000, 1500)}</figure><div class="cx"><h3 data-t>{t}</h3><div>{l}<p>{p}</p></div></div></li>' for i, alt, t, p, l in QUEM)}</ul></div></section></div>

<section class="depo" id="depoimentos" style="padding-inline:var(--g)"><div class="cab"><span class="rot" style="min-width:220px">O que as alunas contam</span><a class="nota5" href="{MAPA}" data-cta="google-avaliacoes"><strong>5,0</strong>{ESTRELAS}<u>Ver no Google</u></a></div>
<div class="pal">{"".join(f'<div class="{"on" if n == 0 else ""}"><blockquote data-t>“{DEPO[k]}”</blockquote><figure>{img(i, alt, w, h)}<figcaption>Pâmela Scarpatti</figcaption></figure></div>' for n, (k, i, alt, w, h) in enumerate(SLIDES))}</div>
<div class="nav"><button class="v" type="button" aria-label="Depoimento anterior"><b></b></button><button type="button" aria-label="Próximo depoimento"><b></b></button><output aria-live="polite">1 / 4</output>{bt("Quero começar também", "Li os depoimentos no site e quero começar.", "depoimentos")}</div></section>

<section class="cena metodo" id="metodo"><div class="palco">{cena("b", .82, 1.0, "Pâmela Scarpatti passando do apoio à extensão de coluna no tapete")}
<div class="txt"><span class="rot">Como funciona</span><div><ol class="passos"><li class="on"><h2 data-t>Avaliação individual</h2><p>A queixa, a rotina e os seus limites.</p></li><li><h2 data-t>Plano personalizado</h2><p>Cada exercício com um objetivo claro.</p></li><li><h2 data-t>Ajustes conforme a evolução</h2><p>Você progride e o plano muda junto.</p></li><li><h2 data-t>Acompanhamento próximo</h2><p>Quem avalia é quem acompanha.</p></li></ol><div class="barra" aria-hidden="true"><i></i><i></i><i></i><i></i></div></div></div></div></section>

<section class="serv" id="servicos"><div class="fotos">{"".join(f'<img class="{"on" if n == 0 else ""}" src="img/{i}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy">' for n, (_, _, i, alt, w, h) in enumerate(ABAS))}</div>
<div class="lado"><div><span class="rot">Serviços</span><h2 data-t>O que o seu corpo precisa, em um só lugar</h2></div><div><div class="abas">{"".join(f'<div class="{"on" if n == 0 else ""}"><button type="button" aria-expanded="{"true" if n == 0 else "false"}">{t}</button><div class="corpo"><div><p>{p}</p></div></div></div>' for n, (t, p, *_) in enumerate(ABAS))}</div><div style="margin-top:36px">{bt("Consultar valores", "Quero consultar valores e horários.", "servicos")}</div></div></div></section>

<section id="estudio"><div class="cresce"><div class="palco">{img("estudio-pilates-sala-aparelhos", "Sala do estúdio de Pilates em Novo Hamburgo, com Cadillac, Reformer, cadeira e bolas", 2000, 1350)}</div></div>
<div class="gal"><div class="cab"><div><span class="rot">O estúdio</span><h2 data-t>Claro, amplo e climatizado</h2></div><div class="nav"><button class="v" type="button" aria-label="Fotos anteriores"><b></b></button><button type="button" aria-label="Próximas fotos"><b></b></button></div></div>
<div class="trilho" tabindex="0" role="region" aria-label="Galeria do estúdio">{"".join(f'<button type="button" aria-label="Ampliar foto: {alt}">{img(i, alt, w, h)}</button>' for i, alt, w, h in GALERIA)}</div></div></section>
<dialog id="foto" aria-label="Foto ampliada"><button class="fe" type="button">Fechar</button><img alt="" src="img/favicon.svg"></dialog>

<section class="faixa" id="sobre"><div class="sobre"><div><figure data-i>{img("pamela-scarpatti-instrutora-pilates", "Pâmela Scarpatti, de branco, sorrindo ao lado de uma janela", 1100, 1650)}</figure></div>
<div><span class="rot">A profe</span><h2 data-t>Prazer, Pâmela</h2><div data-f><p>Trabalho com Pilates desde 2014 e recebo gestantes, adultos e idosos no meu estúdio.</p><p>Acredito que a prevenção sempre vai ser o melhor remédio para um corpo forte e saudável. E ela começa com movimento.</p>{bt("Conversar comigo", "Quero conversar sobre o Pilates.", "sobre")}</div></div></div></section>
{cidades()}
<section class="faixa" id="duvidas" style="padding-top:0"><div class="dupla"><div class="fixo"><h2 data-t>Dúvidas frequentes</h2></div><div>{faq(FAQ)}</div></div></section>

<section class="fecho" id="comece"><div class="palco"><img class="fundo" src="img/estudio-pilates-sala-aparelhos.webp" alt="" width="2000" height="1350" loading="lazy"><h2><span>Vamos</span> <span>começar?</span></h2>
<form class="cartao" id="triagem-form"><div class="et"><span id="et-n">Três perguntas rápidas</span><button type="button" id="et-v" hidden>Voltar</button></div>
<div class="q on"><fieldset><legend>O que traz você aqui?</legend><div class="op">{op("motivo", (("Dor nas costas", "dor nas costas"), ("Dor em outra região", "dor em outra região"), ("Gestação", "gestação"), ("Pós-parto", "pós-parto"), ("Postura e mobilidade", "postura e mobilidade"), ("Retorno de lesão", "retorno de lesão"), ("Bem-estar", "bem-estar")))}</div></fieldset></div>
<div class="q"><fieldset><legend>Qual turno funciona melhor?</legend><div class="op">{op("turno", (("Manhã", "de manhã"), ("Tarde", "à tarde"), ("Fim do dia", "no fim do dia")))}</div></fieldset></div>
<div class="q"><fieldset><legend>De onde você vem?</legend><div class="op">{op("cidade", tuple((c, c) for c in ("Novo Hamburgo", "Estância Velha", "Ivoti", "Campo Bom")) + (("Outra cidade", "outra cidade"),))}</div></fieldset></div>
<div class="q"><p class="previa" id="triagem-msg" aria-live="polite">Olá, Pâmela! Vim pelo site. Quero agendar uma avaliação.</p><a class="bt cheio" id="triagem-ir" href="{wa('Quero agendar uma avaliação.')}" data-cta="triagem"><span>Enviar no WhatsApp</span><b aria-hidden="true"></b></a></div>
<p class="nt"><button type="button" id="et-p" class="lk" style="text-decoration:underline">Pular pergunta</button><br>Você revisa a mensagem antes de enviar.</p></form></div></section>"""
pagina("index.html", "Pilates em Novo Hamburgo | Pâmela Scarpatti", "Estúdio de Pilates e fisioterapia no Centro de Novo Hamburgo. Avaliação individual e acompanhamento próximo para gestantes, adultos e idosos. Agende pelo WhatsApp.", home, FAQ, preload='<link rel="preload" as="image" href="frames/a/001.webp" type="image/webp">\n')

def interna(arq, trilha, titulo, desc, h1, lead, foto, alt, blocos, perguntas, msg, depo, cidade=""):
    corpo = f"""<section class="abre"><div class="t"><p class="tr"><a href="index.html">Início</a> / {trilha}</p><h1 data-t>{h1}</h1><p data-f>{lead}</p>{bt("Agendar avaliação", msg, arq[:-5] + "-topo", "cheio")}</div><div><figure data-i>{img(foto, alt, 1000, 1500, False)}</figure></div></section>
<section class="faixa"><div class="prosa">{"".join(f'<div class="dupla"><h2 data-t>{a}</h2><div data-f>{b}</div></div>' for a, b in blocos)}</div></section>
<section class="depo" style="padding-inline:var(--g)"><div class="cab"><span class="rot" style="min-width:220px">O que as alunas contam</span><a class="nota5" href="{MAPA}" data-cta="google-avaliacoes"><strong>5,0</strong>{ESTRELAS}<u>Ver no Google</u></a></div><div class="pal"><div class="on"><blockquote>“{DEPO[depo]}”</blockquote><figure>{img("pamela-scarpatti-estudio-aparelhos", "Pâmela Scarpatti sorrindo entre os aparelhos do estúdio", 1100, 1152)}<figcaption>Pâmela Scarpatti</figcaption></figure></div></div><div class="nav">{bt("Falar com a Pâmela", msg, arq[:-5] + "-depoimento")}</div></section>
<section class="faixa"><div class="dupla"><h2 data-t>Perguntas frequentes</h2><div>{faq(perguntas)}</div></div></section>{cidades(cidade)}"""
    pagina(arq, titulo, desc, corpo, perguntas, trilha)

P = lambda *x: "".join(f"<p>{i}</p>" for i in x)
METODO = ("Como a Pâmela conduz", P("Primeiro vem a avaliação individual. A partir dela, um plano em que cada exercício tem objetivo claro. Conforme você evolui, o plano é ajustado.", "Quem avalia é quem acompanha, então você não precisa explicar o seu caso de novo a cada aula."))

interna("pilates-para-gestantes-novo-hamburgo.html", "Pilates para gestantes", "Pilates para gestantes em Novo Hamburgo | Pâmela Scarpatti", "Pilates na gestação e no pós-parto, no Centro de Novo Hamburgo. Avaliação individual e exercícios adaptados a cada fase. Converse com a Pâmela no WhatsApp.",
 "Pilates para gestantes em Novo Hamburgo", "Seu corpo muda toda semana. O plano muda junto, com avaliação individual e acompanhamento próximo do começo ao pós-parto.", "pamela-scarpatti-pilates-novo-hamburgo", "Pâmela Scarpatti, que atende gestantes em Novo Hamburgo",
 [("Por que se mover na gestação", P("Com a barriga crescendo, o centro de gravidade muda e a lombar, o quadril e as costas passam a trabalhar mais. Exercício bem orientado ajuda a manter força, mobilidade e disposição nesse período.", "No Pilates, a respiração, a postura e o controle do movimento são trabalhados juntos, em posições que podem ser adaptadas a cada fase.")), METODO,
  ("Antes de começar", P("Converse com quem acompanha o seu pré-natal e pergunte se há alguma restrição para exercícios. Traga essa informação para a avaliação.", "Sangramento, contrações, tontura ou perda de líquido são sinais para parar e procurar atendimento médico.")),
  ("Depois que o bebê nasce", P("A volta respeita a liberação médica, o tipo de parto e a sua rotina nova. A avaliação é refeita para entender como o corpo está agora."))],
 [("Nunca fiz Pilates. Posso começar grávida?", "Muitas mulheres começam na gestação. O ponto de partida é a liberação de quem acompanha o seu pré-natal e a avaliação individual no estúdio."), ("Em que fase da gestação posso começar?", "Depende da sua gestação e da orientação do seu pré-natal. Conte de quantas semanas você está na primeira mensagem."), ("E no pós-parto?", "O estúdio também recebe mulheres no pós-parto, depois da liberação médica.")], "Estou grávida e quero agendar uma avaliação.", "achado")

interna("pilates-para-dor-nas-costas-novo-hamburgo.html", "Pilates para dor nas costas", "Pilates para dor nas costas em Novo Hamburgo | Pâmela Scarpatti", "Dor na lombar, no pescoço ou nas costas? Pilates com avaliação individual e olhar de fisioterapia no Centro de Novo Hamburgo. Agende pelo WhatsApp.",
 "Pilates para dor nas costas em Novo Hamburgo", "Se você já tentou só alongar e a dor voltou, talvez falte um plano feito para o seu caso.", "pilates-extensao-coluna", "Extensão de coluna no tapete durante exercício de Pilates",
 [("O que o Pilates trabalha", P("Força do tronco, mobilidade da coluna e do quadril, respiração e consciência de como você se move. São pontos que costumam pesar em quem passa o dia sentado, em pé ou carregando peso.", "O objetivo é ajudar no alívio da dor e devolver confiança para as tarefas do dia a dia.")), METODO,
  ("Recursos que podem somar", P("Conforme a avaliação, o trabalho pode contar com liberação miofascial, dry needling, ventosaterapia e massoterapia como apoio aos exercícios.")),
  ("Quando procurar um médico antes", P("Dor depois de uma queda, com febre, perda de força, dormência na região íntima ou dificuldade para controlar urina ou fezes precisa de atendimento médico imediato."))],
 [("Pilates ajuda na dor lombar?", "O exercício orientado é uma das formas de cuidado mais usadas para dor lombar persistente, e o Pilates é uma das opções. O resultado varia de pessoa para pessoa, por isso o plano parte de uma avaliação."), ("Tenho hérnia de disco. Posso fazer?", "Leve seus exames e o que o seu médico orientou para a avaliação. É a partir disso que se define se e como começar."), ("É melhor aparelho ou solo?", "O estúdio trabalha com os dois. A escolha depende do que a avaliação mostrar.")], "Tenho dor nas costas e quero agendar uma avaliação.", "grata")

def cid(nome, arq, km, caminho, foto, alt, horario, depo, abertura, perg):
    rota = f'https://www.google.com/maps/dir/?api=1&amp;origin={quote(nome + " - RS")}&amp;destination={DEST}'
    interna(arq, nome, f"Pilates perto de {nome} | Pâmela Scarpatti", f"Mora em {nome} e procura Pilates? O estúdio da Pâmela Scarpatti fica a cerca de {km}, no Centro de Novo Hamburgo. Avaliação individual e acompanhamento próximo.",
     f"Pilates para quem mora em {nome}", abertura, foto, alt,
     [("Como chegar", P(f"O estúdio fica na R. Côrte Real, 61, sala 404, no Centro de Novo Hamburgo, a cerca de {km} do centro de {nome}. {caminho}", f'<a class="lk" href="{rota}" data-cta="rota-{arq[8:-5]}">Abrir a rota no Google Maps</a>')), ("Horários que ajudam no trajeto", P(horario)), METODO],
     [(f"O estúdio fica em {nome}?", f"Não. O estúdio fica no Centro de Novo Hamburgo, a cerca de {km} do centro de {nome}.")] + perg, f"Moro em {nome} e quero agendar uma avaliação.", depo, nome)
cid("Estância Velha", "pilates-estancia-velha.html", "8 km", "O acesso mais comum é pela BR-116.", "pilates-mobilidade-alongamento-lateral", "Pâmela Scarpatti em alongamento lateral de Pilates", "De segunda a quinta o estúdio atende até 19h30, uma opção para quem volta do trabalho no fim do dia.", "terapia", "O estúdio da Pâmela fica na cidade ao lado, com avaliação individual e um plano feito para o seu corpo.",
 [("Vocês atendem idosos?", "Sim. O estúdio recebe gestantes, adultos e idosos, sempre a partir de uma avaliação individual."), ("Como marco a primeira visita?", "Pelo WhatsApp (51) 99283-1379. Diga que vem de Estância Velha e qual turno prefere.")])
cid("Ivoti", "pilates-ivoti.html", "14 km", "O caminho mais comum é descer pela BR-116.", "pilates-respiracao-bem-estar", "Pâmela Scarpatti em pausa de respiração no tapete", "Terça e quinta de manhã o atendimento vai até 13h, e na sexta até 13h30. Dá para encaixar com outros compromissos em Novo Hamburgo.", "gest", "Vale a descida até o Centro de Novo Hamburgo: aqui, quem avalia você é quem acompanha cada etapa.",
 [("Vale a pena vir de Ivoti?", "Se você procura avaliação individual e a mesma profissional do começo ao fim, converse com a Pâmela antes de decidir. Pelo WhatsApp ela explica como funciona."), ("Gestantes de Ivoti podem fazer?", "Sim, com liberação de quem acompanha o pré-natal. Conte de quantas semanas você está na primeira mensagem.")])
cid("Campo Bom", "pilates-campo-bom.html", "9 km", "Um dos caminhos é pela RS-239.", "pilates-solo-extensao", "Pâmela Scarpatti sorrindo durante exercício de Pilates no solo", "O estúdio abre às 7h30 de segunda a sexta, uma opção para quem prefere se movimentar antes do trabalho.", "grata", "Dor, gestação, postura ou vontade de se mover melhor: o plano parte de você, a poucos quilômetros de casa.",
 [("Preciso de encaminhamento médico?", "Se você está em tratamento, gestante ou se recuperando de lesão ou cirurgia, traga a orientação de quem acompanha você para a avaliação."), ("O que o estúdio oferece além do Pilates?", "Fisioterapia, liberação miofascial, dry needling, ventosaterapia, massoterapia e laser ILIB, conforme a avaliação.")])

(RAIZ / "robots.txt").write_text("User-agent: *\nAllow: /\n" + (f"Sitemap: {SITE}/sitemap.xml\n" if SITE else ""))
if SITE:
    us = "".join(f"<url><loc>{SITE}/{'' if p.name == 'index.html' else p.name}</loc></url>" for p in sorted(RAIZ.glob("*.html")))
    (RAIZ / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{us}</urlset>')
print("ok", [p.name for p in RAIZ.glob("*.html")])
