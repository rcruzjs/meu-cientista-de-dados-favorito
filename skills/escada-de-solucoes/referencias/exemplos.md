# Casos resolvidos

Três casos completos mostrando o raciocínio degrau a degrau. São ilustrativos: os números dos exemplos são do próprio cliente fictício, não referências de mercado.

## Caso 1 — Distribuidora com 15 clientes grandes (modo Dono do negócio)

**Situação:** vendas caíram no último trimestre. 15 clientes respondem pela maior parte do faturamento.
**Decisão:** onde concentrar a equipe comercial no próximo mês. Dono: o próprio empresário. Reversível.
**Confiança necessária:** baixa.

| Degrau | Basta? | Motivo |
| --- | --- | --- |
| 0 | Sim | Com 15 clientes, ligar para os que reduziram compras responde mais rápido e com mais detalhe que qualquer análise |

**Caminho Frugal (degrau 0):** listar os clientes que reduziram compras (uma consulta simples ao sistema, degrau 1 de apoio) e ligar para cada um com um roteiro de 3 perguntas.
**Caminho Robusto (degrau 2):** segmentar vendas por cliente, produto e mês para achar padrões. Recomendado só se as ligações não explicarem a queda.
**Ganho rápido:** começar as ligações amanhã pelos 3 maiores clientes em queda.

## Caso 2 — E-commerce quer "IA para prever cancelamentos" (modo Técnico)

**Situação:** assinatura mensal, milhares de assinantes, cancelamentos subindo. O analista pede um modelo de churn.
**Decisão:** a quem oferecer desconto de retenção todo mês. Dono: gerente de CRM. Repete-se mensalmente, caso a caso.
**Confiança necessária:** média (desconto tem custo, mas é reversível).

| Degrau | Basta? | Motivo |
| --- | --- | --- |
| 0 | Não | Milhares de assinantes; uma pesquisa de saída ajuda, mas não diz a quem oferecer desconto |
| 1 | Não | O total de cancelamentos não diz quem está em risco |
| 2 | Sim, para começar | Coortes e RFM costumam mostrar grupos de alto risco (ex.: sem login há 30 dias); uma regra simples já direciona o desconto |
| 3 | — | Usado para medir se o desconto funciona (teste A/B), não para escolher quem recebe |
| 4 | Talvez depois | As quatro condições podem valer, mas a regra do degrau 2 precisa ser testada antes, para servir de base de comparação |

**Caminho Frugal (degrau 2 + teste do degrau 3):** regra de risco por segmentação, oferta de desconto ao grupo de risco com grupo de controle, medir retenção.
**Caminho Robusto (degrau 4):** modelo de score de churn, comparado contra a regra. Recomendado se a regra deixar valor relevante na mesa.
**Perguntas para quem decide:** qual o custo do desconto por assinante? Quantos meses um assinante retido costuma ficar?

## Caso 3 — Rede de lojas quer fechar uma filial (risco alto)

**Situação:** uma filial teve prejuízo nos últimos 2 meses. O dono quer saber se deve fechá-la.
**Decisão:** fechar ou não a filial. Irreversível, afeta empregos.
**Confiança necessária:** alta.

| Degrau | Basta? | Motivo |
| --- | --- | --- |
| 0 | Não sozinho | Conversar com o gerente e clientes da filial é essencial, mas não basta para uma decisão irreversível |
| 1 | Não | 2 meses de resultado podem ser sazonais ou pontuais |
| 2 | Sim, combinado com o 0 | Comparar a filial com as outras por pelo menos 12 meses, separando custos fixos, sazonalidade e eventos pontuais |
| 3 | Opcional | Um teste de ação corretiva (mudar mix ou horário por 2 meses) antes de fechar, se o prazo permitir |

**Caminho Frugal (degraus 0 + 2):** conversas e análise de 12 meses ou mais comparando com as outras lojas.
**Caminho Robusto (degrau 3):** piloto de ação corretiva antes da decisão final.
**Observação para o Sócio Revisor:** risco alto. Qualquer proposta de fechar com base só nos 2 meses deve ser vetada.
