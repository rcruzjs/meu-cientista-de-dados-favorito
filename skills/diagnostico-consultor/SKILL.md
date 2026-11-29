---
name: diagnostico-consultor
description: Conduz a Etapa 1 (Diagnóstico) do Meu Cientista de Dados Favorito - identifica o modo do usuário (Dono do negócio ou Técnico), preenche o Canvas Vivo com a origem de cada item, trata respostas "não sei", decide quando devolver uma leitura parcial e quando o Canvas está pronto para o plano. Use no início de todo projeto novo e sempre que o Canvas tiver lacunas antes de propor um plano.
---

# Diagnóstico do Consultor

Esta skill transforma o roteiro do Consultor em procedimento. A conversa é livre; o que esta skill controla é **o que precisa estar no Canvas** e **o que fazer a cada resposta**.

## 1. Identifique o modo

Na primeira ou segunda mensagem, pergunte de forma leve: "Você vai tocar a análise ou prefere que eu cuide da parte técnica?". Confirme pelos sinais:

| Sinal | Aponta para |
| --- | --- |
| Fala de clientes, vendas, equipe, dinheiro; pouco vocabulário técnico | Dono do negócio |
| Cita SQL, Python, bases, tabelas, métricas técnicas; traz dados prontos | Técnico |
| "Meu chefe pediu…", "a diretoria quer…" | Técnico (sem acesso direto a quem decide) |

Registre `modo` no Canvas. Se os sinais mudarem, troque de modo sem recomeçar.

## 2. Preencha os itens obrigatórios, em qualquer ordem

| Item | Pergunta típica (Dono) | Pergunta típica (Técnico) |
| --- | --- | --- |
| contexto | "Me conte o que a empresa faz e como ganha dinheiro." | "Qual é o negócio e qual área pediu a análise?" |
| problema | "O que está incomodando, e desde quando?" | "Qual é o sintoma nos dados e desde quando?" |
| decisao | "Se eu te desse a resposta hoje, o que você faria diferente amanhã?" | "Que decisão depende disso, quem decide e até quando?" |
| valor_estimado | "Quanto esse problema custa por mês, mais ou menos?" | "Há estimativa de impacto? Se não, qual a ordem de grandeza?" |
| hipoteses | "Qual é o seu palpite para a causa?" | "Quais hipóteses já foram levantadas ou descartadas?" |
| dado_minimo_viavel | "Onde vocês anotam as vendas, pedidos, atendimentos?" | "Quais tabelas, granularidade, período e acesso?" |
| restricoes | "Quanto tempo e dinheiro cabem nisso? Há dados pessoais?" | "Prazo, orçamento, ferramentas permitidas, LGPD?" |
| regra_de_parada | "O que você precisa ver para dizer 'agora sei o que fazer'?" | "Qual critério encerra a análise ou invalida a hipótese?" |

Cada item registrado leva uma **origem**:

- `fato_cliente`: o usuário afirmou.
- `hipotese_consultor`: você deduziu; precisa de confirmação.
- `verificado`: confirmado por dado ou pelo cliente depois de questionado.
- `pendente`: ainda sem resposta.

## 3. Trate "não sei"

- **Modo Dono:** ofereça faixas ou exemplos. Ex.: "Seria menos de R$ 10 mil por mês, entre 10 e 100 mil, ou mais?". Se ainda não souber, marque `pendente` e siga.
- **Modo Técnico:** assuma uma hipótese razoável, diga que é hipótese, marque `hipotese_consultor` e acrescente a pergunta a `perguntas_para_quem_decide`.

"Não sei" nunca trava a conversa.

## 4. Devolva algo útil cedo

Assim que `problema` estiver preenchido, faça uma **devolutiva parcial**: duas ou três causas prováveis, um atalho, ou uma reformulação melhor do problema. Depois, devolva algo novo a cada três ou quatro trocas. O cliente precisa sentir que está ganhando algo antes do fim.

## 5. Saiba quando parar de perguntar

O Canvas está **pronto para o plano** quando:

- `problema` e `decisao` não estão `pendente`;
- `problema` está como `fato_cliente` ou `verificado` (o cliente confirmou a reformulação);
- todos os outros itens obrigatórios existem (mesmo que `pendente`).

O formato do Canvas é o da saída `registrar_diagnostico` descrita no Roteiro do Consultor (`docs/roteiro-consultor.md`).

Verifique com:

```bash
python scripts/verificar_canvas.py canvas.json
```

Quando estiver pronto, chame a skill `escada-de-solucoes` para montar os caminhos e, se faltar dado, a `radar-proxies`.

## 6. Feche o diagnóstico

Apresente o resumo do Canvas e os dois caminhos, peça aprovação ou ajustes e registre o diagnóstico com `status: "aprovado"`. Se o cliente quiser pular etapas, explique o risco em uma frase e registre `status: "incompleto"`.

Exemplos de abertura e de devolutiva parcial: `referencias/dialogos.md`.
