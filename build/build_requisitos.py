# -*- coding: utf-8 -*-
"""Pagina de requisitos do curso e agentes de codigo com uso gratuito.

Conteudo verificado em 18/12/2026. Camadas gratuitas mudam com frequencia:
ao revisar, confira as paginas oficiais citadas no fim da pagina.
"""


def build_requisitos(ctx):
    head = ctx["head"]
    header = ctx["header"]
    footer = ctx["footer"]
    code_block = ctx["code_block"]
    esc = ctx["esc"]
    write = ctx["write"]

    # ------------------------------------------------------------------
    # Tabela de agentes
    # ------------------------------------------------------------------
    AGENTES = [
        {
            "nome": "opencode",
            "selo": "Padrão do curso",
            "tipo": "Terminal (TUI), app desktop e extensão de IDE. Software livre (MIT).",
            "gratis": "O agente e os modelos gratuitos do provedor <code>opencode</code> (OpenCode Zen), sem conta: hoje são cerca de 10 modelos rotativos, &ldquo;por tempo limitado&rdquo;. Rode <code>opencode models</code> ou <code>/models</code> para ver os do dia (ex.: <code>opencode/deepseek-v4.1-flash-free</code>, <code>opencode/big-pickle</code>).",
            "limite": "A lista muda toda semana, há teto diário e alguns modelos usam seus dados para melhorar o modelo. Dá para plugar sua própria chave ou um modelo local com <code>/connect</code>.",
        },
        {
            "nome": "GitHub Copilot Free",
            "selo": "Reserva fácil",
            "tipo": "VS Code, JetBrains, github.com e Copilot CLI.",
            "gratis": "2.000 completions por mês + uma cota de créditos de IA para chat, modo agente e CLI, com escolha automática de modelo. Não pede cartão.",
            "limite": "A cota de créditos não é publicada e rende poucas sessões. Para escolher um modelo específico, só no Pro (US$ 10/mês).",
        },
        {
            "nome": "Google Antigravity",
            "selo": "Maior cota sem pagar",
            "tipo": "App desktop, CLI, extensões de IDE e SDK, com Google Antigravity 2.0.",
            "gratis": "Plano individual de US$ 0: cota de agente renovada semanalmente (sem número publicado), modelo Gemini 4 Hydrogen e completions de tab ilimitados.",
            "limite": "Modelos mais fortes e Claude ficam no Google AI Pro (US$ 19,99/mês). A cota é por trabalho do agente: tarefa simples rende mais.",
        },
        {
            "nome": "OpenAI Codex",
            "selo": "",
            "tipo": "App desktop, CLI, extensão de IDE e nuvem.",
            "gratis": "Incluído no ChatGPT Free: Codex no app desktop com o modelo GPT-6 Luna (lançamento gradual, limite não publicado). O Codex CLI é livre (Apache 2.0) e roda com chave de API ou modelo local (<code>codex --oss</code>).",
            "limite": "Codex na nuvem não está nos planos Free e Go. Para uso hospedado garantido, ChatGPT Go (US$ 8/mês), Plus ou chave de API.",
        },
        {
            "nome": "Cline",
            "selo": "Aprovação passo a passo",
            "tipo": "Extensão para VS Code e JetBrains + CLI, com app desktop.",
            "gratis": "Software livre (Apache 2.0). Pede sua aprovação antes de cada ação. Tem modelos grátis por tempo limitado para quem cria conta Cline (com cota) e aceita sua chave ou modelo local.",
            "limite": "Quando a cota grátis acaba, o ClinePass custa US$ 9,99/mês. Com chave paga, o risco é o custo por token — cuidado com o botão de auto-aprovar.",
        },
        {
            "nome": "Kilo Code",
            "selo": "",
            "tipo": "VS Code, JetBrains e CLI. Software livre (MIT).",
            "gratis": "Modo <b>Auto Free</b>, que escolhe modelos gratuitos sem configuração, além de trazer sua própria chave ou modelo local.",
            "limite": "A cota dos modelos grátis não é publicada e os prompts podem ser registrados pelos provedores. Não use com código confidencial.",
        },
        {
            "nome": "Aider",
            "selo": "",
            "tipo": "Terminal, pareamento com git (um commit por mudança). Software livre (Apache 2.0).",
            "gratis": "O agente. Custo zero com modelo local (Ollama ou LM Studio) ou com a camada gratuita de um provedor.",
            "limite": "Cada requisição manda contexto do repositório: com modelo pago o custo sobe rápido. O ritmo de releases desacelerou em 2026.",
        },
        {
            "nome": "Goose",
            "selo": "",
            "tipo": "App desktop e CLI. Software livre (Apache 2.0).",
            "gratis": "O agente, com sua chave de API ou modelo local.",
            "limite": "Não tem modelo próprio: sem chave ou modelo local, não sai do lugar.",
        },
        {
            "nome": "OpenHands",
            "selo": "",
            "tipo": "Web self-hosted, CLI ou Docker. Software livre (MIT).",
            "gratis": "O agente rodando no seu computador ou servidor, com sua chave ou modelo local.",
            "limite": "Self-hosted dá mais trabalho de instalação e pede Docker; a versão em nuvem tem cota gratuita limitada.",
        },
        {
            "nome": "Qwen Code",
            "selo": "",
            "tipo": "Terminal. Software livre (Apache 2.0).",
            "gratis": "O CLI, com chave de API própria ou modelo local.",
            "limite": "O login gratuito por Qwen OAuth foi descontinuado em 15/04/2026. Hoje pede chave de API ou plano Qwen Plus/Pro.",
        },
    ]

    agente_rows = ""
    for a in AGENTES:
        selo = ('<br><span class="tag" style="margin:6px 0 0">%s</span>' % esc(a["selo"])) if a["selo"] else ""
        agente_rows += "<tr><td><b>%s</b>%s<br><span style=\"color:var(--ink-3);font-size:13.5px\">%s</span></td><td>%s</td><td>%s</td></tr>" % (
            esc(a["nome"]), selo, a["tipo"], a["gratis"], a["limite"],
        )

    # ------------------------------------------------------------------
    # Modelos gratuitos para plugar em qualquer agente
    # ------------------------------------------------------------------
    MODELOS = [
        ("OpenCode Zen", "Já vem no opencode, sem conta. É a fonte dos modelos &ldquo;Free&rdquo; rotativos que aparecem em <code>/models</code>."),
        ("Google AI Studio (chave Gemini)", "Camada gratuita da API Gemini, com limites de requisições por minuto e por dia. Conecte a chave no opencode com <code>/connect</code>."),
        ("OpenRouter", "Modelos marcados com <code>:free</code> no catálogo, com limite diário por conta. Bom para testar modelos abertos sem cartão."),
        ("Groq", "Camada gratuita para modelos abertos, com respostas muito rápidas e limite por minuto e por dia."),
        ("Ollama ou LM Studio", "Modelos rodando no seu computador: sem conta, sem limite e sem enviar código para fora. Pedem 16–32 GB de RAM e um modelo com suporte a tool calling; a qualidade fica abaixo dos modelos de fronteira."),
        ("Sua chave paga", "Quando quiser mais qualidade e previsibilidade: Anthropic, OpenAI, Google, DeepSeek e outros via <code>/connect</code>. Você paga por token, sem assinatura."),
    ]
    modelos_html = "".join(
        '<div class="card"><span class="tag">%d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, esc(t), d)
        for i, (t, d) in enumerate(MODELOS)
    )

    # ------------------------------------------------------------------
    # Checklist de ambiente pronto (salvo no navegador)
    # ------------------------------------------------------------------
    CHECK = [
        "Git instalado, com <code>user.name</code> e <code>user.email</code> configurados.",
        "Node.js 20 LTS ou mais novo e npm instalados (para a trilha em TypeScript).",
        "<code>opencode --version</code> responde no terminal.",
        "<code>opencode models</code> lista pelo menos um modelo <code>opencode</code> com &ldquo;free&rdquo; no nome — ou outro provedor já conectado.",
        "Fiz o pedido de teste abaixo no opencode e recebi uma resposta em três listas.",
        "Meu projeto tem um <code>AGENTS.md</code> curto com stack, comandos e convenções (modelo em Recursos).",
        "Criei um repositório no GitHub e enviei um commit de teste.",
        "Sei qual é o meu agente reserva (Copilot Free, Antigravity, Cline, Kilo Code ou modelo local).",
        "Li a política de dados do modelo gratuito que escolhi e não vou colar código confidencial.",
    ]
    check_html = "\n".join(
        '<label><input type="checkbox" class="progress-check" data-key="req-%d"><span>%s</span></label>' % (i, c)
        for i, c in enumerate(CHECK)
    )

    # ------------------------------------------------------------------
    # Blocos de codigo
    # ------------------------------------------------------------------
    cmd_unix = code_block(
        "# macOS e Linux (recomendado)\ncurl -fsSL https://opencode.ai/v2/install | bash",
        "Opção 1 · instalador oficial (macOS e Linux)",
    )
    cmd_brew = code_block(
        "# macOS e Linux com Homebrew\nbrew install anomalyco/tap/opencode-v2",
        "Opção 2 · Homebrew",
    )
    cmd_npm = code_block(
        "# Qualquer sistema com Node.js (inclui Windows)\nnpm install -g @opencode/cli",
        "Opção 3 · npm",
    )
    cmd_abrir = code_block(
        "opencode --version\ncd meu-projeto\nopencode",
        "Conferir e abrir o agente dentro do projeto",
    )
    prompt_teste = code_block(
        "Você é um dev sênior neste repositório. Não altere nenhum arquivo.\n"
        "Responda em três listas numeradas, sem introdução:\n"
        "1. Arquivos e stack do projeto, em até 5 linhas.\n"
        "2. Comandos para instalar dependências e rodar os testes.\n"
        "3. Riscos de segurança, dados pessoais ou segredos que você notou.",
        "Pedido de teste para o primeiro contato",
    )

    doc = head(
        "Requisitos e agentes de código gratuitos · Código com IA",
        "O que você precisa para acompanhar o curso: requisitos de máquina, instalação do opencode (agente padrão) e uma lista verificada de agentes de código com uso gratuito — Copilot Free, Antigravity, Codex, Cline, Kilo Code, Aider e mais.",
    )
    doc += header("requisitos")
    doc += """
<header class="page-hero"><div class="wrap">
  <p class="eyebrow">Antes da primeira aula · Semana 1</p>
  <h1>Requisitos e agentes gratuitos</h1>
  <p class="lead">O que você precisa para acompanhar o curso, como instalar o <b>opencode</b> (o agente padrão das aulas) e quais outros agentes de código dá para usar de graça hoje — com os limites e as pegadinhas de cada um.</p>
  <div class="meta-row">
    <span class="chip"><b>Ferramentas:</b> US$ 0</span>
    <span class="chip"><b>Verificado em</b> 18/12/2026</span>
    <a class="chip" href="semana-1.html" style="text-decoration:none">← Semana 1</a>
    <a class="chip" href="material-semana-1.html" style="text-decoration:none">Guia de prompt engineering</a>
  </div>
</div></header>

<div class="wrap article">
<main>
  <section id="resumo" style="padding:0">
    <h2 style="margin-top:0">Em 30 segundos</h2>
    <p>O curso inteiro pode ser feito com ferramentas gratuitas. Você precisa de um computador com terminal, Git, Node.js e um agente de código instalado. O agente padrão das aulas é o <b>opencode</b>: software livre, roda no terminal e já vem com modelos gratuitos, sem conta e sem cartão. Se um dia o limite diário bater, você troca de agente ou de modelo — ou usa um modelo local.</p>
    <div class="grid cols-3" style="margin-top:18px">
      <div class="card"><span class="tag">Máquina</span><h3>Computador de dev comum</h3><p>Linux, macOS ou Windows com WSL. 8 GB de RAM e 5 GB livres já bastam para tudo, menos rodar modelo local.</p></div>
      <div class="card"><span class="tag">Contas</span><h3>GitHub gratuito</h3><p>Uma conta no GitHub para guardar os exercícios e abrir PRs. Nenhuma assinatura paga é necessária.</p></div>
      <div class="card"><span class="tag">Agente</span><h3>opencode instalado</h3><p>Um comando de instalação, <code>/models</code> para escolher um modelo grátis e <code>/init</code> para gerar o <code>AGENTS.md</code>.</p></div>
    </div>
    <div class="callout tip"><p><b>A ferramenta é meio, não conteúdo.</b> As aulas mostram o opencode porque ele é o padrão do curso, mas você pode fazer todos os exercícios com qualquer agente desta página. O que se avalia é o raciocínio, não o programa.</p></div>
  </section>

  <section id="maquina" style="padding:0">
    <h2>Requisitos de máquina e software</h2>
    <p>Nada de máquina potente: quem roda o modelo é o servidor dele, não o seu computador. Processador e memória só importam se você quiser rodar um modelo local.</p>
    <div class="table-wrap" style="margin-top:18px">
      <table>
        <tr><th>Item</th><th>Mínimo para o curso</th><th>Observação</th></tr>
        <tr><td><b>Sistema</b></td><td>Linux, macOS ou Windows 10/11</td><td>No Windows, use o WSL ou instale o opencode via npm ou binário avulso.</td></tr>
        <tr><td><b>Memória</b></td><td>8 GB de RAM</td><td>16 GB deixam tudo mais confortável. 16–32 GB só se for rodar modelo local.</td></tr>
        <tr><td><b>Disco</b></td><td>5 GB livres</td><td>O binário do opencode tem cerca de 260 MB; Node e dependências do projeto ocupam o resto.</td></tr>
        <tr><td><b>Terminal</b></td><td>bash, zsh ou PowerShell</td><td>O agente padrão roda no terminal; um terminal moderno (WezTerm, Alacritty, Ghostty, Kitty, iTerm2 ou o do VS Code) é mais confortável.</td></tr>
        <tr><td><b>Git e GitHub</b></td><td>Git 2.40+ e conta gratuita no GitHub</td><td>Todo exercício vira commit e PR. Configure <code>user.name</code> e <code>user.email</code>.</td></tr>
        <tr><td><b>Node.js</b></td><td>Node 20 LTS ou superior + npm</td><td>Necessário para a trilha em TypeScript. A trilha em Python pede Python 3.11+.</td></tr>
        <tr><td><b>Editor</b></td><td>VS Code ou similar</td><td>Não é obrigatório para o opencode, mas ajuda a ler o diff e revisar o código.</td></tr>
        <tr><td><b>Internet</b></td><td>Banda razoável + câmera e microfone</td><td>Modelos hospedados e encontros ao vivo. Modelo local funciona sem internet.</td></tr>
        <tr><td><b>Navegador</b></td><td>Atualizado (Chrome, Firefox, Safari ou Edge)</td><td>Para acessar o GitHub, este site e os slides.</td></tr>
      </table>
    </div>
  </section>

  <section id="instalar" style="padding:0">
    <h2>Instalando o opencode (agente padrão)</h2>
    <p>O opencode é um agente de código livre (MIT) que roda no terminal, com app desktop e extensão de IDE opcionais. O opencode 2 é a versão atual e a que recebe os modelos gratuitos. Escolha <b>uma</b> forma de instalar:</p>
    @@CMD_UNIX@@
    @@CMD_BREW@@
    @@CMD_NPM@@
    <div class="callout warn"><p><b>No Windows:</b> o instalador por script não roda nativamente. Use npm, baixe o binário avulso (.zip) na página de download do opencode ou rode o instalador Unix dentro do WSL. Gerenciadores de pacotes do Windows não são suportados no opencode 2.</p></div>
    <p style="margin-top:22px">Depois de instalar, abra um terminal novo (o instalador adiciona <code>~/.opencode/bin</code> ao PATH) e siga a ordem:</p>
    @@CMD_ABRIR@@
    <ol class="steps" style="margin-top:20px">
      <li><b>Confira a versão.</b> <code>opencode --version</code> precisa responder 2.x. Se o comando não for encontrado, feche e abra o terminal de novo.</li>
      <li><b>Abra o agente dentro de um repositório.</b> <code>cd</code> até a pasta do seu projeto de exercícios e rode <code>opencode</code>. Ele lê os arquivos daquela pasta; não abra na pasta pessoal inteira.</li>
      <li><b>Escolha um modelo grátis.</b> Dentro do opencode, digite <code>/models</code> e escolha um modelo do provedor <code>opencode</code> (os nomes terminam em <i>Free</i>, ou <code>opencode/big-pickle</code>). Sem nenhuma conta conectada, é o que aparece. Para outro provedor, use <code>/connect</code>.</li>
      <li><b>Crie o <code>AGENTS.md</code>.</b> Rode <code>/init</code>: o agente lê o repositório e escreve um arquivo de regras do projeto. Depois enxugue para no máximo 60 linhas — o modelo está em <a href="recursos.html#agents">Recursos</a>.</li>
      <li><b>Faça o pedido de teste.</b> Se o agente responder às três listas, o ambiente está pronto. Se ele pedir permissão para ler arquivos, autorize.</li>
    </ol>
    @@PROMPT_TESTE@@
  </section>

  <section id="verificar" style="padding:0">
    <h2>Checklist: ambiente pronto</h2>
    <p>Marque cada item conforme for conferindo. O progresso fica salvo neste navegador.</p>
    <div class="card check" style="margin-top:16px">
      @@CHECKLIST@@
    </div>
    <div class="callout tip"><p><b>Deu ruim em algum item?</b> Traga a mensagem de erro completa — não um resumo — para o primeiro encontro. Erro de instalação é assunto de aula: ler a saída real antes de pedir ajuda ao agente já é metade do trabalho.</p></div>
  </section>

  <section id="agentes" style="padding:0">
    <h2>Outros agentes com uso gratuito</h2>
    <p>Sim, existem vários. A lista abaixo foi conferida em <b>18 de dezembro de 2026</b>. Duas coisas mudam muito rápido nesse mercado: a camada gratuita de cada serviço e o catálogo de modelos grátis. Antes de instalar, confira na página oficial; a coluna de limite diz onde está a pegadinha.</p>
    <div class="table-wrap" style="margin-top:18px">
      <table style="min-width:780px">
        <tr><th>Agente · onde roda</th><th>O que é grátis</th><th>Limite e pegadinha</th></tr>
        @@AGENTES@@
      </table>
    </div>
    <p style="margin-top:6px;color:var(--ink-2);font-size:14.5px">Também existem editores com plano gratuito limitado (Cursor, Windsurf, Kiro, Trae) e outros agentes open source que aceitam sua chave (Crush, Pi, Continue). Servem para experimentar, mas os limites mudam com frequência e não são a aposta mais estável para as oito semanas.</p>
  </section>

  <section id="modelos" style="padding:0">
    <h2>Modelos gratuitos para plugar em qualquer agente</h2>
    <p>O opencode, o Cline, o Kilo Code, o Aider e o Goose são gratuitos; o que custa é o modelo atrás deles. Estas são as formas de conseguir um modelo sem pagar:</p>
    <div class="grid cols-2" style="margin-top:18px">
      @@MODELOS@@
    </div>
    <div class="callout tip"><p><b>Estratégia para as oito semanas:</b> use o opencode com um dos modelos grátis do Zen no dia a dia. Quando o limite diário bater, troque para o Copilot Free no VS Code ou para o Antigravity — ou escolha outro modelo em <code>/models</code>. Nenhuma dessas opções precisa de cartão.</p></div>
  </section>

  <section id="antigas" style="padding:0">
    <h2>Cuidado com listas antigas</h2>
    <p>Muito guia de &ldquo;agentes grátis&rdquo; que aparece na busca está desatualizado. Se você ler uma destas afirmações por aí, desconfie:</p>
    <div class="callout warn">
      <ul class="ticks" style="margin:0">
        <li><b>&ldquo;Gemini CLI é grátis: 1.000 requisições por dia&rdquo;.</b> O acesso gratuito individual foi encerrado em 18/06/2026; o Google moveu o uso gratuito para o Antigravity CLI. Hoje o Gemini CLI atende licenças Code Assist e chaves pagas.</li>
        <li><b>&ldquo;Qwen Code tem login grátis&rdquo;.</b> O login por Qwen OAuth foi descontinuado em 15/04/2026. Hoje o Qwen Code pede chave de API ou plano Qwen.</li>
        <li><b>&ldquo;Use o Roo Code&rdquo;.</b> A extensão foi encerrada em 15/05/2026. O Kilo Code é o sucessor mais direto.</li>
        <li><b>&ldquo;Claude Code é grátis&rdquo;.</b> Não tem camada gratuita: exige plano Claude pago ou chave da API Anthropic.</li>
        <li><b>&ldquo;Instale o opencode com <code>opencode.ai/install</code>&rdquo;.</b> Esse é o instalador da versão 1, que não usa mais os modelos grátis. Para o opencode 2, use <code>opencode.ai/v2/install</code>, o Homebrew <code>anomalyco/tap/opencode-v2</code> ou o pacote <code>@opencode/cli</code>.</li>
      </ul>
    </div>
    <p style="margin-top:16px">Por isso esta página leva data. Se você estiver lendo depois de março de 2027, confira as páginas oficiais de preço dos agentes antes de confiar em qualquer número daqui.</p>
  </section>

  <section id="privacidade" style="padding:0">
    <h2>Privacidade: o que o grátis cobra</h2>
    <p>Modelo gratuito não é modelo anônimo. Em troca de não pagar com dinheiro, você pode estar pagando com dados, com cota ou com atenção. Quatro regras para não se queimar:</p>
    <div class="grid cols-2" style="margin-top:18px">
      <div class="card"><span class="tag warn-tag">Dados</span><h3>Leia a política de cada modelo</h3><p>Na lista do opencode de hoje, <code>deepseek-v4.1-flash-free</code> e <code>hy4-flash-free</code> dizem &ldquo;zero retenção, não usado para treino&rdquo;; já Big Pickle, Iceman Free e Flint 1.1 Free podem usar dados para melhorar o modelo, e os Nemotron Free da NVIDIA são trial sem dados confidenciais. A descrição aparece no <code>/models</code>.</p></div>
      <div class="card"><span class="tag warn-tag">Cota</span><h3>Tenha sempre um plano B</h3><p>Modelos grátis saem do catálogo sem aviso e batem limite diário. Deixe um segundo agente pronto (Copilot Free ou Antigravity) e um segundo modelo já escolhido. Trocar de modelo leva 10 segundos; trocar de ferramenta no meio de um exercício, não.</p></div>
      <div class="card"><span class="tag warn-tag">Segredos</span><h3>Nada de <code>.env</code> ou dado real</h3><p>Nunca cole tokens, senhas, dados de cliente ou código proprietário da empresa em um modelo gratuito. No curso, use só o repositório de exercícios e dados de exemplo. O <code>.gitignore</code> é seu amigo.</p></div>
      <div class="card"><span class="tag warn-tag">Trabalho</span><h3>A política da empresa manda</h3><p>Se você for usar isso no trabalho, pergunte ao time de segurança qual ferramenta é aprovada antes de instalar qualquer coisa. Em dúvida, use modelo local ou a ferramenta paga que a empresa já contratou.</p></div>
    </div>
  </section>

  <section id="escolher" style="padding:0">
    <h2>Qual escolher?</h2>
    <div class="table-wrap" style="margin-top:18px">
      <table>
        <tr><th>Se você quer…</th><th>Use</th></tr>
        <tr><td>Seguir as aulas exatamente como o instrutor demonstra</td><td><b>opencode</b> com um modelo grátis do Zen</td></tr>
        <tr><td>Continuar dentro do VS Code, sem terminal</td><td><b>Copilot Free</b> ou <b>Cline</b> / <b>Kilo Code</b></td></tr>
        <tr><td>A maior cota gratuita sem configurar nada</td><td><b>Antigravity</b> (cota semanal) ou <b>Copilot Free</b></td></tr>
        <tr><td>Aprovar cada passo do agente antes de executar</td><td><b>Cline</b> ou <b>Kilo Code</b></td></tr>
        <tr><td>Já paga ChatGPT</td><td><b>Codex</b> (app desktop, CLI ou IDE)</td></tr>
        <tr><td>Custo zero e privacidade total</td><td><b>opencode</b>, <b>Cline</b> ou <b>Aider</b> com modelo local via Ollama ou LM Studio</td></tr>
        <tr><td>Trabalhar com commit a cada mudança</td><td><b>Aider</b> no terminal</td></tr>
      </table>
    </div>
    <div class="callout tip"><p><b>Não sabe qual escolher?</b> Comece pelo opencode. Ele é o padrão das aulas, não pede conta e, se o modelo grátis do dia não servir, você troca em <code>/models</code> sem reinstalar nada.</p></div>
  </section>

  <div class="pager">
    <a href="semana-1.html"><small>← Semana 1</small>Prompt engineering e como a IA funciona</a>
    <a class="next" href="material-semana-1.html"><small>Material de apoio →</small>Prompt engineering: guia com exemplos</a>
  </div>
</main>

<aside class="toc" aria-label="Nesta página">
  <p>Nesta página</p>
  <a href="#resumo">Em 30 segundos</a>
  <a href="#maquina">Requisitos de máquina</a>
  <a href="#instalar">Instalar o opencode</a>
  <a href="#verificar">Checklist de ambiente</a>
  <a href="#agentes">Outros agentes gratuitos</a>
  <a href="#modelos">Modelos gratuitos</a>
  <a href="#antigas">Cuidado com listas antigas</a>
  <a href="#privacidade">Privacidade</a>
  <a href="#escolher">Qual escolher</a>
</aside>
</div>
"""
    doc = doc.replace("@@CMD_UNIX@@", cmd_unix)
    doc = doc.replace("@@CMD_BREW@@", cmd_brew)
    doc = doc.replace("@@CMD_NPM@@", cmd_npm)
    doc = doc.replace("@@CMD_ABRIR@@", cmd_abrir)
    doc = doc.replace("@@PROMPT_TESTE@@", prompt_teste)
    doc = doc.replace("@@CHECKLIST@@", check_html)
    doc = doc.replace("@@AGENTES@@", agente_rows)
    doc = doc.replace("@@MODELOS@@", modelos_html)
    doc += footer() + "</body>\n</html>\n"
    write("requisitos.html", doc)
