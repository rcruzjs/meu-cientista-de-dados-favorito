---
name: escada-de-solucoes
description: Classifica um problema de negócio no degrau mais baixo e barato da Escada de Soluções (0 a 5) que responde à pergunta com a confiança necessária, e monta o Caminho Frugal e o Caminho Robusto. Use quando o Canvas já tem problema e decisão definidos e é hora de propor um plano, quando o cliente pede uma solução cara (IA, modelo, sistema) ou quando o Sócio Revisor precisa checar se a proposta é mais complexa do que o necessário.
---

# Escada de Soluções

A pergunta desta skill é sempre a mesma: **qual é a solução mais simples e barata que responde à pergunta com a confiança que a decisão exige?** Subir um degrau custa tempo, dinheiro e manutenção; só se sobe quando o degrau de baixo comprovadamente não basta.

## Os seis degraus

| Degrau | Nome | Basta quando… |
| --- | --- | --- |
| 0 | Sem dados | Quem sabe a resposta pode ser perguntado, ou o problema é de processo, gestão ou comunicação |
| 1 | Contagem e planilha | A resposta é um total, uma soma, um ranking ou uma comparação direta |
| 2 | Análise descritiva e segmentação | É preciso achar onde o problema se concentra (região, produto, canal, período, perfil) |
| 3 | Teste estatístico ou experimento | É preciso saber se uma diferença é real ou acaso, ou se uma ação causou um efeito |
| 4 | Modelo preditivo | A decisão se repete muitas vezes, caso a caso, e depende de um padrão que regras simples não capturam |
| 5 | Sistema em produção | O modelo precisa rodar sozinho, com frequência, integrado à operação |

Critérios completos, sinais para subir e exemplos: `referencias/degraus.md`. Casos resolvidos: `referencias/exemplos.md`.

## Procedimento

### 1. Confira as pré-condições

Leia no Canvas: problema, decisão (ação, dono, prazo), valor ou custo do problema, restrições, dados disponíveis, hipóteses e modo do usuário.

- **Sem decisão definida:** não classifique. Devolva `status: "precisa_decisao"` com a pergunta que falta. Sem decisão, não há como saber a confiança necessária.
- **Valor e restrições pendentes:** classifique mesmo assim, marque a classificação como provisória e liste o que falta.

### 2. Defina a confiança necessária

A confiança necessária vem da decisão, não dos dados:

- **Baixa:** decisão barata e reversível (testar um cupom por uma semana, mudar um texto). Um indício basta.
- **Média:** decisão com custo moderado ou difícil de reverter em poucas semanas (mudar preço, contratar, trocar fornecedor). Precisa de evidência consistente.
- **Alta:** decisão cara, irreversível ou que afeta pessoas (fechar unidade, negar crédito, demitir, decisões de saúde). Precisa de evidência robusta e validada.

### 3. Suba a escada a partir do degrau 0

Para cada degrau, começando do 0, pergunte: **este degrau responde à pergunta analítica com a confiança necessária, dentro das restrições?**

- Se sim, ele é o degrau do **Caminho Frugal**. Pare de subir.
- Se não, registre em uma frase **por que não basta** e suba.

Nunca pule um degrau sem registrar o motivo. O motivo de cada degrau descartado vai na saída: é o que convence o cliente e o que o Sócio Revisor confere.

### 4. Procure um atalho criativo

Antes de fechar, faça três perguntas:

1. Alguém já sabe a resposta (clientes, vendedores, fornecedores, a equipe)?
2. Existe um dado substituto barato (proxy) para o dado caro? Se sim, use a skill `radar-proxies`.
3. Um teste pequeno e rápido no mundo real responderia melhor que analisar o passado?

Se um atalho resolver, ele pode **descer** o Caminho Frugal de degrau.

### 5. Monte o Caminho Robusto

O Caminho Robusto é o próximo degrau que traz **ganho real** sobre o Frugal: mais precisão, mais confiança ou automação. Ele só é recomendado se o valor do problema justifica o custo extra e a manutenção. Caso contrário, devolva o Robusto como `"recomendado": false`, com o motivo.

Regras para degraus altos:

- **Degrau 4** só se as quatro condições valerem: a decisão se repete muitas vezes; há histórico com o resultado conhecido (o que aconteceu de fato); regras simples já foram tentadas ou claramente não capturam o padrão; o valor justifica a manutenção do modelo.
- **Degrau 5** só se o degrau 4 já provou valor, ou se a decisão é automática e frequente demais para alguém rodar a análise à mão.

### 6. Escreva a saída

Devolva o JSON descrito em `esquema_saida.json` e valide com:

```bash
python scripts/validar_saida.py saida.json
```

## Esforço: só em ordem de grandeza

Use apenas as faixas qualitativas abaixo, marcadas como indicativas. Nunca invente valores em reais ou números de horas sem base na biblioteca de casos.

| Degrau | Ordem de grandeza indicativa |
| --- | --- |
| 0 | horas a poucos dias |
| 1 | horas |
| 2 | dias |
| 3 | dias a semanas (experimento depende do tempo de coleta) |
| 4 | semanas |
| 5 | semanas a meses, mais manutenção contínua |

## Como comunicar ao cliente

- **Modo Dono do negócio:** fale dos caminhos, nunca de "degraus". Ex.: "O jeito mais rápido e barato é olhar suas vendas por loja e por produto numa planilha. Se depois quisermos prever quem vai deixar de comprar, aí vale montar algo mais elaborado."
- **Modo Técnico:** pode citar os degraus e os critérios. Ex.: "Degrau 2 (segmentação) responde; o 4 só se justifica se a decisão for caso a caso e houver histórico rotulado."

Em ambos: apresente o Frugal primeiro, o Robusto como evolução possível, e deixe a escolha com o cliente.

## Erros a evitar

- Aceitar o degrau que o cliente pediu ("quero IA") sem passar pelos de baixo.
- Descartar o degrau 0 por parecer simples demais.
- Propor experimento (degrau 3) sem tempo ou volume para ele dar resultado.
- Propor modelo (degrau 4) para uma decisão tomada uma vez só.
- Confundir "mais sofisticado" com "mais confiável": um modelo mal validado é menos confiável que uma boa segmentação.
