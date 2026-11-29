# Os degraus em detalhe

Para cada degrau: quando basta, sinais de que não basta (motivos para subir), dados típicos, exemplos e armadilhas.

## Degrau 0 — Sem dados

**Basta quando:**
- Poucas pessoas sabem a resposta e podem ser perguntadas (os 15 maiores clientes, os 5 vendedores).
- O problema é de processo, gestão, comunicação ou incentivo, não de informação.
- Uma observação direta (acompanhar um turno, fazer uma compra-teste) revela a causa.

**Sinais para subir:**
- O universo é grande demais para perguntar a todos e a amostra pode enganar.
- As pessoas têm interesse em responder de um jeito (ex.: vendedores explicando queda de vendas).
- A decisão exige números que conversas não dão.

**Dados típicos:** nenhum; no máximo uma lista de contatos.

**Exemplos:** ligar para os clientes que reduziram compras; perguntar à equipe de entrega onde atrasa; revisar o processo de aprovação de pedidos.

**Armadilha:** ouvir só quem fala mais alto. Defina antes quem será ouvido e por quê.

## Degrau 1 — Contagem e planilha

**Basta quando:**
- A pergunta é "quanto", "quantos", "qual o maior", "subiu ou caiu".
- Uma tabela dinâmica ou um total por categoria responde.

**Sinais para subir:**
- O total esconde diferenças (a média está estável, mas uma região despencou).
- É preciso cruzar várias dimensões ao mesmo tempo.
- O cliente quer saber "por quê", não só "quanto".

**Dados típicos:** uma planilha ou extração simples do sistema.

**Exemplos:** vendas por mês; ranking de produtos; total de reclamações por tipo.

**Armadilha:** comparar períodos sem considerar sazonalidade (dezembro contra novembro).

## Degrau 2 — Análise descritiva e segmentação

**Basta quando:**
- É preciso achar onde o problema se concentra.
- Um corte 80/20 (Pareto), uma análise por coorte ou um RFM (recência, frequência, valor) aponta a ação.
- A decisão é sobre onde agir, não sobre provar causa.

**Sinais para subir:**
- As diferenças entre grupos são pequenas e podem ser acaso.
- A decisão depende de saber se uma ação causou o efeito.
- Há muitas variáveis interagindo e a segmentação manual não dá conta.

**Dados típicos:** base de transações com data, cliente, produto, valor, região; às vezes cadastro.

**Exemplos:** queda de vendas concentrada em um canal; clientes que pararam de comprar após mudar a forma de pagamento; inadimplência por faixa de prazo.

**Armadilha:** correlação tratada como causa. Segmentação mostra onde, não por quê.

## Degrau 3 — Teste estatístico ou experimento

**Basta quando:**
- É preciso saber se uma diferença observada é real ou acaso.
- É preciso medir o efeito de uma ação (campanha, preço, processo).
- Dá para fazer um teste controlado (A/B, piloto em algumas lojas) com tempo e volume suficientes.

**Sinais para subir:**
- A decisão é caso a caso e se repete muitas vezes (aí um modelo pode ajudar).
- O efeito depende de muitas características de cada cliente ou item.

**Dados típicos:** dados do período do teste, grupo de controle, métrica definida antes de começar.

**Exemplos:** a campanha aumentou vendas ou foi sazonalidade? O novo roteiro de cobrança recupera mais? Testar um preço em 2 regiões antes de mudar em todas.

**Armadilhas:** definir a métrica depois de ver o resultado; parar o teste no primeiro resultado bom; grupos de teste e controle diferentes desde o início.

## Degrau 4 — Modelo preditivo

**Só quando as quatro condições valem:**
1. A decisão se repete muitas vezes, caso a caso (cada cliente, cada pedido, cada dia).
2. Há histórico com o resultado conhecido (quem de fato cancelou, quem pagou).
3. Regras simples já foram tentadas ou claramente não capturam o padrão.
4. O valor justifica construir, validar e manter o modelo.

**Sinais para subir:**
- O modelo provou valor e precisa rodar sozinho, com frequência, integrado à operação.

**Dados típicos:** histórico de pelo menos alguns ciclos do fenômeno, com o resultado de cada caso.

**Exemplos:** score de risco de cancelamento por cliente; previsão de demanda por produto e loja; priorização de cobrança.

**Armadilhas:** vazamento de dados (usar informação que só existe depois do resultado); não comparar com uma regra simples; modelo que ninguém sabe usar na operação.

## Degrau 5 — Sistema em produção

**Só quando:**
- O degrau 4 já provou valor em uso real, ou a decisão é automática e frequente demais para alguém rodar a análise à mão.
- Existe quem mantenha: monitorar, retreinar, corrigir.

**Dados típicos:** integração contínua com os sistemas do cliente.

**Exemplos:** score atualizado todo dia no CRM; reposição automática de estoque.

**Armadilhas:** subestimar a manutenção; o modelo envelhece quando o mercado muda e ninguém percebe.
