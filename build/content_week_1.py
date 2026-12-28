# -*- coding: utf-8 -*-
"""Conteudo da semana 1: prompt engineering."""

WEEK_1 = {
 "n": 1,
 "title": "Prompt engineering e como a IA funciona",
 "tagline": "O que é, como funciona e por que critérios de aceite mudam a resposta.",
 "idea": "Prompt engineering não é truque de mágica: é comunicação técnica. Um modelo de linguagem prevê a continuação mais provável do texto, então tudo o que você dá a ele (papel, tarefa, contexto, restrições, exemplos e critérios de aceite) muda o que ele produz. Aprender a montar esse pedido é o primeiro passo para dirigir um agente.",
 "objetivos": [
   "Explicar o que é prompt engineering e por que ele é comunicação técnica, não adivinhação.",
   "Descrever como um modelo de linguagem gera código: tokens, previsão, contexto e limites.",
   "Montar um prompt com perfil de atuação, tarefa única, contexto, restrições, critérios de aceite e formato de saída.",
   "Reconhecer prompts fracos e reescrevê-los com exemplos e critérios que dá para verificar.",
 ],
 "conceitos": [
   {"t": "O que é prompt engineering", "d": "É a prática de organizar a instrução, o contexto e os exemplos para obter do modelo uma resposta útil, confiável e verificável. Envolve decidir o que pedir, o que mostrar, o que proibir, como exemplificar e em que formato a resposta deve voltar. Não existe frase secreta: existe pedido claro e iteração com verificação."},
   {"t": "Como a IA gera código", "d": "O modelo quebra o texto em pedaços chamados tokens e prevê o próximo, por probabilidade. Ele aprendeu isso lendo milhões de repositórios, então imita muito bem o estilo de programar de gente de verdade. Mas imitar não é conferir: ele não roda o seu código e não conhece o seu sistema a menos que você mostre."},
   {"t": "Contexto é o que ele vê", "d": "Tudo o que o modelo considera são as regras do projeto, o seu pedido, os arquivos anexados e o histórico da conversa. O que não está lá, ele preenche com o padrão mais comum. Na maioria das vezes o erro nasce aí: não por falta de inteligência, mas por falta de informação ou de critério."},
   {"t": "Anatomia de um prompt que funciona", "d": "Seis blocos: perfil de atuação e projeto (onde estamos), tarefa única e específica, contexto real (arquivos, trechos, logs), restrições e o que não fazer, critérios de aceite (quando está pronto) e formato da resposta (como você quer receber). Nem todo prompt precisa dos seis, mas o problema quase sempre é um bloco que faltou."},
   {"t": "Técnicas que ajudam de verdade", "d": "Few-shot: mostrar um ou dois exemplos de entrada e saída esperada. Formato estruturado: pedir lista, tabela, JSON ou diff. Decomposição: uma tarefa por pedido. Planejar antes: pedir o plano e aprovar antes do código. Estado do erro: colar a saída real, não resumir. Iteração: verificar, apontar a diferença e pedir de novo."},
   {"t": "Critérios de aceite são a prova", "d": "O prompt diz o que você quer; o critério de aceite diz como saber se veio. 'Validar bem o CSV' não é critério. 'Linha sem vírgula vai para a lista de erros com o número da linha e o arquivo vazio retorna lista vazia sem quebrar' é. Sem critério testável, o agente escolhe o padrão médio dele, e você descobre o defeito tarde."},
 ],
 "roteiro": [
   ["0–15 min", "Conceito", "Prompt engineering em linguagem simples: comunicação técnica, não truque. Como o modelo gera código e quais são as camadas de contexto."],
   ["15–55 min", "Ao vivo: do vago ao engenheirado", "O instrutor pede uma leitura de CSV com uma frase vaga, aceita a primeira resposta e caça os defeitos. Depois reescreve o prompt com os seis blocos, roda de novo e compara. Fica claro o que mudou por causa de cada bloco."],
   ["55–78 min", "Prática guiada", "Cada pessoa reescreve o próprio pedido usando o modelo de prompt do material de apoio. Depois troca com um vizinho, que procura o bloco faltando ou o adjetivo sem critério."],
   ["78–90 min", "Fechamento", "Tour pelo material de apoio com os exemplos, checklist do exercício e a ponte para a Semana 2: critérios de aceite."],
 ],
 "exercicio": {
   "titulo": "Do prompt vago ao prompt engenheirado",
   "cenario": "Você recebeu de um cliente imaginário o pedido vago: 'quero uma função que leia um arquivo CSV de clientes e valide os dados'. Seu trabalho não é acertar de primeira: é mostrar, com dois prompts, como a engenharia de prompt muda a qualidade do que a IA entrega.",
   "passos": [
     "Em um repositório novo, envie ao seu agente só a frase do cliente, sem explicação extra. Salve o código gerado como versão A e guarde o prompt usado.",
     "Leia a versão A linha por linha e liste pelo menos 3 problemas reais: suposição sobre o separador, falta de tratamento de célula vazia, validação fraca de e-mail, erro engolido. Para cada um, escreva por que ele passa despercebido.",
     "Monte o prompt B com os seis blocos do material de apoio: perfil de atuação e projeto, tarefa única, contexto, restrições inclusive o que não fazer, critérios de aceite numerados e formato da resposta. Use os exemplos do guia como referência.",
     "Envie o prompt B e salve o código como versão B. Rode as duas versões com um caso normal e dois casos de borda (arquivo vazio, linha malformada).",
     "Compare: aponte três diferenças concretas e uma coisa que a versão B ainda errou ou exagerou. Em seguida, teste um ajuste fino de prompt (um exemplo a mais ou uma restrição mais clara) e diga o que mudou.",
     "Guarde os dois prompts no arquivo prompts.md, separados, com três linhas de reflexão sobre o que cada bloco acrescentou.",
   ],
   "entrega": ["prompts.md com o prompt A, o prompt B e a reflexão de três linhas", "Arquivos versao_a e versao_b (ou um único arquivo com as duas funções claramente separadas)", "Registro do teste com um caso normal e dois casos de borda"],
   "criterios": [
     "O prompt B tem os seis blocos e pelo menos 4 critérios de aceite que só se julgam com sim ou não.",
     "O prompt B inclui pelo menos uma restrição do tipo 'não faça' e um formato de resposta explícito.",
     "Os 3 problemas apontados na versão A são reais e você explica o efeito de cada um.",
     "Você tentou rodar as duas versões e mostrou o que aconteceu nos casos de borda.",
     "Você mostra um ajuste de prompt e o que ele mudou, em vez de apenas comparar vago contra bonito.",
   ],
   "dica": "Prompt bom não é o mais longo: é o que elimina dúvida. Se ficou maior e ainda vago, você só aumentou o volume. Troque cada adjetivo ('seguro', 'robusto', 'cuidadoso') por um critério que dá para testar.",
   "code": {
     "label": "Modelo de prompt engenheirado (adaptado ao exercício)",
     "body": "# Prompt B: leitor de CSV de clientes\n\nPapel: voce e um dev senior em TypeScript, em um repo\nsem dependencias externas alem do runtime.\nTarefa: implementar lerClientes(caminho): Resultado.\n\nContexto:\n- CSV com cabecalho nome,email,telefone\n- separador pode ser virgula ou ponto e virgula\n- arquivo pode estar vazio ou ter linha malformada\n\nRestricoes:\n- nao adicionar nenhuma dependencia\n- nao lancar excecao nao tratada\n\nCriterios de aceite (numerados):\nCA-1: arquivo vazio retorna lista vazia e erros vazios\nCA-2: linha sem 3 colunas vai para erros com numero da linha\nCA-3: email sem @ vai para erros com motivo 'email invalido'\nCA-4: separador detectado pelo cabecalho\nCA-5: BOM e CRLF tratados sem sujeira na primeira coluna\n\nFormato da resposta:\n1. plano curto em 3 linhas\n2. codigo de lerClientes e do tipo Resultado\n3. 5 testes rodaveis, um caso de borda por teste\nSe algo for ambiguo, pergunte antes de escrever codigo."
   },
 },
 "armadilhas": [
   {"t": "Achar que prompt engineering é truque mágico", "d": "Não existe 'frase que força o modelo a acertar'. Existe pedido claro, critério verificável e iteração. Quem procura fórmula secreta só troca o problema de lugar."},
   {"t": "'Seja cuidadoso e escreva código seguro'", "d": "Adjetivo não vira instrução. 'Seja seguro' não diz o que validar nem o que está proibido. Troque por regras concretas: validar tal entrada, não logar token, recusar tamanho maior que X."},
   {"t": "Várias tarefas num prompt só", "d": "'Lê o CSV, cria a API, monta a tela e escreve a doc' dilui o foco e multiplica o que pode sair errado. Uma tarefa por pedido, uma entrega por tarefa."},
   {"t": "Prompt maior sem mais critério", "d": "Contexto excessivo distrai o modelo e aumenta o custo. Mais parágrafos não compensam falta de critério de aceite."},
   {"t": "'A IA usou essa biblioteca, logo existe'", "d": "Um pacote com nome convincente pode não existir ou estar abandonado. Sempre verifique no registro oficial antes de instalar."},
 ],
 "material": [
   {"href": "material-semana-1.html", "title": "Prompt engineering: guia de apoio com exemplos", "desc": "Anatomia do prompt, template copiável, 5 comparações de prompt ruim contra prompt engenheirado (feature, bug, testes, refatoração e revisão), técnicas em ação, antipadrões e checklist."},
 ],
 "proximo": "Ler o guia de apoio, trazer o prompts.md concluído e começar a pensar em critérios de aceite: na Semana 2 eles viram contrato escrito.",
 "slides": [
   {"kind": "title", "kicker": "Semana 1 de 7", "title": "Prompt engineering e como a IA funciona", "sub": "O que é, como funciona e por que critérios de aceite mudam a resposta."},
   {"kind": "big", "text": "Prompt engineering é <em>comunicação técnica</em>: contexto, tarefa, restrição e prova."},
   {"kind": "bullets", "title": "O que é, e o que não é", "items": ["É organizar instrução, contexto, exemplos e formato para obter uma resposta útil", "Não é palavra mágica nem truque secreto", "É iterativo: pede, verifica, aponta a diferença, pede de novo", "É a primeira camada de controle sobre um agente"]},
   {"kind": "big", "text": "O modelo não sabe. Ele <em>prevê</em> a continuação mais provável."},
   {"kind": "bullets", "title": "Como um modelo gera código", "items": ["Quebra o texto em tokens e prevê o próximo, por probabilidade", "Aprendeu padrões lendo milhões de repositórios", "Só considera o que está no contexto: regras, pedido, arquivos, histórico", "Imita muito bem. Não executa, não prova, não conhece o seu sistema"]},
   {"kind": "bullets", "title": "As três camadas do contexto", "items": ["Regras do projeto: AGENTS.md, convenções, comandos", "Seu pedido: tarefa, restrições, critérios de aceite, formato", "Materiais: arquivos, trecho de erro, exemplo parecido", "Faltou uma camada? O modelo completa com o padrão mais comum"]},
   {"kind": "bullets", "title": "Anatomia de um prompt que funciona", "items": ["Papel e projeto: onde estamos e qual é o padrão", "Tarefa única e específica", "Contexto real: arquivos, entradas, exemplos", "Restrições: o que não fazer", "Critérios de aceite: quando está pronto", "Formato: como a resposta deve voltar"]},
   {"kind": "cols", "title": "O mesmo pedido, dois prompts", "left_title": "Prompt vago", "left": ["'Faz um leitor de CSV que valida dados'", "Não diz o separador", "Não diz o que fazer com linha inválida", "Aceita qualquer código que 'pareça' bom"], "right_title": "Prompt engenheirado", "right": ["'Leia , ou ; e reporte erro por linha'", "'Arquivo vazio retorna lista vazia'", "'Sem dependências novas'", "'Entregue código + 5 testes, um por critério'"]},
   {"kind": "big", "text": "O prompt diz o que você quer. O <em>critério</em> diz como saber se veio."},
   {"kind": "cols", "title": "Critério de aceite é uma prova", "left_title": "Não é critério", "left": ["'Validar bem os dados'", "'Ser seguro e robusto'", "'Tratar os erros direito'", "'Código limpo'"], "right_title": "É critério", "right": ["'E-mail sem @ vai para erros com motivo'", "'Linha sem 3 colunas informa o número'", "'Arquivo vazio retorna lista vazia'", "'Nenhuma exceção não tratada sai da função'"]},
   {"kind": "bullets", "title": "Técnicas que ajudam de verdade", "items": ["Few-shot: mostre 1 ou 2 exemplos de entrada e saída", "Formato de saída: peça plano, código, testes, lista ou JSON", "Decomponha: uma tarefa por pedido", "Peça o plano primeiro, aprove, depois o código", "Itere colando a saída real do erro, não um resumo"]},
   {"kind": "cols", "title": "Técnica em ação: few-shot", "left_title": "Sem exemplo", "left": ["'Classifique o texto como bug ou feature'", "O modelo escolhe o rótulo e o formato dele", "Você recebe respostas ora em inglês, ora em português", "Formato imprevisível"], "right_title": "Com um exemplo", "right": ["'O botão não salva → bug'", "'Adicionar tema escuro → feature'", "'Agora classifique: filtro não limpa → ?'", "O formato fica estável em todas as respostas"]},
   {"kind": "big", "text": "Prompt bom não é o mais longo. É o que <em>elimina dúvida</em>."},
   {"kind": "demo", "title": "Ao vivo: do vago ao engenheirado", "items": ["Frase vaga ao agente, primeira resposta aceita sem ler", "Caça aos defeitos junto com a turma", "Prompt reescrito com os seis blocos", "Comparação lado a lado, rodando os casos de borda"]},
   {"kind": "exercise", "title": "Exercício da semana", "text": "Do prompt vago ao prompt engenheirado", "items": ["Gere a versão A com a frase vaga do cliente", "Liste 3 defeitos reais e por que passam despercebidos", "Monte o prompt B com os seis blocos e gere a versão B", "Rode casos de borda, ajuste um detalhe e conte o que mudou"]},
   {"kind": "bullets", "title": "Antes da Semana 2", "items": ["prompts.md com prompt A, prompt B e reflexão", "Guia de apoio lido: exemplos, template e checklist", "Sua régua de critério: 'dá para dizer sim ou não?'"]},
 ],
}
