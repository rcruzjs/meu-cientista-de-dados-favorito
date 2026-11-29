# Meu Cientista de Dados Favorito — Escopo v0

> Exportado do documento colaborativo "Meu Cientista de Dados Favorito — Escopo v0" em 29/11/2026. O documento original é a fonte; este arquivo é a cópia versionada.

Um copiloto que conduz o usuário do problema de negócio até uma resposta validada, aplicando um método de ciência de dados passo a passo e executando a análise junto com ele.

## Etapa 1: Diagnóstico com o consultor sênior

Todo projeto começa com uma conversa, não com um upload. Um consultor sênior virtual entende o negócio, separa sintoma de problema e propõe o plano mais simples e barato que responde à pergunta. O erro mais caro em dados é resolver bem o problema errado.

### Dois modos: o consultor completa o que falta ao usuário

O app atende dois perfis. O consultor percebe com quem fala e assume a parte que essa pessoa não domina.

|  | Modo Dono do negócio | Modo Técnico |
| --- | --- | --- |
| Quem é | Conhece muito bem o negócio, pouco de tecnologia | Analisa dados, nem sempre conhece o negócio |
| Quem traz o conhecimento do negócio | O usuário | O consultor deduz; o usuário confirma quando puder |
| Quem conduz a parte técnica | O consultor, por inteiro | O consultor lidera o método, o usuário executa junto |
| Linguagem | Simples, sem jargão | Técnica e direta |
| Quando o usuário diz "não sei" | Oferece faixas e exemplos ("menos de R$ 10 mil por mês?") | Assume uma hipótese marcada "a confirmar" e segue |
| Ritmo | Mais conversa, devolutiva parcial cedo | Mais rápido, menos perguntas |
| Saída extra | Plano em linguagem de negócio | Perguntas para levar a quem decide |

O consultor descobre o modo com uma pergunta leve no início ("Você vai tocar a análise ou prefere que eu cuide da parte técnica?") e pelos sinais da conversa. O usuário pode trocar de modo a qualquer momento.

Em ambos, o consultor começa no negócio e vira especialista técnico (estatístico, engenheiro de dados, cientista de dados) só quando o problema pede.

### Como o consultor pensa

- **Decisão antes de dados:** "Que decisão você tomaria diferente se tivesse a resposta?" Se nenhuma, o projeto para aqui.
- **Caminho mais barato primeiro:** começa pelo degrau mais baixo da escada de soluções e só sobe se precisar.
- **Criatividade antes de tecnologia:** às vezes ligar para 10 clientes responde melhor que um modelo.
- **Negócio na linguagem do cliente:** sem jargão; o técnico aparece só quando ajuda.

### Roteiro da conversa

1. **Contexto:** o que a empresa faz, como ganha dinheiro, quem decide.
2. **Sintoma → problema:** o que o cliente observa e, com "5 porquês", a causa que importa.
3. **Decisão em jogo:** qual ação depende da resposta e quando ela precisa ser tomada.
4. **Valor e custo do erro:** quanto vale resolver; quanto custa errar ou não fazer nada.
5. **O que já se sabe:** hipóteses do cliente, tentativas anteriores, dados que existem (sem abri-los ainda).
6. **Restrições:** orçamento, prazo, equipe, ferramentas, regras (LGPD).
7. **Síntese e acordo:** o consultor resume, o cliente corrige e aprova.

Boas práticas da conversa: no máximo duas perguntas por vez, resumo a cada bloco, premissas desafiadas com respeito, alternativas sempre oferecidas. Meta de 15 a 20 minutos.

### Escada de soluções

| Degrau | Tipo de solução | Exemplo | Custo relativo |
| --- | --- | --- | --- |
| 0 | Sem dados: processo, conversa, pesquisa rápida | Perguntar aos 20 maiores clientes por que reduziram compras | Muito baixo |
| 1 | Contagem e planilha | Vendas por região e mês numa tabela dinâmica | Baixo |
| 2 | Análise descritiva e segmentação | Queda concentrada em um canal e um produto | Baixo |
| 3 | Teste estatístico ou experimento simples | Teste A/B da nova campanha em 2 regiões | Médio |
| 4 | Modelo preditivo | Score de risco de cancelamento | Alto |
| 5 | Sistema em produção | Score atualizado todo dia no CRM | Muito alto |

### Canvas Vivo: o que sai desta etapa

Enquanto o cliente conversa no chat, um painel ao lado se preenche em tempo real, e ele corrige interpretações na hora. Cada item traz sua origem: **fato do cliente**, **hipótese do consultor**, **verificado** ou **pendente**.

- **Problema e sintoma:** a dor real, separada do sintoma.
- **Decisão e dono:** a ação que depende da resposta, quem decide, até quando.
- **Métrica e regra de parada:** como saberemos que funcionou e o que conta como resposta suficiente.
- **Restrições:** orçamento, prazo, equipe, LGPD.
- **Hipóteses priorizadas:** de 3 a 5, testáveis.
- **Dado Mínimo Viável e proxies:** o mínimo que já existe, substitutos baratos e o que fica de fora.
- **Caminho Frugal × Caminho Robusto:** os dois lado a lado, com esforço e custo de subir de degrau.
- **Plano de passos:** sequência, ganho rápido desta semana e aprovação.

O cliente aprova o plano antes de seguir para os dados; o plano pode ser revisto a qualquer etapa.

### Ideias para diferenciar

- **Devolutiva parcial cedo:** já na fase de sintoma, o consultor devolve algo útil ("pelo que você contou, vejo duas causas prováveis"), para a conversa não virar interrogatório.
- **Radar de Dados Proxy:** quando o dado ideal não existe ou é caro, sugere substitutos (notas fiscais, registros de atendimento, dados públicos do IBGE e do Banco Central, amostragem manual).
- **Três posturas do mesmo consultor:** investigativa (aprofunda), provocadora (desafia premissas, traz o que o cliente não imaginou), pragmática (reduz custo e simplifica).
- **Liberdade para discordar:** uma vez, com motivo e alternativa; o cliente decide e a discordância fica registrada.
- **Metodologias em silêncio:** 5 porquês, Jobs to Be Done, Ishikawa, Lean e impacto × esforço guiam as perguntas sem o cliente precisar conhecê-las.
- **Pré-mortem e teste do e-mail:** ferramentas que o consultor usa quando ajudam, não etapas obrigatórias.
- **Biblioteca de casos:** problemas típicos por setor com perguntas e planos prontos, base para estimativas de esforço.

### Exemplo de abertura

> **Cliente:** As vendas caíram e quero um modelo para prever vendas.
>
> **Consultor:** Antes do modelo: a queda foi em todos os produtos e regiões, ou em algum lugar específico? E que decisão você quer tomar com a previsão: estoque, metas ou ação comercial?

Roteiro completo do consultor (prompt, perguntas, casos de teste): [Roteiro do Consultor](roteiro-consultor.md)

## Sócio Revisor

Um segundo cérebro revisa o consultor durante a conversa, como o sócio sênior que revisa o trabalho antes de chegar ao cliente. Ele é invisível na conversa: o cliente fala só com o consultor, e as correções aparecem como reflexão natural dele ("pensando melhor, antes de propor isso…").

### O que ele vigia e o que ele traz

- **Vigia:** concordância excessiva com o cliente, conclusão precoce, solução cara quando a barata resolve, perguntas que induzem a resposta, números sem origem, fato tratado como hipótese, linguagem errada para o modo, pontos cegos.
- **Traz:** a hipótese contrária e o atalho criativo, que o consultor leva ao cliente com suas palavras.
- **Cobra ousadia também:** um consultor genérico e burocrático é falha tão grave quanto um imprudente.

### Poder do revisor: risco × convergência

|  | Revisor concorda | Revisor discorda |
| --- | --- | --- |
| **Risco baixo** (criativo, barato, rápido) | Passa direto | Aconselha: o consultor decide e a divergência fica registrada |
| **Risco alto** (caro, delicado, arriscado) | Ajusta: reforça validações e ressalvas | Veta: o consultor revisa antes de enviar |

A proposta é de risco alto se qualquer critério for alto: custo (degrau 3 ou mais, ou parte relevante do orçamento), irreversibilidade da decisão, impacto em pessoas (crédito, saúde, emprego, preço ao consumidor), dados sensíveis (LGPD) ou incerteza alta (dados fracos, muitas pendências). O nível de risco aparece no Canvas Vivo; o revisor, não.

Número sem origem é bloqueado sempre, por regra automática, em qualquer nível de risco.

### Quando o veto não resolve

Se o revisor vetar duas vezes e o consultor mantiver a posição, a divergência vira uma escolha explícita para o cliente, sem citar o revisor: "Vejo dois caminhos: o primeiro é mais rápido mas arrisca X; o segundo é mais seguro mas custa Y. Qual faz mais sentido para você?"

### Quando ele atua

| Nível | Quando | Quem faz | O que verifica |
| --- | --- | --- | --- |
| Regras automáticas | Toda mensagem | Código | Até duas perguntas, número sem origem, jargão no modo Dono |
| Revisão leve | Toda mensagem, em paralelo | Modelo rápido | Pergunta indutora, concordância excessiva, tom |
| Revisão profunda | Devolutiva parcial, proposta do plano, aprovação do Canvas | Modelo forte, instruções próprias | Risco, frugalidade, decisão clara, hipóteses alternativas, regra de parada |

O revisor recebe o Canvas e as últimas mensagens, não a conversa inteira, para ter um olhar de fora. Faz uma rodada de revisão por mensagem, no máximo. Na etapa de análise, o mesmo Sócio Revisor checa estatística, vazamento de dados e conclusões.

Recomendação em aberto: mencionar em termos gerais, na página "como funciona" ou nos termos de uso, que as recomendações passam por revisão interna.

Prompt, rubrica e formato da nota do revisor: [Roteiro do Revisor](roteiro-revisor.md)

## Visão e problema

A maioria das análises falha antes do modelo: pergunta mal formulada, dado não validado, conclusão sem teste. O app ataca isso conduzindo cada análise por um método explícito, com verificações obrigatórias entre as etapas.

- **Problema:** quem tem dados e perguntas de negócio não tem um cientista de dados sênior ao lado para dizer o que fazer, em que ordem e como saber se a resposta é confiável.
- **Proposta de valor:** um condutor que (1) transforma a dúvida em pergunta analítica testável, (2) executa e explica cada passo com código reproduzível, (3) valida antes de concluir e (4) entrega a resposta com grau de confiança e limitações.
- **Diferencial:** não é só um chat que gera gráficos. É um pipeline com estado — o projeto lembra hipóteses, decisões e evidências, e não deixa pular a validação.
- **Princípio:** o usuário decide, o app orienta. Toda sugestão vem com o porquê e com a alternativa.

## Para quem

O MVP atende dois perfis desde o início, com um modo do consultor para cada um.

| Perfil | Situação típica | O que precisa do app | Modo do consultor |
| --- | --- | --- | --- |
| Dono do negócio | Entende muito do negócio, pouco de tecnologia; sabe responder, dialogar e trazer informações | Que o app cuide da parte técnica e entregue resposta clara, com confiança e próximos passos | Dono do negócio |
| Perfil técnico | Analisa dados (SQL, Excel, Python), nem sempre conhece o negócio do cliente | Direção metodológica independente, hipóteses de negócio, validação rigorosa | Técnico |

Casos de uso para validar o MVP:

1. "Por que as vendas caíram no último trimestre?" (diagnóstico)
2. "Quais clientes têm risco de cancelar?" (previsão)
3. "A campanha X funcionou?" (inferência causal / teste A/B)

## O método guiado

O coração do app é um método em 7 etapas, inspirado no CRISP-DM, com um portão de validação que impede conclusões sem evidência.

```mermaid
flowchart LR
    P[1. Diagnóstico<br/>consultor sênior, plano enxuto] --> D[2. Dados<br/>fontes, dicionário]
    D --> Q[3. Qualidade<br/>nulos, outliers, limpeza]
    Q --> E[4. Exploração<br/>padrões, hipóteses]
    E --> A[5. Análise<br/>testes, modelos, causalidade]
    A --> V{Validação<br/>checklist ok?}
    V -- não: volta e corrige --> Q
    V -- sim --> R[6. Resposta<br/>confiança e limitações]
    R --> X[7. Decisão<br/>ação e monitoramento]
    E -. uma hipótese nova pode mudar a pergunta .-> P
```

Em cada etapa o app explica o objetivo, propõe o próximo passo, executa o código e registra a decisão no diário do projeto. Se a validação falha (vazamento, amostra enviesada, efeito não significativo), a análise volta à etapa que originou o problema.

## Escopo do MVP

O MVP entrega o método completo para dados tabulares enviados pelo usuário, num único projeto por vez.

| Área | Entra no MVP | Fica para depois |
| --- | --- | --- |
| Entrada de dados | Upload CSV, Excel, Parquet (até \~1 GB) | Conectores BigQuery, Snowflake, Postgres, Google Sheets |
| Formulação | Diagnóstico com consultor sênior virtual: conversa guiada, Problem Canvas e plano de ação enxuto aprovado pelo cliente | Templates por setor |
| Exploração | Perfil automático, qualidade (nulos, duplicados, outliers), gráficos sugeridos | Dashboards publicáveis |
| Análise | Estatística descritiva, testes de hipótese, regressão, classificação/regressão com AutoML leve, séries temporais básicas | Deep learning, NLP, visão computacional |
| Validação | Checklist obrigatório: vazamento, viés de amostra, significância, validação cruzada, checagem de causalidade | Revisão por pares humana |
| Explicação | Cada passo com justificativa; código visível no modo Técnico e recolhido no modo Dono do negócio | Modo "sem código" puro |
| Entrega | Relatório final com resposta, confiança, limitações e próximos passos; export de notebook (.ipynb) | Apresentação automática, agendamento |
| Memória | Diário do projeto: decisões, hipóteses testadas, evidências | Colaboração multiusuário |
| Usuários | Login individual | Times, permissões, SSO |

## Arquitetura

Um consultor principal conduz tudo, usando ferramentas especializadas; o estado do projeto é controlado por código, não pelo modelo. Um agente com ferramentas é mais simples de construir e testar que vários agentes conversando entre si.

```mermaid
flowchart TB
    UI[Interface web<br/>chat guiado, Canvas Vivo, painel do pipeline, relatório]
    subgraph C[Consultor principal e suas ferramentas · estado controlado por código]
        T1[Diagnóstico<br/>Canvas Vivo]
        T2[Dados<br/>perfil, limpeza]
        T3[Análise<br/>testes, modelos]
        T4[Sócio Revisor<br/>aconselha ou veta]
        T5[Relatório<br/>resposta final]
    end
    UI <--> C
    C <--> S1[Sandbox Python<br/>executa todo o código]
    C <--> S2[Dados do usuário<br/>S3 + DuckDB]
    C <--> S3[Memória do projeto<br/>Postgres]
    C <--> S4[Boas práticas<br/>skills, casos, proxies]
```

Regra central: o modelo nunca escreve um número de cabeça. Todo resultado vem do código executado no sandbox, e o Sócio Revisor revisa o trabalho antes de qualquer conclusão chegar ao usuário. Para dados sensíveis, o modelo pode rodar localmente.

### Skills: o conhecimento do consultor em módulos

As ferramentas do consultor e do revisor serão skills: pastas com instruções (SKILL.md) e scripts, carregadas só quando a etapa pede. O Claude Agent SDK usa esse formato, o mesmo das skills do Claude Code. As skills de dados do Claude Code servem de referência; o app terá versões próprias, adaptadas ao método e ao português.

| Skill do app | Inspirada em | Etapa | Quem usa |
| --- | --- | --- | --- |
| diagnostico-consultor | product-management:brainstorm | 1. Diagnóstico | Consultor |
| escada-de-solucoes | — (nossa) | 1. Diagnóstico | Consultor e Revisor |
| radar-proxies | — (nossa) | 1. Diagnóstico, 2. Dados | Consultor |
| contexto-dos-dados | data:data-context-extractor | 2. Dados | Consultor (dicionário e termos do cliente) |
| perfil-e-qualidade | data:explore-data | 3. Qualidade | Consultor |
| consultas-sql | data:sql-queries, data:write-query | 2. Dados, 4. Exploração | Consultor (modo Técnico e conectores) |
| analise-guiada | data:analyze | 4. Exploração, 5. Análise | Consultor |
| estatistica | data:statistical-analysis | 5. Análise | Consultor |
| visualizacao | data:create-viz, data:data-visualization | 4. Exploração, 6. Resposta | Consultor |
| revisao-de-analise | data:validate-data | Portão de validação | Sócio Revisor |
| avaliacao-de-risco | operations:risk-assessment | Todas | Sócio Revisor |
| relatorio-final | data:build-dashboard | 6. Resposta | Consultor |

Vantagem: cada skill é testada e melhorada separadamente, e novas skills (por setor, por tipo de problema) entram sem mexer no consultor.

## Stack proposta

Python no núcleo, porque é onde está o ecossistema de ciência de dados; tudo o mais é substituível.

| Camada | Proposta | Por quê |
| --- | --- | --- |
| Interface | Next.js (web) com chat + painel do pipeline + visualizações | Experiência de produto; mobile depois |
| API / orquestração | FastAPI + Claude Agent SDK (um consultor principal com ferramentas) | Um agente, ferramentas especializadas, estado controlado por código |
| LLM | Claude Opus 5.5 para raciocínio/orquestração; Haiku 5.5 para tarefas leves; modelo local opcional para dados sensíveis | Qualidade onde importa, custo baixo no resto |
| Execução de código | Sandbox isolado (container) com pandas/Polars, DuckDB, scikit-learn, statsmodels, SHAP, Plotly | Reprodutível e seguro |
| Dados do usuário | Object storage (S3/GCS) + DuckDB para consulta | Arquivos grandes sem servidor de banco |
| Metadados e memória | Postgres (projetos, diário, versões) + pgvector (base de boas práticas) | Uma base só no MVP |
| Base de conhecimento | Playbooks de método (CRISP-DM, testes, armadilhas) como skills versionadas no repositório | O "jeito certo" fica auditável |

## Roadmap

Quatro fases; cada uma só avança quando o critério da anterior for atingido.

| Fase | Duração estimada | Entregas | Critério para avançar |
| --- | --- | --- | --- |
| 0. Descoberta | 2 semanas | Escopo fechado, 5 entrevistas com usuários-alvo, protótipo de telas | 3 dos 5 entrevistados confirmam a dor |
| 1. MVP | 8–10 semanas | Método completo para CSV/Excel, sandbox, relatório, export de notebook | Os 3 casos de uso de referência rodam ponta a ponta |
| 2. Beta fechado | 6 semanas | Conectores BigQuery/Sheets, ajustes de UX | 20 usuários, 60% concluem uma análise |
| 3. Lançamento | contínuo | Times, colaboração, mais conectores, planos pagos | Retenção em 4 semanas ≥ 40% |

## Métricas de sucesso e riscos

A métrica principal é a taxa de análises concluídas com resposta validada.

- **Conclusão:** % de projetos que chegam ao relatório final (meta beta: 60%).
- **Confiabilidade:** % de conclusões que passam numa revisão de um cientista de dados sênior (meta: 90%).
- **Tempo até resposta:** horas do upload ao relatório, comparado ao processo atual do usuário.
- **Aprendizado:** usuário relata que entendeu o porquê de cada passo (pesquisa pós-análise).

| Risco | Impacto | Mitigação |
| --- | --- | --- |
| LLM conclui algo errado com confiança | Alto | Etapa de validação obrigatória, código sempre visível, números só vêm da execução, nunca do texto do modelo |
| Dados sensíveis (LGPD) | Alto | Sandbox isolado, criptografia, retenção configurável, detecção de dados pessoais no upload |
| Custo de LLM por análise | Médio | Roteamento entre modelos, cache de contexto, limites por plano |
| Usuário quer pular etapas | Médio | Permitir, mas registrar e rebaixar o grau de confiança da resposta |
| Escopo amplo demais | Médio | MVP só com dados tabulares e 3 casos de uso de referência |

## Decisões em aberto

Estas respostas definem a versão v1 do escopo.

- [ ] Persona: decidido em 25/11/2026 — dois perfis (dono do negócio e técnico), com um modo do consultor para cada.
- [ ] O app será produto comercial (SaaS), ferramenta interna de uma empresa ou projeto pessoal/portfólio?
- [ ] Web primeiro, ou existe necessidade de app mobile desde o início?
- [ ] Os dados podem ir para a nuvem, ou é preciso rodar localmente / on-premise?
- [ ] Qual setor ou tipo de dado usar nos casos de referência (varejo, finanças, saúde, outro)?
- [ ] Quem desenvolve: você sozinho, um time, ou começamos o código juntos aqui?
- [ ] Orçamento e prazo esperados para o MVP.
