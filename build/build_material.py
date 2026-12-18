# -*- coding: utf-8 -*-
"""Pagina de material de apoio da Semana 1: prompt engineering com exemplos."""


def build_material1(ctx):
    head = ctx["head"]
    header = ctx["header"]
    footer = ctx["footer"]
    code_block = ctx["code_block"]
    esc = ctx["esc"]
    write = ctx["write"]

    TEMPLATE = """# Papel e projeto
Voce e um(a) dev <linguagem> neste projeto: <uma linha sobre o produto>.
Stack e padroes: <cole do AGENTS.md o que importa para esta tarefa>.

# Tarefa
<UM verbo no infinitivo, um resultado concreto>.
Ex.: Implementar a funcao lerClientes(caminho) que le um CSV e devolve
lista de clientes validos e lista de erros.

# Contexto
- Arquivos relevantes: <caminho/arquivo.ts, outro/arquivo.ts>
- Entrada tipica: <exemplo real, com acentos e casos estranhos>
- Comportamento atual: <o que ja funciona ou o erro que aparece>

# Restricoes
- NAO <coisa proibida: adicionar dependencia, mexer em outro arquivo, alterar teste existente>
- Use apenas o que ja existe no projeto: <biblioteca, helpers>

# Criterios de aceite (cada um testavel como sim/nao)
CA-1: <situacao> -> <resultado esperado>
CA-2: <caso de borda> -> <resultado esperado>
CA-3: <erro> -> <mensagem ou codigo esperado>

# Formato da resposta
1. Plano em ate 3 linhas
2. Codigo completo dos arquivos alterados
3. Testes rodaveis cobrindo cada CA
Se algo estiver ambiguo, faca ate 3 perguntas antes de escrever codigo."""

    EXEMPLOS = [
        {
            "n": "01",
            "titulo": "Feature nova",
            "quando": "Quando você quer uma funcionalidade ou um trecho novo.",
            "ruim": "Faz um leitor de CSV de clientes que valida os dados.",
            "bom": "Tarefa: implementar lerClientes(caminho) -> { clientes, erros }. Contexto: cabecalho nome,email,telefone; separador , ou ; ; arquivo pode estar vazio. Restricoes: sem dependencias novas; nao lancar excecao nao tratada. Criterios: CA-1 arquivo vazio retorna listas vazias; CA-2 linha com colunas faltando vai para erros com numero da linha; CA-3 email sem @ vira erro 'email invalido'. Formato: plano em 3 linhas, codigo, 5 testes.",
            "mudou": ["O formato de entrada deixou de ser adivinhação.", "Cada critério virou um teste possível.", "As restrições impediram o agente de instalar um pacote inteiro para dividir texto."],
        },
        {
            "n": "02",
            "titulo": "Bug",
            "quando": "Quando algo falha e você quer uma correção que você consiga provar.",
            "ruim": "O filtro da lista não funciona direito, conserta aí.",
            "bom": "Sintoma: ao limpar o filtro e digitar de novo, o segundo item aparece duplicado. Reproducao: npm test -- filtro.test.ts -> Expected ['Ana','Bruno'], Received ['Ana','Bruno','Bruno']. Ja tentei limpar o estado no useEffect e nada mudou. Arquivo provavel: src/domain/filtro.ts. Tarefa: liste 3 hipoteses, ordene pela mais provavel e diga qual log confirma cada uma. Nao altere codigo ainda. Formato: lista numerada, ate 8 linhas por hipotese.",
            "mudou": ["Sintoma e reprodução substituíram o 'não funciona'.", "A saída real do erro entrou como material, não como resumo.", "O agente foi obrigado a levantar hipóteses antes de mexer no código."],
        },
        {
            "n": "03",
            "titulo": "Testes",
            "quando": "Quando você quer uma rede de segurança para o código atual ou novo.",
            "ruim": "Escreve uns testes pra minha função de desconto.",
            "bom": "Tarefa: escrever testes com Vitest para calcularDesconto(cliente, total) em src/domain/desconto.ts. Contexto: cliente tem nivel comum, prata ou ouro; ouro = 10%, prata = 5%; total e numero em centavos. Nao altere o codigo de producao: se um teste falhar, me mostre a falha e pare. Critérios: cobrir cada nivel, total zero, total negativo, valor com centavos e um caso de fronteira exato de 100 reais. Formato: um describe por funcao, nomes em portugues dizendo o comportamento, comentario de uma linha so onde a regra for surpreendente.",
            "mudou": ["O escopo ficou restrito a testar, sem 'de passagem' refatorar.", "Os casos de borda foram listados por você.", "Ficou explícito o que fazer quando o teste revela um bug."],
        },
        {
            "n": "04",
            "titulo": "Refatoração",
            "quando": "Quando o código funciona mas ficou difícil de manter.",
            "ruim": "Refatora esse módulo de pagamento pra ficar mais limpo e moderno.",
            "bom": "Objetivo: remover a duplicacao da regra de desconto, hoje copiada em quatro lugares (pedido.ts, carrinho.ts, checkout.ts, relatorio.ts). Contexto: a suite atual tem 38 testes verdes; pode ser que algum dependa de detalhes estranhos. Restricoes: nao mudar comportamento externo; nao reescrever arquivos inteiros; um passo por vez, cada um deixando os testes verdes. Passo 1: extrair calcularDesconto para src/domain/desconto.ts e me mostrar o diff. Formato: diff unificado, comandos rodados e o motivo do commit.",
            "mudou": ["Trocou 'mais limpo' por um objetivo mensurável.", "O passo ficou pequeno e reversível.", "A obrigação de manter os testes verdes virou critério."],
        },
        {
            "n": "05",
            "titulo": "Revisão de código",
            "quando": "Quando você quer outro olhar sobre um PR, seu ou gerado por IA.",
            "ruim": "Revisa esse PR e vê se tá bom.",
            "bom": "Revise o diff abaixo como um par sênior. Procure, nesta ordem: (1) dados que entram sem validacao, (2) rota sem checagem de permissao, (3) segredo ou dado pessoal em log ou erro, (4) dependencia nova desnecessaria, (5) erro engolido, (6) teste que so cobre o caminho feliz. Formato por achado: arquivo e linha, o que acontece no caso X, o que era esperado, gravidade alta/media/baixa. Se nao houver achado em uma categoria, diga 'sem achados'. Nao reescreva o codigo: proponha a correcao.",
            "mudou": ["O checklist substituiu a opinião solta.", "O formato de saída separa o que é defeito do que é gosto.", "O agente foi impedido de reescrever tudo e esconder o problema."],
        },
    ]

    ex_html = ""
    for e in EXEMPLOS:
        ex_html += """
<article class="card" style="padding:26px 28px;margin-top:16px">
  <div style="display:flex;align-items:baseline;gap:12px;flex-wrap:wrap">
    <span class="week-num">EXEMPLO %s</span>
    <h3 style="font-family:var(--serif);font-weight:400;font-size:24px;margin:0">%s</h3>
    <span style="font-size:14px;color:var(--ink-3)">%s</span>
  </div>
  <div class="grid cols-2" style="margin-top:16px;gap:16px;align-items:stretch">
    <div class="prompt-bad">
      <p style="font-family:var(--mono);font-size:11px;letter-spacing:.09em;text-transform:uppercase;margin:0 0 8px">Prompt fraco</p>
      <p style="margin:0;color:var(--ink);font-size:15px">%s</p>
    </div>
    <div class="prompt-good">
      <p style="font-family:var(--mono);font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:var(--green);margin:0 0 8px">Prompt engenheirado</p>
      <p style="margin:0;color:var(--ink);font-size:14px;line-height:1.55">%s</p>
    </div>
  </div>
  <p style="font-family:var(--mono);font-size:11px;letter-spacing:.09em;text-transform:uppercase;color:var(--ink-3);margin:20px 0 8px">O que mudou</p>
  <ul class="ticks">%s</ul>
</article>""" % (
            esc(e["n"]), esc(e["titulo"]), esc(e["quando"]), esc(e["ruim"]), esc(e["bom"]),
            "".join("<li>%s</li>" % esc(m) for m in e["mudou"]),
        )

    TECNICAS = [
        ("Few-shot", "Mostre um ou dois exemplos de entrada e saída esperada. É a forma mais barata de fixar formato e critério de julgamento quando descrever em palavras fica ambíguo.", "Ex.: 'bug: botão não salva → bug; tema escuro → feature; agora classifique: filtro suja → ?'"),
        ("Formato de saída", "Dizer como a resposta deve voltar evita ter que interpretar texto solto. Peça plano numerado, JSON, tabela, diff unificado ou lista de achados numerada.", "Ex.: 'Responda em JSON com as chaves arquivos, riscos e testes_faltando.'"),
        ("Decomposição", "Uma tarefa por pedido. Se o pedido tem 'e' juntando duas entregas, envie duas vezes. Agente que tenta fazer quatro coisas de uma vez começa bem e termina em código pela metade.", "Ex.: em vez de 'cria API, tela e doc', peça primeiro só o contrato da API."),
        ("Plano antes do código", "Pedir o plano primeiro deixa você cortar escopo e perceber suposições antes que virem 300 linhas. Aprovar plano é mais barato do que revisar implementação errada.", "Ex.: 'Liste arquivos que vai alterar, decisões e riscos. Não escreva código até eu aprovar.'"),
        ("Iterar com o erro real", "Na segunda tentativa, cole a saída completa do erro e o que você esperava. Dizer 'deu erro' faz o modelo adivinhar o erro mais comum do manual, não o seu.", "Ex.: 'Recebi TypeError: Cannot read properties of undefined (reading map) em pedido.ts:44. Esperava lista vazia quando o cliente não tem pedidos.'"),
        ("Pedir hipóteses e crítica", "Antes de pedir a resposta, peça as possibilidades: 'liste 3 hipóteses ordenadas por probabilidade e o teste que derruba cada uma'. Depois peça para o agente criticar o próprio plano ou diff.", "Ex.: 'Aponte o que pode dar errado neste PR e como um atacante usaria isso.'"),
    ]
    tec_html = "".join(
        '<div class="card"><span class="tag">%s</span><h3>%s</h3><p>%s</p><p style="margin-top:10px;font-family:var(--mono);font-size:12.5px;color:var(--green);background:var(--green-soft);padding:9px 11px;border-radius:8px">%s</p></div>'
        % (esc(t), esc(t), esc(d), esc(ex))
        for t, d, ex in TECNICAS
    )

    ANTIPADROES = [
        ("'Seja cuidadoso / robusto / seguro'", "Adjetivo não vira instrução. O modelo não sabe o que você considera seguro.", "Liste regras concretas: validar e-mail, recusar arquivo maior que 5 MB, não logar token."),
        ("Prompt com cinco tarefas juntas", "O foco se dilui e as últimas tarefas saem apressadas ou esquecidas.", "Um pedido por tarefa, na ordem: primeiro o plano, depois a implementação, depois os testes."),
        ("Despejar o repositório inteiro", "Mais tokens, mais custo e mais ruído. O que importa fica escondido no meio.", "Aponte os 3 a 5 arquivos relevantes e o teste que falha."),
        ("Descrever o bug como 'não funciona'", "O modelo preenche a lacuna com o bug mais comum do manual.", "Sintoma, passos para reproduzir, saída real completa e o que você esperava."),
        ("Aceitar a resposta sem verificar", "Código bonito, compilando e errado é o resultado mais perigoso.", "Rode, teste com caso normal e de borda, leia o diff inteiro e compare com os critérios."),
        ("Engolir o 'não sei' do modelo", "Alguns modelos inventam uma função ou pacote que não existe para agradar.", "Pergunte a versão da API, confira na documentação oficial e teste o pacote antes de instalar."),
    ]
    anti_html = "".join(
        "<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (esc(a), esc(b), esc(c)) for a, b, c in ANTIPADROES
    )

    CHECK = [
        "A tarefa cabe em uma frase com um verbo no infinitivo?",
        "Disse onde fica o código ou o padrão que deve ser seguido?",
        "Mostrei a entrada real, um exemplo ou a saída do erro (sem resumir)?",
        "Listei o que NÃO pode fazer (dependência nova, mexer em teste, alterar arquivo X)?",
        "Os critérios de aceite têm número e dá para julgar cada um como sim ou não?",
        "Pedi um formato de resposta claro (plano, código, testes, lista de achados)?",
        "Removi adjetivos vazios como 'limpo', 'robusto' e 'cuidadoso'?",
        "Se o pedido tem duas entregas, separei em dois pedidos?",
        "Disse o que fazer em caso de ambiguidade: perguntar antes de codar?",
    ]
    check_html = "\n".join(
        '<label><input type="checkbox" class="progress-check" data-key="pp-%d"><span>%s</span></label>' % (i, esc(c))
        for i, c in enumerate(CHECK)
    )

    doc = head(
        "Prompt engineering: guia com exemplos · Material de apoio · Código com IA",
        "Material de apoio da Semana 1: o que é prompt engineering, anatomia do prompt, template copiável, 5 exemplos de prompt fraco contra prompt engenheirado e checklist antes de enviar.",
    )
    doc += header("semanas")
    doc += """
<header class="page-hero"><div class="wrap">
  <p class="eyebrow">Material de apoio · Semana 1</p>
  <h1>Prompt engineering: guia com exemplos</h1>
  <p class="lead">Um bom prompt não tem frase secreta: tem contexto, tarefa clara, restrições, exemplos e critérios de aceite. Este guia é para consultar durante o exercício e levar para o trabalho depois.</p>
  <div class="meta-row">
    <a class="chip" href="semana-1.html" style="text-decoration:none">← Voltar à Semana 1</a>
    <a class="chip" href="slides.html#s1-0" style="text-decoration:none">▶ Slides do encontro</a>
    <a class="chip" href="recursos.html" style="text-decoration:none">Outros recursos</a>
  </div>
</div></header>

<div class="wrap article">
<main>
  <section id="resumo" style="padding:0">
    <h2 style="margin-top:0">Em 30 segundos</h2>
    <p>Prompt engineering é a prática de organizar o pedido para obter uma resposta útil e verificável de um modelo de linguagem. Três ideias sustentam tudo o que vem depois:</p>
    <div class="grid cols-3" style="margin-top:18px">
      <div class="card"><span class="tag">1</span><h3>O modelo prevê</h3><p>Ele não consulta um banco de respostas: completa texto com a continuação mais provável, pedaço por pedaço, a partir do padrão que aprendeu.</p></div>
      <div class="card"><span class="tag">2</span><h3>O contexto manda</h3><p>Só existe o que você mostrou: regras, pedido, arquivos, histórico. O que faltou é preenchido com o padrão mais comum, que pode não ser o seu.</p></div>
      <div class="card"><span class="tag">3</span><h3>O critério prova</h3><p>Adjetivo é opinião. Critério de aceite numerado é o que permite dizer 'está pronto' ou 'ainda não' sem depender do bom humor do modelo.</p></div>
    </div>
  </section>

  <section id="anatomia" style="padding:0">
    <h2>Anatomia de um prompt</h2>
    <p>Seis blocos. Nem todo pedido precisa de todos, mas quando a resposta decepciona, quase sempre é um deles que faltou.</p>
    <div class="table-wrap" style="margin-top:18px">
      <table>
        <tr><th>Bloco</th><th>O que responder</th><th>Exemplo em uma linha</th></tr>
        <tr><td><b>Papel e projeto</b></td><td>Quem você quer que ele seja e em que projeto está mexendo.</td><td><code>Dev sênior em TypeScript neste repo sem dependências externas.</code></td></tr>
        <tr><td><b>Tarefa</b></td><td>Um verbo no infinitivo e um resultado concreto.</td><td><code>Implementar lerClientes(caminho) que devolve clientes e erros.</code></td></tr>
        <tr><td><b>Contexto</b></td><td>Arquivos, formato dos dados, entrada real, o erro que aparece.</td><td><code>CSV com cabeçalho nome,email,telefone; separador , ou ;.</code></td></tr>
        <tr><td><b>Restrições</b></td><td>O que não fazer e quais limites respeitar.</td><td><code>Sem dependências novas; não lançar exceção não tratada.</code></td></tr>
        <tr><td><b>Critérios de aceite</b></td><td>Como saber se está pronto, em frases testáveis como sim ou não.</td><td><code>CA-2: linha com menos de 3 colunas vai para erros com o número da linha.</code></td></tr>
        <tr><td><b>Formato da resposta</b></td><td>Como você quer receber: plano, código, testes, tabela, diff.</td><td><code>1) plano em 3 linhas 2) código 3) 5 testes rodáveis.</code></td></tr>
      </table>
    </div>
    <div class="callout tip"><p><b>Regra prática:</b> se um bloco pode ser respondido de duas formas diferentes por duas pessoas razoáveis, ele ainda está vago. É aí que entram os exemplos e os critérios.</p></div>
  </section>

  <section id="template" style="padding:0">
    <h2>Template copiável</h2>
    <p>Preencha os campos entre &lt;&gt; e apague o que não se aplica. Funciona igual para chat, agente no terminal ou assistente no editor.</p>
    @@TEMPLATE@@
  </section>

  <section id="exemplos" style="padding:0">
    <h2>5 exemplos lado a lado</h2>
    <p>Para cada situação: o prompt que quase todo mundo escreve e a versão com os blocos que importam. Os textos estão propositalmente sem acento dentro dos prompts para você poder copiar e colar direto.</p>
    @@EXEMPLOS@@
  </section>

  <section id="tecnicas" style="padding:0">
    <h2>Técnicas em ação</h2>
    <p>Técnicas não substituem critério. Elas só ajudam a entregar o critério com menos ambiguidade.</p>
    <div class="grid cols-2" style="margin-top:18px">
      @@TECNICAS@@
    </div>
    <div class="callout warn"><p><b>Sobre pedir 'pense passo a passo':</b> pode ajudar em problemas de lógica, mas não é garantia. O texto de raciocínio do modelo não é prova de que ele raciocinou corretamente. Confie no resultado que você testou, não no relatório que ele escreveu.</p></div>
  </section>

  <section id="antipadroes" style="padding:0">
    <h2>Antipadrões de prompt</h2>
    <div class="table-wrap" style="margin-top:18px">
      <table>
        <tr><th>O que a gente escreve</th><th>Por que falha</th><th>O que escrever no lugar</th></tr>
        @@ANTI@@
      </table>
    </div>
  </section>

  <section id="checklist" style="padding:0">
    <h2>Checklist antes de enviar</h2>
    <p>Nove perguntas rápidas. O progresso fica salvo neste navegador.</p>
    <div class="card check" style="margin-top:16px">
      @@CHECKLIST@@
    </div>
  </section>

  <section id="exercicio" style="padding:0">
    <h2>Como usar no exercício da Semana 1</h2>
    <ol class="steps" style="margin-top:16px">
      <li>Envie primeiro a frase vaga do cliente e guarde a resposta como versão A.</li>
      <li>Monte o prompt B com o template deste guia, adaptando ao leitor de CSV de clientes.</li>
      <li>Rode as duas versões com um arquivo normal, um vazio e uma linha malformada.</li>
      <li>Anote três defeitos da versão A, três diferenças da B e uma coisa que a B ainda errou.</li>
      <li>Faça um ajuste fino no prompt B (um exemplo a mais, uma restrição mais clara) e registre o que mudou.</li>
    </ol>
    <div class="grid cols-3" style="margin-top:20px">
      <div class="card"><span class="tag">Entrega</span><h3>prompts.md</h3><p>Prompt A, prompt B, reflexão de três linhas sobre o que cada bloco acrescentou.</p></div>
      <div class="card"><span class="tag">Entrega</span><h3>Código A e B</h3><p>As duas versões da função, separadas ou em arquivos distintos, fáceis de comparar.</p></div>
      <div class="card"><span class="tag">Entrega</span><h3>Registro de testes</h3><p>O que aconteceu com arquivo normal, vazio e linha malformada em cada versão.</p></div>
    </div>
    <p style="margin-top:18px">Detalhes e critérios completos na <a href="semana-1.html#exercicio">página da Semana 1</a>.</p>
  </section>

  <div class="pager">
    <a href="semana-1.html"><small>← Semana 1</small>Prompt engineering e como a IA funciona</a>
    <a class="next" href="semana-2.html"><small>Próxima →</small>Semana 2 · Do desejo à especificação</a>
  </div>
</main>

<aside class="toc" aria-label="Nesta página">
  <p>Neste guia</p>
  <a href="#resumo">Em 30 segundos</a>
  <a href="#anatomia">Anatomia do prompt</a>
  <a href="#template">Template copiável</a>
  <a href="#exemplos">5 exemplos lado a lado</a>
  <a href="#tecnicas">Técnicas em ação</a>
  <a href="#antipadroes">Antipadrões</a>
  <a href="#checklist">Checklist</a>
  <a href="#exercicio">No exercício</a>
</aside>
</div>
"""
    doc = doc.replace("@@TEMPLATE@@", code_block(TEMPLATE, "Template em texto"))
    doc = doc.replace("@@EXEMPLOS@@", ex_html)
    doc = doc.replace("@@TECNICAS@@", tec_html)
    doc = doc.replace("@@ANTI@@", anti_html)
    doc = doc.replace("@@CHECKLIST@@", check_html)
    doc += footer() + "</body>\n</html>\n"
    write("material-semana-1.html", doc)
