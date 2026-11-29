# Catálogo de proxies

Ideias de substitutos por tipo de dado ideal. São pontos de partida: cada proxy precisa ser avaliado (relação, viés, custo, granularidade, LGPD) para o caso concreto.

## Clientes e demanda

| Dado ideal | Proxies internos | Proxies públicos | Coleta barata |
| --- | --- | --- | --- |
| Intenção de recompra / risco de abandono | Queda de frequência ou de ticket; tempo desde a última compra; logins no app | — | Ligação ou mensagem curta para uma amostra de clientes |
| Satisfação | Reclamações e elogios no SAC/WhatsApp; devoluções; avaliações online | — | Pesquisa de uma pergunta no pós-venda |
| Perfil e renda do cliente | CEP de entrega; meio de pagamento; mix de produtos | Renda e população por região (IBGE) | — |
| Demanda futura | Histórico de vendas com sazonalidade; carteira de pedidos; orçamentos em aberto | Indicadores econômicos (Banco Central, IBGE); clima (INMET); interesse de busca (Google Trends) | Pré-venda ou lista de espera |
| Tamanho do mercado | Participação nas vendas de um fornecedor que atende vários concorrentes | Número de empresas por atividade e região (dados abertos de CNPJ); população (IBGE) | — |

## Operação

| Dado ideal | Proxies internos | Coleta barata |
| --- | --- | --- |
| Atraso real na entrega | Data da nota fiscal × data de confirmação de recebimento; reclamações de atraso | Registro manual de horários por uma semana |
| Produtividade da equipe | Pedidos ou atendimentos por pessoa e turno no sistema | Cronometrar uma amostra de tarefas |
| Ruptura de estoque | Vendas zeradas em dias de movimento normal; pedidos cancelados por falta | Contagem em loja numa amostra de dias |
| Custo por cliente ou produto | Rateio simples por volume de pedidos ou horas | Apontamento de horas por duas semanas |

## Finanças e risco

| Dado ideal | Proxies internos | Proxies públicos |
| --- | --- | --- |
| Risco de crédito do cliente | Histórico de atrasos com a própria empresa; mudança de forma de pagamento; tempo de relacionamento | Situação cadastral e idade da empresa (dados abertos de CNPJ) |
| Efeito da economia nas vendas | — | Inflação, juros, emprego formal (Banco Central, IBGE, CAGED) |

## Marketing

| Dado ideal | Proxies internos | Coleta barata |
| --- | --- | --- |
| Efeito de uma campanha | Vendas no período × período comparável; cupom ou código exclusivo | Perguntar "como nos conheceu?" no caixa |
| Alcance da marca | Visitas ao site; seguidores; buscas pelo nome | Pesquisa rápida com clientes |

## Armadilhas comuns

- **Viés de sobrevivência:** dados de clientes ativos não falam de quem já saiu.
- **Viés de quem fala:** reclamações e avaliações vêm de quem tem motivo para se manifestar.
- **Granularidade errada:** dado público por estado não serve para decisão por bairro.
- **Defasagem:** muitos indicadores públicos saem com meses de atraso.
- **Mudança de definição:** um campo do sistema que mudou de significado no meio do histórico.
