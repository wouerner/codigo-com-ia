# Código com IA: do prompt ao deploy

Curso online para desenvolvedores júnior no início de carreira, focado em **codificação agêntica**: usar agentes de IA como parceiros de engenharia, não como máquina de escrever código.

## Resumo executivo

| Item | Definição (padrão sugerido) |
|---|---|
| Público | Devs júnior com 0 a 2 anos de experiência, sabendo o básico de uma linguagem e git |
| Duração | 8 semanas |
| Encontros | 1 encontro online por semana, 90 min + 1 plantão de dúvidas opcional de 45 min |
| Carga extra | 2 a 3 h de exercício por semana |
| Turma | 15 a 25 pessoas, projeto final em duplas |
| Resultado | A pessoa entrega uma feature real de ponta a ponta conduzindo um agente, com testes, revisão e PR |

## A tese do curso

Júnior não precisa competir com a IA escrevendo mais rápido. Precisa aprender a **dirigir**: dar contexto, decompor o problema, revisar com critério e provar que funciona. O curso ensina o ciclo completo, não atalhos de prompt.

```mermaid
flowchart LR
    A[Problema] --> B[Especificar]
    B --> C[Planejar com agente]
    C --> D[Implementar em passos pequenos]
    D --> E[Testar e verificar]
    E --> F[Revisar como sênior]
    F -->|falhou| C
    F -->|ok| G[PR e deploy]
```

## Estrutura dos encontros

Toda semana o mesmo formato, para criar ritmo:

| Bloco | Tempo | O que acontece |
|---|---|---|
| Conceito | 15 min | Uma ideia central, com exemplo real de mercado |
| Ao vivo | 45 min | Instrutor resolve um problema do zero, errando de propósito |
| Prática guiada | 20 min | Turma repete o exercício em breakout ou no próprio repo |
| Fechamento | 10 min | Checklist da semana e dúvidas |

## Trilha de 8 semanas

| Semana | Tema | Ideia central | Exercício prático |
|---|---|---|---|
| 1 | Prompt engineering e como a IA funciona | O que é, como o modelo gera código, anatomia do prompt, critérios de aceite como prova | Do prompt vago ao prompt engenheirado: duas versões, casos de borda e material de apoio com exemplos |
| 2 | Do desejo à especificação | Critérios de aceite, decomposição, plan mode | Transformar um pedido vago em spec de 1 página |
| 3 | Contexto é tudo | AGENTS.md, regras do projeto, referências, contexto cirúrgico | Escrever o AGENTS.md de um repo bagunçado |
| 4 | Ciclo agêntico | Implementar feature com TDD conduzido por agente | Feature pequena com testes antes do código |
| 5 | Revisar código de IA | Code review, segurança, segredos, dependências | Revisar 3 PRs gerados por IA e achar os problemas |
| 6 | Debug agêntico | Quando o agente se perde: reproduzir, isolar, provar | Consertar um bug em repo desconhecido |
| 7 | Manter e evoluir | Refatorar, documentar, PRs pequenos, dívida técnica | Refatorar código legado sem quebrar testes |
| 8 | Projeto final e carreira | Demo day, portfólio, como falar disso em entrevista | Apresentar projeto e escrever postmortem |

## Detalhe de cada semana

### Semana 1: Prompt engineering e como a IA funciona
- O que é prompt engineering: comunicação técnica, não truque. Como o modelo prevê tokens e por que o contexto manda.
- Anatomia do prompt em seis blocos: papel e projeto, tarefa, contexto, restrições, critérios de aceite e formato da resposta.
- Técnicas com exemplos: few-shot, formato de saída, decomposição, plano antes do código, iteração com o erro real.
- Critérios de aceite como a parte do prompt que diz quando está pronto, ponte para a Semana 2.
- Material de apoio com template copiável e 5 comparações de prompt fraco contra prompt engenheirado.
- Armadilha da semana: confiar na resposta porque "compilou" ou porque o prompt ficou mais longo.

### Semana 2: Do desejo à especificação
- Pedido vago vira contrato: entrada, saída, casos de borda, o que não fazer.
- Planejar antes de codar: o agente propõe plano, você aprova.
- Exercício: receber um pedido de cliente em linguagem leiga e escrever a spec.
- Armadilha: pedir "um sistema de login completo" e receber 400 linhas.

### Semana 3: Contexto é tudo
- AGENTS.md e regras do projeto: como o agente passa a respeitar o time.
- Escolher arquivos de referência em vez de despejar o repositório.
- Contexto longo não é contexto melhor.
- Exercício: mapear convenções de um repo real e escrever as regras.

### Semana 4: Ciclo agêntico
- Teste primeiro, agente depois: a IA leva o crédito, você leva a garantia.
- Passos pequenos, commits pequenos, verificação a cada passo.
- Exercício: feature com 5 commits, cada um passando nos testes.

### Semana 5: Revisar código de IA
- Checklist de review: lógica, bordas, segurança, performance, legibilidade.
- Riscos clássicos: dependência desnecessária, segredo no código, validação ausente, SQL injection, permissões.
- Exercício: caça aos defeitos em 3 PRs.

### Semana 6: Debug agêntico
- Reproduzir antes de explicar. Log, teste que falha, hipótese, prova.
- Como sair do loop quando o agente repete a mesma correção errada.
- Exercício: bug em projeto que a pessoa nunca viu, tempo cronometrado.

### Semana 7: Manter e evoluir
- Código gerado por IA envelhece: precisa de teste, nome e documentação.
- Refatoração segura com rede de testes.
- Exercício: reduzir duplicação em módulo legado mantendo a suíte verde.

### Semana 8: Projeto final e carreira
- Demo day de 5 min por dupla.
- Como contar o processo no portfólio: problema, decisões, o que a IA fez e o que você corrigiu.
- Postmortem honesto: o que deu errado e o que aprendeu.

## Projeto final

Duas opções, escolhidas na semana 5:

1. **Feature em produto real**: uma melhoria pequena no produto da empresa de um dos alunos, com aprovação do time.
2. **Produto próprio em dupla**: app pequeno e útil, com autenticação, uma regra de negócio e testes.

Entregáveis:
- Repositório com histórico de commits legível.
- AGENTS.md do projeto.
- 3 PRs revisados por outra dupla.
- README com decisões e o que a IA errou no caminho.
- Demo de 5 min.

## Avaliação

| Critério | Peso | O que se observa |
|---|---|---|
| Exercícios semanais | 40% | Entrega no prazo e qualidade da verificação |
| Participação nas revisões | 15% | Qualidade do feedback dado aos colegas |
| Projeto final | 35% | Funciona, tem teste, histórico limpo e README honesto |
| Postmortem | 10% | Clareza sobre acertos e erros próprios |

Rubrica simples por exercício: **não fez / fez com ajuda / fez sozinho / fez e explicou**. O nível mais alto exige explicar a decisão em 3 frases.

## Ferramentas e ambiente

- Editor: VS Code ou similar.
- Agente padrão: **opencode** (open source, roda no terminal e tem modelos gratuitos no OpenCode Zen, sem conta e sem cartão). O curso não prende a turma a uma marca: alternativas com uso gratuito (GitHub Copilot Free, Google Antigravity, Codex no ChatGPT Free, Cline, Kilo Code, Aider, Goose, OpenHands, Qwen Code) e modelos locais via Ollama/LM Studio estão em `site/requisitos.html`, com data de verificação.
- Git e GitHub, com fluxo de branch e PR.
- Uma linguagem só, de preferência TypeScript ou Python, para reduzir ruído.
- Ambiente pronto na semana 1: guia de requisitos com passo a passo do opencode e checklist, repositório da turma, credenciais de teste.
- Banco de ideias para as aulas práticas em `site/aulas-praticas.html`: três práticas por semana, com prova e variação, mais aquecimentos de 5 minutos.
- Requisitos mínimos: Linux, macOS ou Windows com WSL; 8 GB de RAM (16 GB recomendado); 5 GB livres; Git 2.40+; Node.js 20 LTS+ (trilha TypeScript); VS Code ou similar.

## Antipadrões que o curso combate

| Antipadrão | Por que dói | O que ensinamos |
|---|---|---|
| Aceitar tudo sem ler | Bug silencioso e dívida técnica | Ler e explicar cada trecho antes de commitar |
| Prompt gigante | Agente se perde no meio | Contexto cirúrgico e plano em etapas |
| Sem testes | Não há como provar que funciona | Teste antes, verificação a cada passo |
| "Funciona na minha máquina" | Quebra no deploy | Reprodução e ambiente igual |
| Colar código de outro lugar | Licença e segurança | Origem, licença e revisão |
| Esconder o uso de IA | Perde a chance de aprender | Transparência no PR e no postmortem |

## Cuidados operacionais

- **Privacidade**: não colar código proprietário em ferramenta pública sem autorização. Ensinar a checar política da empresa.
- **Custo**: cada aluno precisa saber o custo da assinatura ou do token. O curso inteiro pode ser feito com as opções gratuitas (opencode + modelos free rotativos, com Copilot Free ou Antigravity como reserva); uma aula curta sobre limites, dados e custo entra na semana 1.
- **Dependência**: exercício sem agente em pelo menos duas semanas, para não perder o fundamento.
- **Nível da turma**: se houver muita variação, formar duplas mistas e ter exercício extra para quem termina antes.
- **Gravação**: gravar os encontros e liberar por 30 dias, com exercício vinculado.

## Próximos passos sugeridos

1. Fechar duração e dia da semana (padrão: 8 semanas, terça 19h, 90 min).
2. ~~Definir a linguagem e o agente padrão do curso.~~ Definido: TypeScript como base (Python como alternativa) e opencode como agente padrão, com alternativas gratuitas listadas no site.
3. Montar o repositório da turma com os exercícios quebrados.
4. Escrever o AGENTS.md modelo e o checklist de PR.
5. Testar a semana 1 com 2 ou 3 pessoas antes de abrir a turma.
