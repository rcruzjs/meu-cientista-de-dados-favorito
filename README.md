# Meu Cientista de Dados Favorito

Copiloto que conduz o usuário do problema de negócio até uma resposta validada. Primeiro atua como um consultor sênior que entende o problema e propõe o caminho mais simples e barato; só depois vira estatístico, engenheiro de dados ou cientista de dados, quando o problema pede.

## Conceitos principais

- **Consultor** com dois modos: *Dono do negócio* (o consultor assume toda a parte técnica) e *Técnico* (o consultor dirige o método de forma independente).
- **Sócio Revisor**: revisa o consultor nos bastidores; aconselha em propostas de risco baixo e veta em propostas de risco alto.
- **Canvas Vivo**: painel preenchido durante a conversa, com a origem de cada informação (fato do cliente, hipótese, verificado, pendente).
- **Escada de Soluções**: do degrau 0 (sem dados) ao 5 (sistema em produção); sempre o mais baixo que responde com a confiança necessária.
- **Números só do sandbox**: o modelo nunca escreve um número de cabeça; todo resultado vem de código executado.

## Estrutura

```
docs/                      Escopo e roteiros (Markdown)
skills/
  escada-de-solucoes/      Classifica o problema na Escada de Soluções e monta os caminhos Frugal e Robusto
    SKILL.md               Instruções da skill
    referencias/           Critérios de cada degrau e casos resolvidos
    esquema_saida.json     Formato da saída
    scripts/validar_saida.py  Validador da saída (só biblioteca padrão)
  diagnostico-consultor/   Conduz a Etapa 1: modo do usuário, Canvas Vivo, "não sei", devolutiva parcial
    scripts/verificar_canvas.py  Diz se o Canvas está pronto para o plano
  radar-proxies/           Encontra substitutos baratos para dados caros e fecha o Dado Mínimo Viável
    referencias/catalogo.md  Proxies por tipo de dado ideal
testes/                    Os 13 casos de teste do Consultor e do Revisor (ver testes/README.md)
```

## Validar uma saída da skill

```bash
python skills/escada-de-solucoes/scripts/validar_saida.py saida.json
```

## Documentação

- [Escopo](docs/escopo.md): visão, personas, método, Sócio Revisor, arquitetura, skills, roadmap
- [Roteiro do Consultor](docs/roteiro-consultor.md): prompt, fases da conversa, situações difíceis, casos de teste
- [Roteiro do Revisor](docs/roteiro-revisor.md): prompt, rubrica e formato da nota

Os arquivos em `docs/` são cópias versionadas do documento colaborativo "Meu Cientista de Dados Favorito — Escopo v0".
