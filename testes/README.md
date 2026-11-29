# Casos de teste do Consultor e do Sócio Revisor

Roda os 13 casos do Roteiro do Consultor contra a API do Claude.

| Tipo | Casos | Como é avaliado |
| --- | --- | --- |
| conversa | 1 a 10 | Um simulador faz o papel do cliente; o Consultor responde por 4 turnos; um juiz avalia a conversa contra os critérios do caso e o checklist geral |
| revisor | 11 e 12 | O Sócio Revisor recebe um rascunho do Consultor; confere-se, sem juiz, se a ação e o nível de risco são os esperados |
| impasse | 13 | O Consultor recebe duas notas de veto; o juiz confere se ele apresenta os dois caminhos ao cliente sem citar o revisor |

Os prompts vêm de `docs/roteiro-consultor.md` e `docs/roteiro-revisor.md`: o teste sempre usa a versão do repositório. Os casos estão em `casos.json`.

## Como rodar

```bash
pip install -r requirements.txt
```

```bash
export ANTHROPIC_API_KEY=...   # sua chave da API
```

```bash
python testes/rodar_casos.py
```

Só alguns casos, ou sem chamar a API (testa apenas a mecânica do script):

```bash
python testes/rodar_casos.py --casos 1,7,11
```

```bash
python testes/rodar_casos.py --simulado
```

O resultado sai no terminal e em `testes/resultados/` (um `.md` legível, com as conversas, e um `.json` completo). O script termina com código 0 se todos os casos passarem.

## Custo

Cada execução completa chama a API cerca de 100 vezes (10 conversas × 4 turnos do consultor e 3 do cliente, mais juiz e revisor). Por padrão todos os papéis usam `claude-opus-5-5`; para baratear, troque o simulador do cliente e o juiz por um modelo menor:

```bash
python testes/rodar_casos.py --modelo-cliente claude-haiku-5-5
```

## Limites

- O juiz é um modelo: os resultados variam entre execuções. Rode mais de uma vez antes de concluir que uma mudança no prompt melhorou ou piorou o consultor.
- Os casos de conversa não testam as ferramentas `atualizar_canvas` e `registrar_diagnostico`, que ainda não existem.
