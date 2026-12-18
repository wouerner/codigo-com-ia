# Código com IA · do prompt ao deploy

Site do curso online de codificação agêntica para desenvolvedores júnior. Oito semanas, encontros ao vivo de 90 minutos, exercícios práticos e projeto final em dupla.

**Site no ar:** https://codigo-com-ia-curso-de-codificacao-agentica-para-jwrkz28xyx.openbot.site

## O que tem aqui

| Pasta / arquivo | O que é |
|---|---|
| `site/` | O site estático pronto para publicar: HTML, CSS e JavaScript sem framework. |
| `site/index.html` | Página inicial com a tese do curso, as 8 semanas e a avaliação. |
| `site/semana-1.html` a `semana-8.html` | Aulas completas: objetivos, conceitos, roteiro do encontro, exercício com checklist, armadilhas e material de apoio. |
| `site/material-semana-1.html` | Guia de prompt engineering com exemplos: anatomia do prompt, template copiável, 5 comparações de prompt fraco contra prompt engenheirado, técnicas, antipadrões e checklist. |
| `site/requisitos.html` | Requisitos do curso e agentes de código com uso gratuito: opencode como agente padrão (instalação passo a passo), requisitos de máquina, checklist de ambiente e alternativas (Copilot Free, Antigravity, Codex, Cline, Kilo Code, Aider, Goose, OpenHands, Qwen Code). Lista verificada em 18/12/2026. |
| `site/aulas-praticas.html` | Banco de ideias para as aulas práticas: 24 exercícios (três por semana), com o que treinam, ponto de partida, passos, o que observar e variação. Mais seis aquecimentos de 5 minutos, checklist para montar a própria prática e notas para o instrutor. |
| `site/slides.html` | 78 slides em 8 baralhos, um por encontro. Setas do teclado navegam, Esc volta ao curso. |
| `site/projeto.html` | Projeto final, cronograma, entregáveis, rubrica e modelo de postmortem. |
| `site/recursos.html` | Modelo de `AGENTS.md`, checklist de revisão de PR, antipadrões, cuidados operacionais e glossário. |
| `site/assets/` | Estilos, fonte monoespaçada embutida, interações (tema claro/escuro, checklists salvos no navegador, navegação dos slides) e imagem de preview. |
| `build/` | Gerador em Python: conteúdo das semanas em módulos separados e templates HTML. Só é necessário para editar e regerar o site. |
| `plano-do-curso.md` | Plano pedagógico original em Markdown, com a ementa das 8 semanas. |

## Editar e regerar

Requisitos: Python 3. Nada de Node, npm ou dependências externas para o site.

```bash
python3 build/build.py        # regera todos os HTML em site/
```

O script `build/build.py` importa os conteúdos de:

- `build/content_week_1.py` — Semana 1 (prompt engineering)
- `build/content_weeks_1_4.py` — Semanas 2 a 4
- `build/content_weeks_5_8.py` — Semanas 5 a 8
- `build/build_material.py` — página de material de apoio da Semana 1
- `build/build_requisitos.py` — página de requisitos e agentes gratuitos (camadas gratuitas mudam; confira as datas antes de republicar)
- `build/build_praticas.py` — banco de ideias de aulas práticas, alinhado às 8 semanas

O CSS e o JavaScript ficam em `site/assets/` e são editados à mão.

Para regerar a imagem de preview (`site/assets/og.png`, 1200 x 630), que não é versionada aqui:

```bash
pip install pillow
python3 build/gen_og.py       # requer as fontes DejaVu
```

Depois de regerar, publique a pasta `site/` em qualquer hospedagem estática. O site está publicado via OpenBot (publicação válida por 30 dias, renovável).

## Fontes

- Texto e títulos: `system-ui` e Georgia, fontes do sistema (sem download).
- Código, rótulos e números monoespaçados: **Hurmit Nerd Font** (Hermit 2.0 com o patch do projeto Nerd Fonts), licença SIL Open Font License 1.1, © 2013 Pablo Caro. O woff2 foi reduzido a um subconjunto latino de 227 caracteres (os ícones do patch Nerd Fonts não são usados no site) e embutido em base64 no início de `site/assets/style.css`, com o texto da licença em comentário. Isso evita criar mais arquivos e mantém o site dentro do limite de 20 arquivos da hospedagem. Origem: [Nerd Fonts releases](https://github.com/ryanoasis/nerd-fonts/releases) (`Hermit.zip`, v3.5.1).

## Funcionalidades do site

- **Agente padrão gratuito:** o curso usa o opencode (open source, modelos grátis no OpenCode Zen) e a página de requisitos lista alternativas com uso gratuito. A camada gratuita de cada serviço muda com frequência; a página leva data de verificação.
- **Tema claro e escuro:** botão de sol/lua no topo de todas as páginas. A escolha fica salva no navegador; na primeira visita, segue a preferência do sistema.
- **Checklists interativos:** passos do exercício e checklist de revisão de PR ficam marcados localmente, por usuário.
- **Slides:** baralhos em tela cheia, com seletor de semana, setas do teclado e link direto para cada slide (ex.: `slides.html#s1-3`).
- **Links profundos:** cada página da semana tem âncoras por seção (`#exercicio`, `#slides` etc.).
- **Responsivo:** funciona em celular, tablet e desktop, sem requisições externas.

## Regenerar a partir do zero

O site é 100% estático. Para conferir localmente:

```bash
cd site
python3 -m http.server 8000
# abra http://localhost:8000
```

## Observações

- Os prompts e códigos de exemplo usam texto sem acentuação de propósito, para poderem ser copiados e colados direto em qualquer ferramenta.
- O site é público e não contém dados pessoais, credenciais ou chaves.
- Não há licença definida neste repositório. Se for reutilizar o material, combine com o autor.
