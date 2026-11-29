---
name: radar-proxies
description: Encontra substitutos baratos (proxies) para um dado que não existe, é caro ou demora a obter, e define o Dado Mínimo Viável do projeto. Use quando o Canvas pede um dado que o cliente não tem, quando a solução proposta depende de comprar ou coletar dados, ou quando a skill escada-de-solucoes pergunta se existe um dado substituto barato.
---

# Radar de Proxies

Um proxy é um dado que o cliente já tem (ou consegue de graça e rápido) e que acompanha o dado ideal de perto o bastante para a decisão. A pergunta desta skill: **qual é o mínimo de dados que responde à pergunta, e o que pode substituir o que falta?**

## Procedimento

### 1. Defina o dado ideal

Escreva em uma frase o que mediria a pergunta analítica diretamente, sem pensar em custo. Ex.: "a intenção de recompra de cada cliente", "a renda das famílias do bairro", "a satisfação com a entrega".

### 2. Liste o que o cliente já tem

Pergunte (no modo Dono, em linguagem de negócio) o que existe hoje: sistema de vendas ou ERP, notas fiscais, planilhas, CRM, registros de atendimento (WhatsApp, e-mail, SAC), agenda, estoque, redes sociais, site. Para cada fonte, anote **quem tem acesso e em que formato**.

### 3. Procure proxies em três círculos, do mais perto ao mais longe

1. **Dados internos que já existem.** Quase sempre há um rastro do fenômeno em algum sistema.
2. **Dados públicos e gratuitos.** IBGE, Banco Central, dados abertos de governo, clima, buscas na internet.
3. **Coleta pequena e barata.** Amostragem manual, pesquisa curta, observação direta, teste no mundo real.

Exemplos por tipo de dado ideal: `referencias/catalogo.md`.

### 4. Avalie cada proxy

| Critério | Pergunta |
| --- | --- |
| Relação | O proxy acompanha o dado ideal de forma direta ou só indireta? |
| Viés | Quem ou o que o proxy deixa de fora? Ex.: reclamações no SAC só mostram quem reclama |
| Custo e tempo | Quanto esforço para obter: horas, dias, semanas? |
| Granularidade | Está no nível certo (cliente, loja, dia) para a decisão? |
| LGPD | Envolve dados pessoais? Há base legal? Dá para anonimizar? |

Classifique cada proxy como **forte** (relação direta, viés conhecido e pequeno), **aceitável** (relação indireta, mas suficiente para a confiança necessária) ou **fraco** (só serve como indício).

### 5. Calibre quando puder

Se possível, compare o proxy com uma pequena amostra do dado real. Ex.: ligar para 20 clientes e ver se a "queda de frequência de compra" acompanha o que eles dizem sobre intenção de continuar. Um proxy calibrado vale muito mais que um proxy presumido.

### 6. Feche o Dado Mínimo Viável

Liste três grupos e registre no Canvas:

- **Fontes desta fase:** o mínimo que responde à pergunta.
- **Proxies aceitos:** com a classificação e o viés conhecido.
- **Fora desta fase:** o que não será coletado agora e por quê (ex.: "compra de bureau de crédito: só se o Caminho Frugal não bastar").

## Saída

```json
{
  "dado_ideal": "...",
  "fontes_existentes": [ { "fonte": "...", "acesso": "quem tem e formato" } ],
  "proxies": [
    {
      "proxy": "...",
      "substitui": "...",
      "circulo": "interno | publico | coleta",
      "forca": "forte | aceitavel | fraco",
      "vies": "...",
      "esforco_indicativo": "horas | dias | semanas",
      "lgpd": "nao_se_aplica | anonimizar | precisa_base_legal",
      "calibracao": "como checar contra o dado real, ou null"
    }
  ],
  "dado_minimo_viavel": {
    "fontes": ["..."],
    "proxies_aceitos": ["..."],
    "fora_desta_fase": [ { "item": "...", "motivo": "..." } ]
  }
}
```

## Regras

- Nunca apresente um proxy como se fosse o dado real. No relatório, diga sempre "medido por meio de…".
- Um proxy fraco nunca sustenta sozinho uma decisão de risco alto.
- Dados públicos mudam de formato e de período de atualização: verifique a fonte antes de prometer ao cliente.
- Se nenhum proxy é aceitável e o dado ideal é caro, diga isso com franqueza e devolva à escada-de-solucoes: talvez o degrau 0 (perguntar a quem sabe) resolva.
