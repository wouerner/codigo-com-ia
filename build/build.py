# -*- coding: utf-8 -*-
"""Gera o site estatico do curso em ../site."""
import html
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site")
sys.path.insert(0, HERE)

from build_material import build_material1
from build_praticas import build_praticas
from build_requisitos import build_requisitos
from content_week_1 import WEEK_1
from content_weeks_1_4 import WEEKS_1_4
from content_weeks_5_8 import WEEKS_5_8

WEEKS = [WEEK_1] + WEEKS_1_4 + WEEKS_5_8
for _w in WEEKS:
    _w["slug"] = "semana-%d.html" % _w["n"]

SITE_NAME = "Código com IA"
TAGLINE = "Curso online para devs júnior: codificação agêntica do pedido ao deploy"


def esc(t):
    return html.escape(str(t), quote=True)


def code_block(body, label=None):
    lines = []
    for ln in body.split("\n"):
        stripped = ln.lstrip()
        safe = esc(ln)
        if stripped.startswith("#") or stripped.startswith("//"):
            lines.append('<span class="c">%s</span>' % safe)
        else:
            lines.append(safe)
    out = ""
    if label:
        out += '<p style="font-family:var(--mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-3);margin:18px 0 0">%s</p>' % esc(label)
    out += "<pre><code>%s</code></pre>" % "\n".join(lines)
    return out


def head(title, desc, page_class=""):
    return """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-FVRT6Q2NX0"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-FVRT6Q2NX0');
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta property="og:type" content="website">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:image" content="https://codigo-com-ia-curso-de-codificacao-agentica-para-jwrkz28xyx.openbot.site/assets/og.png">
<meta property="og:image:alt" content="Código com IA: curso online de codificação agêntica para devs júnior">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="theme-color" content="#faf7fa">
<script>try{var t=localStorage.getItem("curso-ia-theme");if(!t){t=window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"}if(t==="dark"){document.documentElement.setAttribute("data-theme","dark")}}catch(e){}</script>
<link rel="stylesheet" href="assets/style.css?v=10">
</head>
<body%s>
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
""" % (esc(title), esc(desc), esc(title), esc(desc), (' class="%s"' % page_class) if page_class else "")


def header(active=""):
    links = [
        ("index.html", "O curso", "curso"),
        ("requisitos.html", "Requisitos", "requisitos"),
        ("index.html#semanas", "Semanas", "semanas"),
        ("slides.html", "Slides", "slides"),
        ("recursos.html", "Recursos", "recursos"),
    ]
    out = [
        '<div class="top-banner" role="region" aria-label="Inscrições abertas"><div class="wrap top-banner-inner">'
        '<span><strong>Inscrições abertas</strong> — Turma de janeiro (início em 04/01, segundas e quintas às 21h)</span>'
        '<a class="top-banner-btn" href="https://docs.google.com/forms/d/e/1FAIpQLSe6az9_JnEHQsYiDcVWmDUyw3YcUIhagbJRLgAKlxLz4Nl9hQ/viewform?usp=header" target="_blank" rel="noopener noreferrer">Inscrever-se agora ↗</a>'
        '</div></div>',
        '<header class="site-header"><div class="wrap">',
    ]
    out.append('<a class="brand" href="index.html"><span class="brand-mark">&gt;_</span><span>Código com IA<small>do prompt ao deploy</small></span></a>')
    out.append('<nav class="nav" aria-label="Navegação principal">')
    for href, label, key in links:
        cls = []
        if key == active:
            cls.append("active")
        out.append('<a href="%s"%s>%s</a>' % (href, (' class="%s"' % " ".join(cls)) if cls else "", label))
    out.append('<button class="theme-toggle" id="theme-toggle" type="button" aria-label="Ativar tema escuro" title="Alternar tema claro e escuro"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button>')
    out.append("</nav></div></header>")
    return "\n".join(out)


def footer():
    return """<footer class="site-footer">
  <div class="footer-bar" aria-hidden="true"></div>
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="index.html"><span class="brand-mark">&gt;_</span><span>Código com IA<small>do prompt ao deploy</small></span></a>
        <p class="footer-desc">Curso online de 7 semanas de codificação agêntica para devs júnior, com encontros ao vivo, exercícios práticos e slides.</p>
        <a class="footer-pill" href="https://www.soujunior.tech/" target="_blank" rel="noopener noreferrer">Iniciativa SouJunior ↗</a>
      </div>
      <div class="footer-col">
        <h4>Trilha</h4>
        <a href="index.html">O curso</a>
        <a href="requisitos.html">Requisitos e agentes grátis</a>
        <a href="slides.html">Slides das aulas</a>
        <a href="aulas-praticas.html">Aulas práticas (21 ideias)</a>
        <a href="recursos.html">Recursos e materiais</a>
      </div>
      <div class="footer-col">
        <h4>Comunidade</h4>
        <a href="https://www.soujunior.tech/" target="_blank" rel="noopener noreferrer">Site da SouJunior ↗</a>
        <a href="https://github.com/wouerner/codigo-com-ia" target="_blank" rel="noopener noreferrer">Código no GitHub ↗</a>
        <a href="https://github.com/wouerner" target="_blank" rel="noopener noreferrer">Wouerner no GitHub ↗</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>Feito com preguiça por <a href="https://github.com/wouerner" target="_blank" rel="noopener noreferrer"><b>Wouerner</b></a>, iniciativa <a href="https://www.soujunior.tech/" target="_blank" rel="noopener noreferrer">SouJunior</a> (CNPJ 32.944.459/0001-30)</span>
      <span>7 encontros ao vivo, segundas e quintas às 21h</span>
    </div>
  </div>
</footer>
<script src="assets/site.js?v=3"></script>
"""


# ---------------------------------------------------------------------------
# Index
# ---------------------------------------------------------------------------

def build_index():
    cards = []
    for w in WEEKS:
        cards.append("""<a class="week-card" href="%s">
<span class="week-num">Semana %02d</span>
<h3>%s</h3>
<p>%s</p>
<span class="arrow">Abrir aula →</span>
</a>""" % (w["slug"], w["n"], esc(w["title"]), esc(w["tagline"])))

    doc = head(
        "Código com IA · Curso de codificação agêntica para devs júnior",
        "Curso online de 7 semanas para desenvolvedores júnior: aprenda a dirigir agentes de IA com especificação, testes, revisão e prática real. Aulas, exercícios e slides.",
    )
    doc += header("curso")
    doc += """
<main id="conteudo">
<section class="hero">
  <div class="wrap">
    <p class="hero-meta">Curso online, início em 04/01/2027, segundas e quintas às 21h</p>
    <h1>Código com IA:<br>do prompt ao deploy</h1>
    <p class="lead">Aprenda a dirigir agentes de IA com contexto, testes e revisão de código.</p>
    <div class="meta-row">
      <span class="chip"><b>7</b> encontros ao vivo</span>
      <span class="chip"><b>Seg e Qui</b> a partir das 21h</span>
      <span class="chip"><b>90 min</b> por encontro</span>
    </div>
    <div class="meta-row" style="margin-top:24px">
      <a class="btn-primary" href="https://docs.google.com/forms/d/e/1FAIpQLSe6az9_JnEHQsYiDcVWmDUyw3YcUIhagbJRLgAKlxLz4Nl9hQ/viewform?usp=header" target="_blank" rel="noopener noreferrer">Inscrever-se no curso</a>
      <a class="btn-secondary" href="#cronograma">Ver cronograma</a>
      <a class="btn-secondary" href="requisitos.html">Requisitos e agentes grátis</a>
      <a class="btn-secondary" href="slides.html">Abrir os slides</a>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="section-head">
      <h2>A tese do curso</h2>
      <p>A programação mudou, e ninguém está preparando os novos profissionais para essa realidade.</p>
    </div>
    <p style="max-width:64ch;color:var(--ink-2);font-size:18px;margin-top:0">A <strong>SouJunior</strong> agora está fazendo a sua parte. Quem está começando não precisa competir com a IA escrevendo mais rápido: precisa aprender a <strong>dirigir</strong> o agente, decompor o problema, dar contexto, revisar com critério e provar que o código funciona. O curso ensina o ciclo inteiro, não atalhos de prompt.</p>
    <div class="flow" style="display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:24px;font-family:var(--mono);font-size:13px">
      <span class="chip">Problema</span><span style="color:var(--ink-3)">→</span>
      <span class="chip">Especificar</span><span style="color:var(--ink-3)">→</span>
      <span class="chip">Planejar com agente</span><span style="color:var(--ink-3)">→</span>
      <span class="chip">Teste que falha (TDD)</span><span style="color:var(--ink-3)">→</span>
      <span class="chip">Implementar em passos</span><span style="color:var(--ink-3)">→</span>
      <span class="chip">Revisar e provar</span><span style="color:var(--ink-3)">→</span>
      <span class="chip chip-solid">PR e deploy</span>
    </div>
  </div>
</section>

<section id="semanas" style="background:var(--bg-2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
  <div class="wrap">
    <div class="section-head">
      <h2>As 7 semanas</h2>
      <p>Cada semana tem aula, exercício prático e um baralho de slides próprio.</p>
    </div>
    <div class="grid cols-4">
      @@CARDS@@
    </div>
  </div>
</section>

<section id="cronograma">
  <div class="wrap">
    <div class="section-head">
      <h2>Cronograma da turma</h2>
      <p>Início em 4 de janeiro de 2027, com 2 encontros por semana às segundas e quintas-feiras a partir das 21h.</p>
    </div>
    <div class="timeline">
      <div class="timeline-row"><div class="timeline-time">Seg, 04/01 às 21h</div><div><h3><a href="semana-1.html">Encontro 1: Prompt engineering e como a IA funciona</a></h3><p>Como o modelo gera código, anatomia de um bom prompt e critérios de aceite.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Qui, 07/01 às 21h</div><div><h3><a href="semana-2.html">Encontro 2: Do pedido à especificação</a></h3><p>Transformar pedido vago em especificação testável e casos de borda.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Seg, 11/01 às 21h</div><div><h3><a href="semana-3.html">Encontro 3: Contexto é tudo</a></h3><p>Escrever AGENTS.md e entregar contexto cirúrgico para o agente.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Qui, 14/01 às 21h</div><div><h3><a href="semana-4.html">Encontro 4: Ciclo agêntico</a></h3><p>Feature com TDD (testes antes do código) e commits pequenos.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Seg, 18/01 às 21h</div><div><h3><a href="semana-5.html">Encontro 5: Revisar código de IA</a></h3><p>Encontrar dependência desnecessária, segredos e falhas de validação.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Qui, 21/01 às 21h</div><div><h3><a href="semana-6.html">Encontro 6: Debug agêntico</a></h3><p>Sair do loop quando o agente insiste no mesmo erro.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Seg, 25/01 às 21h</div><div><h3><a href="semana-7.html">Encontro 7: Manter e evoluir</a></h3><p>Refatorar código legado sem quebrar testes e fechar a trilha.</p></div></div>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="section-head">
      <h2>Como funciona cada encontro</h2>
      <p>O mesmo ritmo em todos os encontros, para criar hábito.</p>
    </div>
    <div class="grid cols-2" style="align-items:start">
      <div class="timeline">
        <div class="timeline-row"><div class="timeline-time">15 min</div><div><h3>Conceito</h3><p>Uma ideia central, com exemplo real de mercado. Sem matemática.</p></div></div>
        <div class="timeline-row"><div class="timeline-time">45 min</div><div><h3>Ao vivo</h3><p>O instrutor resolve um problema do zero, errando de propósito e mostrando como perceber.</p></div></div>
        <div class="timeline-row"><div class="timeline-time">20 min</div><div><h3>Prática guiada</h3><p>A turma repete o exercício ali mesmo, tirando dúvidas de ferramenta e de git.</p></div></div>
        <div class="timeline-row"><div class="timeline-time">10 min</div><div><h3>Fechamento</h3><p>Checklist da semana, combinados e a ponte para o próximo encontro.</p></div></div>
      </div>
      <div class="card">
        <h3>Online, ao vivo e com prática</h3>
        <p style="margin-bottom:16px">Os encontros acontecem online, duas vezes por semana (segundas e quintas-feiras, a partir das 21h), com 90 minutos cada. Entre um encontro e outro, cada pessoa pratica no próprio repositório, com revisões entre colegas.</p>
        <ul class="ticks">
          <li>Turma pequena: 15 a 25 pessoas</li>
          <li>Exercícios em evolução: cada semana usa o que a anterior produziu</li>
          <li>Slides de cada encontro e um <a href="aulas-praticas.html">banco de ideias para as práticas</a></li>
          <li>Linguagem base: TypeScript ou Python</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<section style="padding-top:0">
  <div class="wrap">
    <div class="section-head"><h2>O que você sai sabendo fazer</h2></div>
    <div class="grid cols-3">
      <div class="card"><h3>Semana 1: Prompt engineering na prática</h3><p>Entender como a IA funciona e montar prompts com contexto, restrições, exemplos e critérios de aceite.</p></div>
      <div class="card"><h3>Semana 2: Especificar antes de pedir</h3><p>Transformar um pedido vago em uma spec de uma página com critérios testáveis e casos de borda.</p></div>
      <div class="card"><h3>Semanas 3 e 4: Dirigir o agente</h3><p>Dar contexto cirúrgico, planejar antes de codar e implementar com TDD (teste primeiro), em commits pequenos.</p></div>
      <div class="card"><h3>Semanas 5 e 6: Revisar e depurar</h3><p>Achar defeito em código que parece pronto e consertar bug com reprodução, hipótese e prova.</p></div>
      <div class="card"><h3>Semana 7: Refatorar com rede</h3><p>Mexer em legado sem quebrar comportamento, usando testes de caracterização e passos reversíveis.</p></div>
      <div class="card"><h3>Sempre: Assinar o que entrega</h3><p>Transparência sobre o que a IA fez e responsabilidade sobre cada linha do PR.</p></div>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="wrap">
    <div>
      <h2>Pronto para dirigir agentes de IA?</h2>
      <p>Turma com início em 04/01/2027 (segundas e quintas às 21h). Inscrição de R$ 10,00 paga apenas após aprovação pelo LinkedIn.</p>
    </div>
    <a class="btn-primary" href="https://docs.google.com/forms/d/e/1FAIpQLSe6az9_JnEHQsYiDcVWmDUyw3YcUIhagbJRLgAKlxLz4Nl9hQ/viewform?usp=header" target="_blank" rel="noopener noreferrer">Inscrever-se no curso</a>
  </div>
</section>
</main>
"""
    doc = doc.replace("@@CARDS@@", "\n".join(cards))
    doc += footer() + "</body>\n</html>\n"
    write("index.html", doc)


# ---------------------------------------------------------------------------
# Week pages
# ---------------------------------------------------------------------------

def build_week(w):
    n = w["n"]
    toc = [
        ("objetivos", "O que você leva"),
        ("conceitos", "Conceitos"),
        ("roteiro", "Roteiro do encontro"),
        ("exercicio", "Exercício da semana"),
        ("armadilhas", "Armadilhas"),
    ]
    if w.get("material"):
        toc.append(("material", "Material de apoio"))
    toc.append(("slides", "Slides"))
    mat_items = w.get("material", [])
    material_html = ""
    if mat_items:
        cards = "".join(
            '<a class="week-card" href="%s"><span class="week-num">MATERIAL DE APOIO</span><h3>%s</h3><p>%s</p><span class="arrow">Abrir material →</span></a>'
            % (m["href"], esc(m["title"]), esc(m["desc"]))
            for m in mat_items
        )
        material_html = '<section id="material" style="padding:0"><h2>Material de apoio</h2><div class="grid cols-1" style="margin-top:16px">%s</div></section>' % cards
    doc = head(
        "Semana %d · %s · Código com IA" % (n, w["title"]),
        "%s: %s" % (w["title"], w["tagline"]),
    )
    doc += header("semanas")
    doc += """
<header class="page-hero"><div class="wrap">
  <p class="hero-meta">Semana %d de 7, encontro de 90 min</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <div class="meta-row">
    <span class="chip"><b>Encontro</b> 90 min ao vivo</span>
    <span class="chip"><b>Prática</b> 2–3 h</span>
    <span class="chip"><b>Entrega</b> exercício individual</span>
    <a class="chip chip-solid" href="slides.html#s%d-0" style="text-decoration:none">Abrir slides da semana</a>
  </div>
</div></header>

<div class="wrap article">
<main id="conteudo">
  <section id="objetivos" style="padding:0">
    <h2 style="margin-top:0">O que você leva desta semana</h2>
    <ul class="ticks" style="margin-top:16px">
      %s
    </ul>
  </section>

  <section id="conceitos" style="padding:0">
    <h2>Conceitos</h2>
    <div class="grid cols-2" style="margin-top:20px">
      %s
    </div>
  </section>

  <section id="roteiro" style="padding:0">
    <h2>Roteiro do encontro</h2>
    <div class="timeline" style="margin-top:14px">
      %s
    </div>
  </section>

  <section id="exercicio" style="padding:0">
    <h2>Exercício da semana</h2>
    <div class="exercise">
      <p class="label">Prática · vale nota</p>
      <h3>%s</h3>
      <p>%s</p>
      <h3 style="font-family:var(--sans);font-size:15px;font-weight:700;margin-top:22px">Passo a passo</h3>
      <ol class="steps check" style="margin-top:10px">
        %s
      </ol>
      %s
      <div class="callout tip"><p><b>Dica:</b> %s</p></div>
      <div class="grid cols-2" style="margin-top:18px;gap:24px">
        <div>
          <h3 style="font-size:14px;text-transform:uppercase;letter-spacing:.06em;color:var(--ink-3)">O que entregar</h3>
          <ul class="clean" style="margin-top:8px">%s</ul>
        </div>
        <div>
          <h3 style="font-size:14px;text-transform:uppercase;letter-spacing:.06em;color:var(--ink-3)">Critérios de aceite do exercício</h3>
          <ul class="clean" style="margin-top:8px">%s</ul>
        </div>
      </div>
    </div>
  </section>

  <section id="armadilhas" style="padding:0">
    <h2>Armadilhas comuns</h2>
    <div class="grid cols-1" style="margin-top:18px;gap:12px">
      %s
    </div>
  </section>

  <section id="slides" style="padding:0">
    <h2>Slides do encontro</h2>
    <div class="card" style="margin-top:16px;display:flex;gap:18px;align-items:center;justify-content:space-between;flex-wrap:wrap">
      <div>
        <h3 style="margin-bottom:4px">Baralho da Semana %d</h3>
        <p>%d slides para conduzir o encontro do início ao fechamento. Setas do teclado navegam, Esc volta para o curso.</p>
      </div>
      <a href="slides.html#s%d-0" style="background:var(--solid);color:#fff;text-decoration:none;padding:11px 18px;border-radius:10px;font-weight:600;font-size:14px;white-space:nowrap">▶ Apresentar</a>
    </div>
  </section>

  %s
  <div class="callout warn" style="margin-top:36px"><p><b>Para a próxima semana:</b> %s</p></div>

  <div class="pager">
    %s
    %s
  </div>
</main>

<aside class="toc" aria-label="Nesta página">
  <p>Nesta aula</p>
  %s
</aside>
</div>
""" % (
        n,
        esc(w["title"]),
        esc(w["idea"]),
        n,
        "\n".join("<li>%s</li>" % esc(o) for o in w["objetivos"]),
        "\n".join('<div class="card"><span class="tag">Conceito</span><h3>%s</h3><p>%s</p></div>' % (esc(c["t"]), esc(c["d"])) for c in w["conceitos"]),
        "\n".join('<div class="timeline-row"><div class="timeline-time">%s</div><div><h3>%s</h3><p>%s</p></div></div>' % (esc(t), esc(ti), esc(d)) for t, ti, d in w["roteiro"]),
        esc(w["exercicio"]["titulo"]),
        esc(w["exercicio"]["cenario"]),
        "\n".join('<li><label style="display:flex;gap:11px;align-items:flex-start;cursor:pointer"><input type="checkbox" class="progress-check" data-key="s%d-p%d"><span>%s</span></label></li>' % (n, i, esc(s)) for i, s in enumerate(w["exercicio"]["passos"], 1)),
        code_block(w["exercicio"]["code"]["body"], w["exercicio"]["code"]["label"]),
        esc(w["exercicio"]["dica"]),
        "\n".join("<li>%s</li>" % esc(e) for e in w["exercicio"]["entrega"]),
        "\n".join("<li>%s</li>" % esc(c) for c in w["exercicio"]["criterios"]),
        "\n".join('<div class="card"><h3>%s</h3><p>%s</p></div>' % (esc(a["t"]), esc(a["d"])) for a in w["armadilhas"]),
        n,
        len(w["slides"]),
        n,
        material_html,
        esc(w["proximo"]),
        '<a href="semana-%d.html"><small>← Anterior</small>Semana %d · %s</a>' % (n - 1, n - 1, WEEKS[n - 2]["title"] if n > 1 else ""),
        '<a class="next" href="semana-%d.html"><small>Próxima →</small>Semana %d · %s</a>' % (n + 1, n + 1, WEEKS[n]["title"]) if n < 7 else '<a class="next" href="recursos.html"><small>Próxima →</small>Recursos e materiais de apoio</a>',
        "\n".join('<a href="#%s">%s</a>' % (a, esc(b)) for a, b in toc),
    )
    if n == 1:
        doc = doc.replace('<a href="semana-0.html"><small>← Anterior</small>Semana 0 · </a>', '<a href="index.html"><small>← Anterior</small>O curso</a>')
    doc += footer() + "</body>\n</html>\n"
    write(w["slug"], doc)


# ---------------------------------------------------------------------------
# Slides
# ---------------------------------------------------------------------------

def slide_html(w, s, idx, total):
    kicker = "Semana %d · %s" % (w["n"], w["title"])
    k = s["kind"]
    body = ""
    if k == "title":
        body = '<p class="kicker">%s</p><h1>%s</h1><p>%s</p>' % (esc(s["kicker"]), esc(s["title"]), esc(s["sub"]))
    elif k == "big":
        body = '<p class="kicker">%s</p><p class="big">%s</p>' % (esc(kicker), s["text"])
    elif k == "bullets":
        body = '<p class="kicker">%s</p><h2>%s</h2><ul>%s</ul>' % (esc(kicker), esc(s["title"]), "".join("<li>%s</li>" % esc(i) for i in s["items"]))
    elif k == "cols":
        body = '<p class="kicker">%s</p><h2>%s</h2><div class="cols"><div class="box"><h3>%s</h3><ul>%s</ul></div><div class="box"><h3>%s</h3><ul>%s</ul></div></div>' % (
            esc(kicker), esc(s["title"]), esc(s["left_title"]), "".join("<li>%s</li>" % esc(i) for i in s["left"]),
            esc(s["right_title"]), "".join("<li>%s</li>" % esc(i) for i in s["right"]),
        )
    elif k == "demo":
        body = '<p class="kicker">%s · ao vivo</p><h2>%s</h2><ul>%s</ul><p class="foot">Instrutor compartilha a tela. Turma pergunta a qualquer momento.</p>' % (
            esc(kicker), esc(s["title"]), "".join("<li>%s</li>" % esc(i) for i in s["items"]),
        )
    elif k == "exercise":
        body = '<p class="kicker">%s · exercício</p><h2>%s</h2><ul>%s</ul><p class="foot">Entrega e critérios completos na página da semana.</p>' % (
            esc(kicker), esc(s["title"]), "".join("<li>%s</li>" % esc(i) for i in s["items"]),
        )
    elif k == "code":
        body = '<p class="kicker">%s</p><h2>%s</h2>%s' % (esc(kicker), esc(s["title"]), code_block(s["body"]))
    return '<section class="slide" data-deck="%d" data-idx="%d" id="s%d-%d">%s</section>' % (
        w["n"], idx, w["n"], idx, body
    )


def build_slides():
    options = "".join('<option value="%d">Semana %d · %s</option>' % (w["n"], w["n"], esc(w["title"])) for w in WEEKS)
    slides = []
    for w in WEEKS:
        total = len(w["slides"])
        for i, s in enumerate(w["slides"]):
            slides.append(slide_html(w, s, i, total))
    doc = head("Slides · Código com IA", "Baralhos de slides dos 8 encontros do curso Código com IA: codificação agêntica para devs júnior.", "slides-body")
    doc += """<div class="deck-bar">
  <span class="brand-mark">&gt;_</span>
  <a href="index.html"><b>Código com IA</b></a>
  <span style="opacity:.5">/</span>
  <label for="deck-pick" style="position:absolute;left:-9999px">Escolher semana</label>
  <select id="deck-pick">%s</select>
  <span class="spacer"></span>
  <a href="index.html">Voltar ao curso</a>
  <span id="deck-link"></span>
</div>
%s
<div class="deck-nav">
  <button id="prev" aria-label="Slide anterior">←</button>
  <span id="counter">1 / 10</span>
  <button id="next" aria-label="Próximo slide">→</button>
</div>
<div class="progress" id="progress"></div>
<script src="assets/site.js"></script>
</body>
</html>
""" % (options, "\n".join(slides))
    write("slides.html", doc)


# ---------------------------------------------------------------------------
# Projeto final
# ---------------------------------------------------------------------------

def build_projeto():
    doc = head("Projeto final e avaliação · Código com IA", "Projeto final em dupla, entregáveis, cronograma e rubrica de avaliação do curso Código com IA.")
    doc += header("projeto")
    doc += """
<header class="page-hero"><div class="wrap">
  <p class="eyebrow">Semanas 5 a 8</p>
  <h1>Projeto final e avaliação</h1>
  <p class="lead">O projeto junta tudo: uma feature real, com spec, commits pequenos, testes, revisão de um colega e um postmortem honesto. É a prova de que você sabe conduzir IA, não apenas pedir código.</p>
  <div class="meta-row">
    <span class="chip"><b>Formato</b> em dupla</span>
    <span class="chip"><b>Início</b> Semana 5</span>
    <span class="chip"><b>Entrega</b> Semana 8</span>
    <span class="chip"><b>Demo</b> 5 minutos</span>
  </div>
</div></header>

<div class="wrap article">
<main id="conteudo">
  <section style="padding:0">
    <h2 style="margin-top:0">Dois caminhos</h2>
    <div class="grid cols-2" style="margin-top:20px">
      <div class="card"><span class="tag">Caminho A</span><h3>Feature em produto real</h3><p>Uma melhoria pequena no produto da empresa de uma das pessoas da dupla, com aprovação do time e uma pessoa revisando ao final. É o caminho mais perto do trabalho de verdade.</p></div>
      <div class="card"><span class="tag">Caminho B</span><h3>App próprio em dupla</h3><p>Aplicativo pequeno e útil, com autenticação, uma regra de negócio de verdade e testes. Escolham algo que vocês mesmos usariam.</p></div>
    </div>
  </section>

  <section style="padding:0">
    <h2>Entregáveis</h2>
    <ul class="ticks" style="margin-top:16px">
      <li>Repositório com README, <code>AGENTS.md</code> e histórico de commits legível</li>
      <li>Spec de uma página em uma issue, com critérios de aceite numerados</li>
      <li>Três PRs revisados por outra dupla, com comentários de verdade</li>
      <li>Testes automatizados verdes provando os critérios de aceite</li>
      <li><code>POSTMORTEM.md</code> com acertos, erros, o que a IA fez e o que foi corrigido</li>
      <li>Demo de 5 minutos ao vivo, ou vídeo de até 3 minutos</li>
    </ul>
  </section>

  <section style="padding:0">
    <h2>Cronograma</h2>
    <div class="timeline" style="margin-top:14px">
      <div class="timeline-row"><div class="timeline-time">Semana 5</div><div><h3>Fundação</h3><p>Escolham o caminho, criem o repositório com README e AGENTS.md, abram a issue com a spec de uma página.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Semana 6</div><div><h3>Primeira fatia</h3><p>Teste antes do código. Primeiro PR. Revisão em dupla antes de abrir.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Semana 7</div><div><h3>Revisão cruzada</h3><p>Cada dupla revisa o repositório de outra, com o checklist da Semana 5. Corrigem o que foi apontado.</p></div></div>
      <div class="timeline-row"><div class="timeline-time">Semana 8</div><div><h3>Demo day</h3><p>Apresentação de 5 minutos, postmortem entregue e mesa redonda sobre carreira.</p></div></div>
    </div>
  </section>

  <section id="avaliacao" style="padding:0">
    <h2>Rubrica de avaliação</h2>
    <div class="table-wrap" style="margin-top:18px">
      <table>
        <tr><th>Critério</th><th>Peso</th><th>O que se observa</th></tr>
        <tr><td><b>Exercícios semanais</b></td><td><b>40%</b></td><td>Entrega no prazo, qualidade da verificação e evolução entre semanas.</td></tr>
        <tr><td><b>Projeto final</b></td><td><b>35%</b></td><td>Funciona de ponta a ponta, tem teste, histórico limpo e README honesto.</td></tr>
        <tr><td><b>Participação nas revisões</b></td><td><b>15%</b></td><td>Qualidade do feedback dado aos colegas: específico, respeitoso e útil.</td></tr>
        <tr><td><b>Postmortem</b></td><td><b>10%</b></td><td>Clareza sobre acertos, erros próprios e o que a IA errou no caminho.</td></tr>
      </table>
    </div>
    <h3 style="margin-top:28px">Nível de cada exercício</h3>
    <div class="grid cols-4" style="margin-top:14px">
      <div class="card"><span class="tag" style="background:var(--bg-2);color:var(--ink-3)">Nível 1</span><h3>Não fez</h3><p>Sem entrega ou sem evidência de execução.</p></div>
      <div class="card"><span class="tag warn-tag">Nível 2</span><h3>Fez com ajuda</h3><p>Chegou ao resultado com apoio do instrutor ou de um colega.</p></div>
      <div class="card"><span class="tag">Nível 3</span><h3>Fez sozinho</h3><p>Entregou o que foi pedido e consegue reproduzir o processo.</p></div>
      <div class="card"><span class="tag tag-solid">Nível 4</span><h3>Fez e explicou</h3><p>Além de entregar, explica a decisão em 3 frases e aponta uma limitação.</p></div>
    </div>
  </section>

  <section style="padding:0">
    <h2>Estrutura da demo de 5 minutos</h2>
    @@DEMO@@
  </section>

  <section style="padding:0">
    <h2>Modelo de postmortem</h2>
    @@POST@@
    <p>Copie para <code>POSTMORTEM.md</code> no repositório e preencha ao longo das semanas, não só na véspera.</p>
  </section>

  <section style="padding:0">
    <h2>O que a banca pergunta</h2>
    <ul class="clean" style="margin-top:16px">
      <li>Por que essa decisão e não outra? O que você perdeu ao escolhê-la?</li>
      <li>Qual foi o bug mais difícil e como você soube que tinha consertado?</li>
      <li>O que o agente errou que você só percebeu na revisão?</li>
      <li>Se a IA não existisse, o que você faria diferente nesse projeto?</li>
      <li>O que ficaria para a próxima pessoa fazer e por quê?</li>
    </ul>
  </section>

  <div class="pager">
    <a href="semana-8.html"><small>← Anterior</small>Semana 8 · Projeto final e carreira</a>
    <a class="next" href="recursos.html"><small>Próxima →</small>Recursos e materiais de apoio</a>
  </div>
</main>
<aside class="toc" aria-label="Nesta página">
  <p>Nesta página</p>
  <a href="#avaliacao">Rubrica de avaliação</a>
  <a href="semana-5.html">Semana 5 · Revisar código</a>
  <a href="semana-6.html">Semana 6 · Debug agêntico</a>
  <a href="semana-7.html">Semana 7 · Manter e evoluir</a>
  <a href="semana-8.html">Semana 8 · Projeto final</a>
</aside>
</div>
"""
    doc = doc.replace("@@DEMO@@", code_block("0:00  Problema em 2 frases: quem sofre e por que\n0:40  Demo do fluxo principal funcionando\n2:00  Uma decisao tecnica e por que foi tomada\n3:00  O que a IA errou no caminho e como foi pego\n4:00  Testes e revisao: a prova de que funciona\n4:30  O que fica para depois"))
    doc = doc.replace("@@POST@@", code_block("# POSTMORTEM.md\n\n## Problema\nQuem sofria e o que mudaria se funcionasse.\n\n## O que funcionou bem\nDuas ou tres coisas, com o motivo.\n\n## O que deu errado\nO bug mais caro, o desvio de plano, o retrabalho.\n\n## O que a IA fez e o que nos corrigimos\nExemplos concretos: trecho aceito, trecho refeito.\n\n## Decisoes e trade-offs\nO que escolhemos, o que abrimos mao.\n\n## O que fica para depois\nDivida tecnica consciente, com prioridade."))
    doc += footer() + "</body>\n</html>\n"
    write("projeto.html", doc)


# ---------------------------------------------------------------------------
# Recursos
# ---------------------------------------------------------------------------

def build_recursos():
    glossario = [
        ("Agente de codificação", "Programa de IA que lê arquivos, propõe e executa mudanças no seu projeto, não apenas responde texto."),
        ("Contexto", "Tudo o que o modelo considera naquela resposta: instruções, arquivos, histórico da conversa, regras do projeto."),
        ("Token", "Pedacinho de texto que o modelo processa. Custo e limite de contexto são contados em tokens, não em palavras."),
        ("Alucinação", "Resposta com forma convincente e conteúdo inventado, como uma função ou pacote que não existe."),
        ("Spec", "Especificação: o documento curto que diz o que entra, o que sai e quais critérios tornam a tarefa 'pronta'."),
        ("Critério de aceite", "Frase testável que só pode ser julgada como verdadeira ou falsa sobre o resultado."),
        ("Teste de caracterização", "Teste que trava o comportamento atual de código legado, inclusive esquisitices, para permitir refatorar com segurança."),
        ("Teste de regressão", "Teste criado depois de um bug para garantir que ele não volte."),
        ("PR (pull request)", "Pedido para juntar uma branch ao projeto principal, onde a revisão acontece."),
        ("Loop do agente", "Ciclo em que o mesmo erro volta depois das tentativas de correção. Sinal para parar de tentar e investigar."),
        ("Dívida técnica", "Atalho ou limitação assumida agora que vai custar trabalho mais tarde. Pode ser consciente, se registrada."),
    ]
    doc = head("Recursos e materiais de apoio · Código com IA", "AGENTS.md modelo, checklist de revisão de PR, glossário, antipadrões e cuidados de privacidade e custo do curso Código com IA.")
    doc += header("recursos")
    doc += """
<header class="page-hero"><div class="wrap">
  <p class="eyebrow">Materiais de apoio</p>
  <h1>Recursos do curso</h1>
  <p class="lead">Tudo o que você vai reutilizar durante as oito semanas e depois: modelo de regras do projeto, checklist de revisão, glossário e os cuidados que ninguém lembra de ensinar.</p>
</div></header>

<div class="wrap article">
<main id="conteudo">
  <section id="materiais" style="padding:0">
    <h2 style="margin-top:0">Materiais de apoio</h2>
    <div class="grid cols-3" style="margin-top:18px">
      <a class="week-card" href="aulas-praticas.html"><span class="week-num">PRÁTICAS</span><h3>Aulas práticas: 21 ideias</h3><p>Três exercícios por semana, com ponto de partida, passos, o que observar e variação. Mais seis aquecimentos de 5 minutos.</p><span class="arrow">Abrir banco de ideias →</span></a>
      <a class="week-card" href="material-semana-1.html"><span class="week-num">SEMANA 1</span><h3>Prompt engineering com exemplos</h3><p>Anatomia do prompt, template copiável, cinco comparações lado a lado e checklist antes de enviar.</p><span class="arrow">Abrir guia →</span></a>
      <a class="week-card" href="requisitos.html"><span class="week-num">AMBIENTE</span><h3>Requisitos e agentes gratuitos</h3><p>Instalação do opencode, requisitos de máquina, checklist e alternativas com uso gratuito.</p><span class="arrow">Preparar ambiente →</span></a>
    </div>
  </section>

  <section id="ambiente" style="padding:0">
    <h2 style="margin-top:0">Ambiente pronto na Semana 1</h2>
    <ul class="ticks" style="margin-top:16px">
      <li>Um editor de código (VS Code ou similar) e terminal</li>
      <li>Git e GitHub com uma conta funcionando, fluxo de branch e PR</li>
      <li>Um agente de código instalado e autenticado — o padrão do curso é o <a href="requisitos.html">opencode</a>, com alternativas gratuitas — sem prender a uma marca</li>
      <li>Uma linguagem só: TypeScript ou Python</li>
      <li>Um repositório da turma com os exercícios quebrados e as branches por semana</li>
      <li>Credenciais de teste, nunca credenciais reais, nos arquivos de exemplo</li>
    </ul>
    <div class="callout tip" style="margin-top:22px"><p><b>Monte o ambiente:</b> o guia de <a href="requisitos.html">requisitos e agentes gratuitos</a> traz os requisitos de máquina, o passo a passo de instalação do opencode, checklist e outros agentes com uso gratuito (Copilot Free, Antigravity, Cline, Kilo Code, Aider e mais).</p></div>
    <div class="callout tip"><p><b>Material da Semana 1:</b> o <a href="material-semana-1.html">guia de prompt engineering com exemplos</a> tem anatomia do prompt, template copiável, cinco comparações lado a lado e checklist antes de enviar.</p></div>
  </section>

  <section id="agents" style="padding:0">
    <h2>Modelo de <code>AGENTS.md</code></h2>
    <p>Copie para a raiz do seu projeto e adapte. Regra de ouro: no máximo 60 linhas, só o que muda uma decisão de código.</p>
    %s
  </section>

  <section id="checklist" style="padding:0">
    <h2>Checklist de revisão de PR</h2>
    <p>Use em todo PR, seu ou de colega. Marque os itens abaixo conforme for conferindo (o progresso fica salvo neste navegador).</p>
    <div class="card check" style="margin-top:16px">
      %s
    </div>
  </section>

  <section id="antipadroes" style="padding:0">
    <h2>Antipadrões que o curso combate</h2>
    <div class="table-wrap" style="margin-top:18px">
      <table>
        <tr><th>Antipadrão</th><th>Por que dói</th><th>O que ensinamos</th></tr>
        <tr><td><b>Aceitar tudo sem ler</b></td><td>Bug silencioso e dívida técnica</td><td>Ler e explicar cada trecho antes de commitar</td></tr>
        <tr><td><b>Prompt gigante</b></td><td>Agente se perde no meio</td><td>Contexto cirúrgico e plano em etapas</td></tr>
        <tr><td><b>Sem testes</b></td><td>Não há como provar que funciona</td><td>Teste antes, verificação a cada passo</td></tr>
        <tr><td><b>"Funciona na minha máquina"</b></td><td>Quebra no deploy</td><td>Reprodução e ambiente igual</td></tr>
        <tr><td><b>Colar código de outro lugar</b></td><td>Licença e segurança</td><td>Origem, licença e revisão</td></tr>
        <tr><td><b>Esconder o uso de IA</b></td><td>Perde a chance de aprender</td><td>Transparência no PR e no postmortem</td></tr>
      </table>
    </div>
  </section>

  <section id="cuidados" style="padding:0">
    <h2>Cuidados operacionais</h2>
    <div class="grid cols-2" style="margin-top:18px">
      <div class="card"><span class="tag warn-tag">Privacidade</span><h3>Não colar código proprietário em ferramenta pública</h3><p>Antes de usar o agente no trabalho, confira a política da empresa. Em dúvida, pergunte ao time de segurança e prefira a ferramenta aprovada.</p></div>
      <div class="card"><span class="tag warn-tag">Custo</span><h3>Assinatura ou token tem preço</h3><p>Cada pessoa precisa saber quanto o uso custa. Na Semana 1 há uma aula curta sobre isso, e os exercícios devem caber no plano mais barato.</p></div>
      <div class="card"><span class="tag warn-tag">Dependência</span><h3>Pelo menos duas semanas sem agente</h3><p>Há exercício sem IA nas Semanas 1, 2 e 7. Saber fazer sem ela é o que permite perceber quando ela erra.</p></div>
      <div class="card"><span class="tag warn-tag">Segredos</span><h3>Nunca no código, nunca no contexto</h3><p>Chave de API, token ou senha não entram no <code>AGENTS.md</code>, no prompt nem no repositório. Use variáveis de ambiente e credenciais de teste.</p></div>
    </div>
  </section>

  <section id="glossario" style="padding:0">
    <h2>Glossário sem enrolação</h2>
    <div class="table-wrap" style="margin-top:18px">
      <table>
        <tr><th>Termo</th><th>Em português claro</th></tr>
        %s
      </table>
    </div>
  </section>

  <div class="pager">
    <a href="semana-7.html"><small>← Anterior</small>Semana 7 · Manter e evoluir</a>
    <a class="next" href="index.html"><small>Próxima →</small>Voltar ao início do curso</a>
  </div>
</main>
<aside class="toc" aria-label="Nesta página">
  <p>Nesta página</p>
  <a href="#materiais">Materiais de apoio</a>
  <a href="#ambiente">Ambiente</a>
  <a href="#agents">Modelo de AGENTS.md</a>
  <a href="#checklist">Checklist de PR</a>
  <a href="#antipadroes">Antipadrões</a>
  <a href="#cuidados">Cuidados</a>
  <a href="#glossario">Glossário</a>
</aside>
</div>
""" % (
        code_block("""# Projeto meu-projeto

## Rodar
- npm install
- npm run dev
- npm test      (todos os testes devem passar)

## Stack
- TypeScript strict + React 18 + Vite
- Testes: Vitest + Testing Library
- Sem novos pacotes de UI sem combinar com o time

## Convencoes
- Componentes em src/components/PascalCase.tsx
- Regras de negocio ficam em src/domain, nunca no componente
- Datas trafegam como ISO string; formatacao so na borda

## Nunca
- Commitar segredo, .env ou credencial
- Mexer em migrations sem aviso
- Ignorar teste que esta falhando

## Antes de terminar
1. rodar npm test e npm run lint
2. explicar em 3 linhas o que mudou e por que
3. listar o que ficou fora, se algo ficou"""),
        "\n".join(
            '<label><input type="checkbox" class="progress-check" data-key="pr-%d"><span>%s</span></label>' % (i, esc(item))
            for i, item in enumerate([
                "Li o diff inteiro, não só o resumo do agente.",
                "Testei entrada vazia, enorme e com caracteres estranhos.",
                "Verifiquei se a rota ou função checa quem está pedindo.",
                "Nenhum segredo, token ou dado pessoal aparece em código, log ou erro.",
                "Cada dependência nova é necessária, tem manutenção e licença adequada.",
                "Erros foram tratados, não engolidos em silêncio.",
                "Os testes cobrem caso de borda, não só o caminho feliz.",
                "Rodei os testes eu mesmo e vi a saída verde.",
                "Consigo explicar em 3 frases o que mudou e por quê.",
            ])
        ),
        "\n".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % (esc(t), esc(d)) for t, d in glossario),
    )
    doc += footer() + "</body>\n</html>\n"
    write("recursos.html", doc)


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(content)


def main():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    build_index()
    for w in WEEKS:
        build_week(w)
    build_slides()
    build_recursos()
    build_material1({"head": head, "header": header, "footer": footer, "code_block": code_block, "esc": esc, "write": write})
    build_requisitos({"head": head, "header": header, "footer": footer, "code_block": code_block, "esc": esc, "write": write})
    build_praticas({"head": head, "header": header, "footer": footer, "esc": esc, "write": write})
    print("ok:", sorted(os.listdir(OUT)))


if __name__ == "__main__":
    main()
