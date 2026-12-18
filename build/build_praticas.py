# -*- coding: utf-8 -*-
"""Pagina de ideias para as aulas praticas, alinhada as 8 semanas."""


def build_praticas(ctx):
    head = ctx["head"]
    header = ctx["header"]
    footer = ctx["footer"]
    esc = ctx["esc"]
    write = ctx["write"]

    WEEKS = [
        {
            "n": 1,
            "title": "Prompt engineering",
            "intro": "Práticas curtas para separar prompt que parece bom de prompt que produz resultado verificável.",
            "praticas": [
                {
                    "t": "Detetive de prompt",
                    "tempo": "20 min",
                    "treina": "reconhecer qual bloco falta em um pedido.",
                    "partida": "Três prompts vagos sobre a mesma tarefa (um leitor de CSV, por exemplo), escritos por você ou tirados de um exemplo do curso.",
                    "passos": [
                        "Marque em cada prompt o que existe: papel, tarefa, contexto, restrição, critério de aceite e formato.",
                        "Reescreva o pior deles completando só os blocos que faltam.",
                        "Rode as duas versões com o mesmo arquivo de teste e compare as respostas.",
                    ],
                    "olhe": "se a resposta melhorou por causa de um bloco identificável ou se o prompt só ficou maior.",
                    "variacao": "Reescreva até outra pessoa conseguir executar o pedido sem te fazer nenhuma pergunta.",
                },
                {
                    "t": "Few-shot em três exemplos",
                    "tempo": "25 min",
                    "treina": "fixar formato e critério de julgamento com exemplos.",
                    "partida": "Uma tarefa de classificação simples: separar tickets em bug, feature ou dúvida.",
                    "passos": [
                        "Rode com zero exemplos e guarde a resposta.",
                        "Acrescente um exemplo de cada categoria, incluindo um caso ambíguo.",
                        "Rode de novo e compare formato, consistência e acertos.",
                    ],
                    "olhe": "se os exemplos enviesaram demais: tudo passou a ser classificado como o último exemplo?",
                    "variacao": "Crie um exemplo que quase pertence a duas categorias e veja como o modelo se decide.",
                },
                {
                    "t": "Prompt às cegas",
                    "tempo": "30 min",
                    "treina": "escrever para outra pessoa executar, não para você entender.",
                    "partida": "Uma spec curta da Semana 2 ou um bilhete de cliente, e duas pessoas na dupla.",
                    "passos": [
                        "A escreve o prompt sem mostrar para B.",
                        "B executa o prompt sem fazer perguntas e sem pedir esclarecimento.",
                        "Comparem o resultado com o que A esperava e listem onde B teve que adivinhar.",
                    ],
                    "olhe": "cada adivinhação de B é um critério que faltou no prompt de A.",
                    "variacao": "Ajustem o prompt juntos e repitam: a meta é B não precisar adivinhar nada.",
                },
            ],
        },
        {
            "n": 2,
            "title": "Do desejo à especificação",
            "intro": "Transformar pedido vago em contrato de uma página, com critérios que dá para conferir.",
            "praticas": [
                {
                    "t": "Bilhete do cliente em 20 minutos",
                    "tempo": "20 min",
                    "treina": "converter desejo em entrada, saída, bordas e fora de escopo.",
                    "partida": "Três bilhetes vagos, como “quero uma página de agendamento e não pode marcar duas vezes o mesmo horário”.",
                    "passos": [
                        "Escolha um bilhete e escreva a spec em uma página: problema, usuário, entrada, saída, regras e fora de escopo.",
                        "Liste cinco casos de borda que o bilhete não menciona.",
                        "Peça a alguém para apontar uma frase que ainda dá margem a duas interpretações.",
                    ],
                    "olhe": "quantas perguntas você ainda precisaria fazer ao cliente para começar.",
                    "variacao": "Escreva a spec inteira sem usar as palavras “rápido”, “seguro”, “amigável” ou “simples”.",
                },
                {
                    "t": "Caça ao critério falso",
                    "tempo": "15 min",
                    "treina": "transformar adjetivo em teste sim ou não.",
                    "partida": "Uma lista de critérios vagos: “validar bem o formulário”, “tratar os erros”, “ser seguro”.",
                    "passos": [
                        "Para cada critério, escreva o que uma pessoa veria ou faria para dizer “passou”.",
                        "Reescreva como CA numerado, com situação e resultado esperado.",
                        "Descarte o critério que não conseguir tornar testável sem inventar requisito.",
                    ],
                    "olhe": "se o critério novo pode ser reprovado por um teste automatizado ou por uma pessoa em 30 segundos.",
                    "variacao": "Troque com outra dupla e tente reprovar os critérios deles com um caso de borda.",
                },
                {
                    "t": "Contrato antes do código",
                    "tempo": "25 min",
                    "treina": "revisar spec como se fosse contrato, não redação.",
                    "partida": "A spec de uma página que cada dupla escreveu para a feature da semana.",
                    "passos": [
                        "Troque a spec com outra dupla e leia sem perguntar nada.",
                        "Escreva três perguntas que o documento não responde.",
                        "Devolva as perguntas; a dupla dona responde no próprio documento.",
                    ],
                    "olhe": "perguntas sobre permissão, dado vazio, erro e limite aparecem em toda spec que pula bordas.",
                    "variacao": "Acrescente à spec uma seção “o que este trabalho não faz” com três itens.",
                },
            ],
        },
        {
            "n": 3,
            "title": "Contexto é tudo",
            "intro": "Dar ao agente o contexto certo, sem afogar o modelo em informação irrelevante.",
            "praticas": [
                {
                    "t": "AGENTS.md em 30 linhas",
                    "tempo": "25 min",
                    "treina": "escrever regra que muda decisão de código.",
                    "partida": "Um repositório de exercício e o modelo de AGENTS.md da página de Recursos.",
                    "passos": [
                        "Liste comandos, stack, convenções e três coisas que o agente não pode fazer.",
                        "Corte tudo o que não mudaria uma decisão de código.",
                        "Peça ao agente uma tarefa pequena e veja se ele segue as regras sem você repetir.",
                    ],
                    "olhe": "regras que o agente ignorou: são vagas, conflitantes ou estão enterradas no meio.",
                    "variacao": "Reduza para 15 linhas sem perder nenhuma regra que mudou o resultado.",
                },
                {
                    "t": "Mapa do repositório",
                    "tempo": "20 min",
                    "treina": "verificar o que o agente “sabe” sobre o projeto.",
                    "partida": "Um repositório que você conhece bem, de preferência com testes.",
                    "passos": [
                        "Peça um mapa de uma página: pastas, pontos de entrada, comandos e testes.",
                        "Confira cada afirmação contra os arquivos reais.",
                        "Corrija o AGENTS.md com o que o agente errou ou inventou.",
                    ],
                    "olhe": "função ou comando inventado com nome convincente: é o mesmo risco de uma dependência falsa.",
                    "variacao": "Peça o mapa de um repositório que você nunca viu e marque o que precisaria confirmar.",
                },
                {
                    "t": "Contexto cirúrgico",
                    "tempo": "30 min",
                    "treina": "escolher o que anexar e o que deixar de fora.",
                    "partida": "A mesma tarefa pequena, com três níveis de contexto: nenhum, um arquivo e três arquivos + teste que falha.",
                    "passos": [
                        "Rode a tarefa nos três níveis e guarde as respostas.",
                        "Anote tempo, tamanho da resposta e número de suposições erradas.",
                        "Repita o melhor nível com um arquivo irrelevante a mais e veja se piora.",
                    ],
                    "olhe": "mais contexto nem sempre é melhor: ruído também faz o agente errar.",
                    "variacao": "Peça ao agente para listar as suposições que ele fez antes de escrever código.",
                },
            ],
        },
        {
            "n": 4,
            "title": "Ciclo agêntico",
            "intro": "Implementar com teste antes, passos pequenos e um histórico que outra pessoa consegue revisar.",
            "praticas": [
                {
                    "t": "Teste vermelho primeiro",
                    "tempo": "25 min",
                    "treina": "provar que o teste falha antes de pedir a implementação.",
                    "partida": "Uma função nova ou um bug pequeno com comportamento esperado claro.",
                    "passos": [
                        "Escreva um teste que descreve o comportamento e rode: precisa falhar pelo motivo certo.",
                        "Peça ao agente a implementação mínima para passar, sem refatorar de passagem.",
                        "Rode a suíte inteira e leia o diff antes de aceitar.",
                    ],
                    "olhe": "teste que passa antes da implementação: ou ele não testa nada, ou o comportamento já existia.",
                    "variacao": "Acrescente um caso de borda que o agente não considerou e repita o ciclo.",
                },
                {
                    "t": "Commits de 10 minutos",
                    "tempo": "30 min",
                    "treina": "fatiar trabalho em passos reversíveis.",
                    "partida": "Uma feature pequena já especificada, com testes verdes no início.",
                    "passos": [
                        "Liste quatro entregas pequenas que, juntas, completam a feature.",
                        "Implemente uma por vez, com teste e commit, deixando a suíte verde em cada passo.",
                        "Leia o histórico como se fosse de outra pessoa e veja se dá para entender a ordem.",
                    ],
                    "olhe": "commit que mistura refatoração, feature e formatação: é o que esconde o defeito na revisão.",
                    "variacao": "Reorganize a ordem dos commits com git rebase interativo no seu branch de exercício.",
                },
                {
                    "t": "Agente no volante, você no freio",
                    "tempo": "25 min",
                    "treina": "revisar incrementalmente em vez de aceitar o pacote pronto.",
                    "partida": "Uma tarefa de duas ou três etapas e um agente que aceita plano antes de codar.",
                    "passos": [
                        "Peça o plano e aprove só a primeira etapa.",
                        "A cada diff, peça uma explicação de uma frase e diga o que conferir.",
                        "Autorize a próxima etapa só depois de rodar o teste ou ler o trecho alterado.",
                    ],
                    "olhe": "quantas vezes você aceitou sem entender; cada uma é uma dívida que você assinou.",
                    "variacao": "Faça a mesma tarefa aceitando tudo de uma vez e compare o tempo gasto na revisão final.",
                },
            ],
        },
        {
            "n": 5,
            "title": "Revisar código de IA",
            "intro": "Achar o defeito que funciona na superfície e quebra na vida real, com checklist e gravidade.",
            "praticas": [
                {
                    "t": "Defeito plantado",
                    "tempo": "25 min",
                    "treina": "revisar com hipótese, não com impressão.",
                    "partida": "Um PR de outra dupla com três defeitos plantados: permissão, validação e segredo no log.",
                    "passos": [
                        "Leia o diff inteiro antes de rodar qualquer coisa.",
                        "Anote cada achado com arquivo, linha, caso que quebra e gravidade.",
                        "Compare com a lista de defeitos plantados e discuta os que passaram.",
                    ],
                    "olhe": "achado sem caso concreto é opinião; o review bom mostra o que acontece.",
                    "variacao": "Plante um defeito que só aparece com entrada vazia e veja se a outra dupla encontra.",
                },
                {
                    "t": "Revisão em seis perguntas",
                    "tempo": "20 min",
                    "treina": "usar checklist fixo para não revisar por humor.",
                    "partida": "Um PR gerado por agente e o checklist de revisão da página de Recursos.",
                    "passos": [
                        "Passe o checklist inteiro, marcando achado ou “sem achados” em cada categoria.",
                        "Classifique cada achado em alta, média ou baixa com uma frase de impacto.",
                        "Escreva o comentário como pergunta ou sugestão, não como sentença.",
                    ],
                    "olhe": "categorias sempre vazias: talvez você esteja revisando só o caminho feliz.",
                    "variacao": "Peça ao agente para revisar o próprio diff e compare com a sua lista.",
                },
                {
                    "t": "Revisão do próprio código",
                    "tempo": "20 min",
                    "treina": "olhar o que você entregou como se fosse de outra pessoa.",
                    "partida": "O diff da sua entrega da semana anterior.",
                    "passos": [
                        "Leia o diff sem abrir o editor e escreva o que ele faz em três frases.",
                        "Marque dois trechos que você mudaria hoje e explique por quê.",
                        "Corrija um deles em um commit separado, com teste.",
                    ],
                    "olhe": "se você não consegue explicar um trecho, ele não deveria ter sido commitado.",
                    "variacao": "Peça a um colega para escolher o trecho mais difícil e explique linha a linha.",
                },
            ],
        },
        {
            "n": 6,
            "title": "Debug agêntico",
            "intro": "Reproduzir, isolar e provar: o bug só está resolvido quando existe um teste que o pega.",
            "praticas": [
                {
                    "t": "Bug intermitente",
                    "tempo": "30 min",
                    "treina": "coletar evidência antes de pedir correção.",
                    "partida": "Um projeto com bug que aparece às vezes, como uma falha de travessia de dados.",
                    "passos": [
                        "Rode o teste 20 vezes e conte quantas falham, guardando a saída.",
                        "Escreva três hipóteses ordenadas por probabilidade e o log que derruba cada uma.",
                        "Peça ao agente um teste que reproduza a hipótese mais provável, não a correção.",
                    ],
                    "olhe": "correção sem reprodução é chute; o teste que falha é o que transforma o bug em problema.",
                    "variacao": "Force a falha com uma entrada específica e veja se o teste novo continua pegando.",
                },
                {
                    "t": "Bissecção de commit",
                    "tempo": "25 min",
                    "treina": "achar a origem do defeito no histórico.",
                    "partida": "Um repositório com bug e um commit bom conhecido.",
                    "passos": [
                        "Use git bisect, ou divida o histórico à mão, até achar o commit que introduziu o problema.",
                        "Leia o diff desse commit e escreva a hipótese do que quebrou.",
                        "Crie um teste de regressão que falha no commit ruim e passa no bom.",
                    ],
                    "olhe": "o commit culpado costuma ser maior do que deveria: anote o que ele misturou.",
                    "variacao": "Faça o mesmo com um bug que já foi corrigido e confira se o teste de regressão existe.",
                },
                {
                    "t": "Rubber duck com agente",
                    "tempo": "15 min",
                    "treina": "explicar o fluxo antes de pedir solução.",
                    "partida": "Um bug que você não entende e um agente disponível.",
                    "passos": [
                        "Explique o fluxo em voz alta, do entrada ao erro, sem pedir correção.",
                        "Peça ao agente três perguntas sobre o que você não explicou.",
                        "Responda às perguntas por escrito; só depois peça uma hipótese.",
                    ],
                    "olhe": "a pergunta que você não sabe responder é o próximo arquivo ou log que precisa abrir.",
                    "variacao": "Peça ao agente para repetir sua explicação e veja o que ele entendeu errado.",
                },
            ],
        },
        {
            "n": 7,
            "title": "Manter e evoluir",
            "intro": "Refatorar sem mudar comportamento, com rede de testes e passos que dá para reverter.",
            "praticas": [
                {
                    "t": "Teste de caracterização",
                    "tempo": "25 min",
                    "treina": "travar o comportamento atual antes de mexer.",
                    "partida": "Um módulo legado sem testes ou com cobertura fraca.",
                    "passos": [
                        "Escreva testes que capturam o comportamento atual, inclusive as esquisitices.",
                        "Rode e deixe tudo verde antes de tocar no código de produção.",
                        "Anote um comportamento estranho que você decidiu preservar de propósito.",
                    ],
                    "olhe": "teste que falha no código atual não é caracterização: é expectativa sua.",
                    "variacao": "Marque com um comentário curto o que é bug conhecido e o que é regra de negócio.",
                },
                {
                    "t": "Refatoração em três passos",
                    "tempo": "30 min",
                    "treina": "mudar estrutura sem mudar comportamento.",
                    "partida": "Uma função longa ou uma regra duplicada em dois lugares.",
                    "passos": [
                        "Extraia uma função pequena e rode os testes.",
                        "Mova ou renomeie com o teste verde e faça um commit só disso.",
                        "Repita uma terceira transformação e pare antes de ampliar o escopo.",
                    ],
                    "olhe": "se a suíte ficou vermelha, o passo foi grande demais; reverta e divida.",
                    "variacao": "Faça a mesma refatoração com o agente e revise cada diff antes de aceitar.",
                },
                {
                    "t": "Painel antes e depois",
                    "tempo": "20 min",
                    "treina": "medir melhoria em vez de sentir melhoria.",
                    "partida": "O mesmo módulo do exercício de refatoração.",
                    "passos": [
                        "Anote números simples antes: linhas por função, duplicações, dependências, tempo da suíte.",
                        "Refatore com testes verdes.",
                        "Compare os números e reverta se o resultado não melhorou de forma clara.",
                    ],
                    "olhe": "arquivo menor com mais responsabilidades escondidas não é melhoria.",
                    "variacao": "Peça ao agente uma métrica que ele usaria e confira se ela mede o problema certo.",
                },
            ],
        },
        {
            "n": 8,
            "title": "Demo e carreira",
            "intro": "Transformar o projeto em prova de processo: demo curta, postmortem honesto e conversa de entrevista.",
            "praticas": [
                {
                    "t": "Demo de cinco minutos",
                    "tempo": "30 min",
                    "treina": "contar o problema e a prova, não listar tecnologia.",
                    "partida": "O projeto final da dupla, já rodando localmente.",
                    "passos": [
                        "Monte o roteiro: problema, o que a pessoa faz, prova de que funciona, uma decisão difícil.",
                        "Ensaie uma vez cronometrado, com uma pessoa de fora assistindo.",
                        "Corte tudo o que não ajuda a entender o valor ou a prova.",
                    ],
                    "olhe": "demo que começa pela stack perde a plateia; comece pelo problema de quem usa.",
                    "variacao": "Faça a demo sem compartilhar tela e veja se a história continua de pé.",
                },
                {
                    "t": "Postmortem de uma página",
                    "tempo": "25 min",
                    "treina": "assumir decisão e aprendizado, inclusive o que a IA fez.",
                    "partida": "O histórico de commits e PRs do projeto final.",
                    "passos": [
                        "Escreva o que funcionou, o que não funcionou e o que faria diferente.",
                        "Liste o que o agente fez e o que você decidiu ou corrigiu.",
                        "Escolha um erro e explique como você o detectou, não só como o consertou.",
                    ],
                    "olhe": "postmortem sem erro concreto é release note; o valor está na decisão que você mudaria.",
                    "variacao": "Troque com outra dupla e peça uma pergunta sobre a decisão mais difícil.",
                },
                {
                    "t": "Entrevista técnica do próprio projeto",
                    "tempo": "30 min",
                    "treina": "propriedade sobre o que entregou.",
                    "partida": "O repositório do projeto final, fechado.",
                    "passos": [
                        "Responda de memória: por que essa estrutura, qual o caso de borda mais difícil, o que quebraria primeiro.",
                        "Abra o código e confira onde sua memória falhou.",
                        "Reescreva em três frases a decisão que você não soube explicar.",
                    ],
                    "olhe": "se você não sabe defender uma linha gerada por IA, ela ainda não é sua.",
                    "variacao": "Peça a alguém para fazer cinco perguntas de entrevista sobre o projeto, sem aviso.",
                },
            ],
        },
    ]

    sections = []
    for week in WEEKS:
        cards = []
        for p in week["praticas"]:
            steps = "".join("<li>%s</li>" % s for s in p["passos"])
            cards.append(
                """<article class="card pratica-card">
  <span class="tag">%s</span>
  <h3>%s</h3>
  <p><b>Treina:</b> %s</p>
  <p><b>Ponto de partida:</b> %s</p>
  <ol class="mini-steps">%s</ol>
  <p><b>Olhe para:</b> %s</p>
  <p><b>Variação:</b> %s</p>
</article>"""
                % (p["tempo"], p["t"], p["treina"], p["partida"], steps, p["olhe"], p["variacao"])
            )
        sections.append(
            """<section id="semana-%d" style="padding:0">
  <h2>Semana %d · %s</h2>
  <p>%s</p>
  <div class="grid cols-3" style="margin-top:18px">
    %s
  </div>
</section>"""
            % (week["n"], week["n"], week["title"], week["intro"], "\n".join(cards))
        )

    AQUECIMENTOS = [
        ("Explique o diff", "5 min", "Abra o último diff e explique cada trecho em voz alta. Onde você travar é onde não revisou."),
        ("Palpite antes de rodar", "3 min", "Antes de executar o teste, escreva o resultado esperado. Rode e compare com o palpite."),
        ("Uma pergunta melhor", "5 min", "Transforme “não funciona” em uma pergunta com contexto, saída real e resultado esperado."),
        ("Caça ao segredo", "3 min", "Procure no diff por token, senha, e-mail, CPF e caminho absoluto. Corrija antes do commit."),
        ("Mensagem de commit", "3 min", "Escreva a mensagem antes de commitar. Se não couber em uma linha, o commit está grande."),
        ("Desfaça e refaça", "5 min", "Reverta o último passo, rode os testes, refaça. Treina a confiança de que dá para voltar."),
    ]
    aq_html = "".join(
        '<div class="card"><span class="tag">%s</span><h3>%s</h3><p>%s</p></div>' % (t, n, d)
        for n, t, d in AQUECIMENTOS
    )

    CHECK = [
        "A prática cabe em 20–30 minutos?",
        "Ela treina uma habilidade só?",
        "Tem um ponto de partida concreto: repo, arquivo, bug, prompt ou bilhete?",
        "Termina com uma prova: teste, diff explicado, demo ou checklist?",
        "Dá para fazer em dupla, com papéis que trocam?",
        "Usa só dados de exemplo, sem segredo ou dado real?",
    ]
    check_html = "\n".join(
        '<label><input type="checkbox" class="progress-check" data-key="prat-%d"><span>%s</span></label>' % (i, c)
        for i, c in enumerate(CHECK)
    )

    doc = head(
        "Aulas práticas: 24 ideias para exercitar · Código com IA",
        "Banco de ideias de aulas práticas para o curso: três exercícios por semana, com o que treinam, ponto de partida, passos, o que observar e variação mais difícil. Mais seis aquecimentos de 5 minutos e um checklist para criar a sua própria prática.",
    )
    doc += header("recursos")
    doc += """
<header class="page-hero"><div class="wrap">
  <p class="eyebrow">Materiais de apoio · Banco de ideias</p>
  <h1>Aulas práticas: 24 ideias para exercitar</h1>
  <p class="lead">Três práticas por semana, alinhadas ao exercício oficial, para sair do “assistir aula” e construir. Cada ideia diz o que treina, por onde começar, o que observar e como dificultar. Use a sugestão da semana ou adapte ao seu contexto.</p>
  <div class="meta-row">
    <span class="chip"><b>24</b> práticas</span>
    <span class="chip"><b>6</b> aquecimentos</span>
    <span class="chip"><b>20–30 min</b> cada</span>
    <a class="chip" href="recursos.html" style="text-decoration:none">← Recursos</a>
  </div>
</div></header>

<div class="wrap article">
<main>
  <section id="como-usar" style="padding:0">
    <h2 style="margin-top:0">Como usar esta página</h2>
    <div class="grid cols-2" style="margin-top:18px">
      <div class="card"><span class="tag">Para quem aprende</span><h3>Uma prática por vez</h3><p>Escolha a prática da semana, leia o ponto de partida e faça em 20–30 minutos. Guarde o artefato: prompt, spec, AGENTS.md, teste ou diff. É ele que vira portfólio e assunto na revisão.</p></div>
      <div class="card"><span class="tag">Para quem ensina</span><h3>Uma demo e uma prática</h3><p>Use uma ideia como demonstração ao vivo, errando de propósito, e outra como prática guiada. Deixe a turma tentar antes de mostrar a resposta. Feche com a prova de duas duplas, não com a sua solução.</p></div>
    </div>
    <div class="callout tip"><p><b>Regra das práticas:</b> uma habilidade por vez e uma prova no final. Se ninguém consegue dizer “passou” ou “não passou” olhando o resultado, a prática ainda está vaga. Nada de dado real: use o repositório de exercícios e dados de exemplo.</p></div>
  </section>

  @@WEEKS@@

  <section id="aquecimentos" style="padding:0">
    <h2>Aquecimentos de 5 minutos</h2>
    <p>Para começar o encontro ou destravar uma dupla. Não precisam de preparação e funcionam com qualquer agente.</p>
    <div class="grid cols-3" style="margin-top:18px">
      @@AQUECIMENTOS@@
    </div>
  </section>

  <section id="montar" style="padding:0">
    <h2>Monte a sua própria prática</h2>
    <p>Se a ideia da semana não encaixar no seu projeto, crie uma. Seis perguntas antes de começar:</p>
    <div class="card check" style="margin-top:16px">
      @@CHECK@@
    </div>
    <p style="margin-top:16px">Se alguma resposta for “não”, a prática ainda não está pronta. O problema quase sempre é escopo: pequeno demais para render aprendizado ou grande demais para caber no encontro.</p>
  </section>

  <section id="instrutor" style="padding:0">
    <h2>Notas para o instrutor</h2>
    <ul class="ticks" style="margin-top:16px">
      <li><b>Demonstre errando.</b> A turma precisa ver o erro sendo percebido, não só o resultado bonito. Comente o que você olhou para desconfiar.</li>
      <li><b>Vinte minutos de prática no encontro.</b> O resto fica entre encontros. Prática longa demais ao vivo vira tutorial e ninguém acompanha.</li>
      <li><b>Peça o artefato.</b> Prompt, spec, AGENTS.md, teste, diff ou demo. Sem artefato, o feedback vira opinião sobre a pessoa.</li>
      <li><b>Circule com uma pergunta só.</b> “O que prova que isso funciona?” resolve mais do que uma explicação de cinco minutos.</li>
      <li><b>Feche com duas duplas.</b> Uma demo de um minuto cada, do que funcionou e do que travou. O aprendizado está na comparação.</li>
    </ul>
    <div class="callout tip" style="margin-top:20px"><p><b>Ligação com o resto do curso:</b> cada prática termina em um artefato que serve para a entrega da semana. O exercício oficial está na <a href="index.html#semanas">página da semana</a>; os critérios de avaliação estão no <a href="projeto.html#avaliacao">projeto</a>.</p></div>
  </section>

  <div class="pager">
    <a href="recursos.html"><small>← Recursos</small>Materiais de apoio</a>
    <a class="next" href="semana-1.html"><small>Começar →</small>Semana 1 · Prompt engineering</a>
  </div>
</main>

<aside class="toc" aria-label="Nesta página">
  <p>Nesta página</p>
  <a href="#como-usar">Como usar</a>
  <a href="#semana-1">Semana 1 · Prompt</a>
  <a href="#semana-2">Semana 2 · Spec</a>
  <a href="#semana-3">Semana 3 · Contexto</a>
  <a href="#semana-4">Semana 4 · Ciclo</a>
  <a href="#semana-5">Semana 5 · Revisão</a>
  <a href="#semana-6">Semana 6 · Debug</a>
  <a href="#semana-7">Semana 7 · Refatoração</a>
  <a href="#semana-8">Semana 8 · Demo</a>
  <a href="#aquecimentos">Aquecimentos</a>
  <a href="#montar">Montar a sua</a>
  <a href="#instrutor">Para o instrutor</a>
</aside>
</div>
"""
    doc = doc.replace("@@WEEKS@@", "\n".join(sections))
    doc = doc.replace("@@AQUECIMENTOS@@", aq_html)
    doc = doc.replace("@@CHECK@@", check_html)
    doc += footer() + "</body>\n</html>\n"
    write("aulas-praticas.html", doc)
