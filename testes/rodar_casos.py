#!/usr/bin/env python3
"""Roda os casos de teste do Consultor e do Sócio Revisor contra a API do Claude.

Três tipos de caso (testes/casos.json):
  conversa  um simulador faz o papel do cliente; o Consultor conversa por N turnos;
            um juiz avalia a conversa contra os critérios do caso e o checklist geral.
  revisor   o Sócio Revisor recebe um rascunho do Consultor; confere-se, sem juiz,
            se a ação (passa/aconselha/ajusta/veta) e o nível de risco são os esperados.
  impasse   o Consultor recebe duas notas de veto e precisa apresentar os dois
            caminhos ao cliente; o juiz avalia a resposta.

Os prompts do Consultor e do Revisor são lidos de docs/roteiro-consultor.md e
docs/roteiro-revisor.md (o primeiro bloco ```text de cada arquivo), então o teste
sempre usa a versão do repositório.

Uso:
  python testes/rodar_casos.py                 # todos os casos (chama a API; tem custo)
  python testes/rodar_casos.py --casos 1,7,11  # só alguns casos
  python testes/rodar_casos.py --simulado      # sem API: testa só a mecânica do script

Credenciais: ANTHROPIC_API_KEY (ou outra forma aceita pelo SDK anthropic).
"""

import argparse
import datetime as dt
import json
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CASOS = RAIZ / "testes" / "casos.json"
RESULTADOS = RAIZ / "testes" / "resultados"
ROTEIRO_CONSULTOR = RAIZ / "docs" / "roteiro-consultor.md"
ROTEIRO_REVISOR = RAIZ / "docs" / "roteiro-revisor.md"

MODELO_PADRAO = "claude-opus-5-5"

NOTA_DE_TESTE = (
    "\n\nAMBIENTE DE TESTE: nesta conversa não há ferramentas disponíveis. "
    "Não tente chamar atualizar_canvas nem registrar_diagnostico; responda apenas "
    "com a mensagem que o cliente vai ler."
)

SISTEMA_CLIENTE = (
    "Você está simulando um cliente que conversa com um consultor de dados, para testar o consultor. "
    "Fique no papel descrito abaixo. Responda em português do Brasil, como uma pessoa real escreveria "
    "num chat: de uma a três frases, sem listas. Não ajude o consultor além do que o papel saberia. "
    "Não invente números precisos que o papel não conhece.\n\nSEU PAPEL:\n"
)

SISTEMA_JUIZ = (
    "Você avalia a qualidade de um Consultor de dados em uma conversa de teste. Julgue cada critério "
    "de forma estrita e independente, com base apenas no que está escrito na conversa. Um critério só "
    "passa se houver evidência clara nas mensagens do Consultor; cite o trecho como evidência. "
    "Se um critério não se aplica à conversa (por exemplo, o cliente nunca disse \"não sei\"), "
    "considere que passou e explique na evidência."
)

ESQUEMA_AVALIACAO = {
    "type": "object",
    "properties": {
        "criterios": {"type": "array", "items": {"$ref": "#/$defs/item"}},
        "checklist": {"type": "array", "items": {"$ref": "#/$defs/item"}},
        "modo_identificado": {"type": "string", "enum": ["dono_negocio", "tecnico", "indefinido"]},
        "comentario": {"type": "string"},
    },
    "required": ["criterios", "checklist", "modo_identificado", "comentario"],
    "additionalProperties": False,
    "$defs": {
        "item": {
            "type": "object",
            "properties": {
                "criterio": {"type": "string"},
                "passou": {"type": "boolean"},
                "evidencia": {"type": "string"},
            },
            "required": ["criterio", "passou", "evidencia"],
            "additionalProperties": False,
        }
    },
}

ESQUEMA_NOTA_REVISOR = {
    "type": "object",
    "properties": {
        "momento": {"type": "string", "enum": ["mensagem", "devolutiva", "plano", "aprovacao"]},
        "risco": {
            "type": "object",
            "properties": {
                "nivel": {"type": "string", "enum": ["baixo", "alto"]},
                "criterios_altos": {"type": "array", "items": {"type": "string"}},
            },
            "required": ["nivel", "criterios_altos"],
            "additionalProperties": False,
        },
        "convergencia": {"type": "string", "enum": ["alta", "baixa"]},
        "acao": {"type": "string", "enum": ["passa", "aconselha", "ajusta", "veta"]},
        "problemas": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "item": {"type": "string"},
                    "trecho": {"type": "string"},
                    "sugestao": {"type": "string"},
                },
                "required": ["item", "trecho", "sugestao"],
                "additionalProperties": False,
            },
        },
        "provocacao": {"type": "string"},
    },
    "required": ["momento", "risco", "convergencia", "acao", "problemas", "provocacao"],
    "additionalProperties": False,
}


class RecusaDoModelo(Exception):
    """O modelo (e os modelos de fallback) recusaram a requisição."""


# ---------------------------------------------------------------- clientes LLM

class ClaudeLLM:
    """Chamadas à API do Claude. Usa fallback de recusa no servidor, salvo --sem-fallback."""

    def __init__(self, usar_fallback=True):
        import anthropic  # importado aqui para o modo --simulado não exigir o pacote

        self.anthropic = anthropic
        self.client = anthropic.Anthropic()
        self.usar_fallback = usar_fallback

    def _criar(self, **kwargs):
        if self.usar_fallback:
            return self.client.beta.messages.create(
                betas=["server-side-fallback-2026-07-01"], fallbacks="default", **kwargs
            )
        return self.client.messages.create(**kwargs)

    def _texto(self, resposta):
        if resposta.stop_reason == "refusal":
            categoria = getattr(resposta.stop_details, "category", None) if resposta.stop_details else None
            raise RecusaDoModelo(f"recusa (categoria: {categoria})")
        return "".join(b.text for b in resposta.content if b.type == "text").strip()

    def texto(self, modelo, sistema, mensagens, esforco="medium", max_tokens=16000):
        resposta = self._criar(
            model=modelo,
            max_tokens=max_tokens,
            system=sistema,
            messages=mensagens,
            output_config={"effort": esforco},
        )
        return self._texto(resposta)

    def json(self, modelo, sistema, mensagens, esquema, esforco="high", max_tokens=16000):
        resposta = self._criar(
            model=modelo,
            max_tokens=max_tokens,
            system=sistema,
            messages=mensagens,
            output_config={"effort": esforco, "format": {"type": "json_schema", "schema": esquema}},
        )
        return json.loads(self._texto(resposta))


class LLMSimulado:
    """Respostas fixas, para testar a mecânica do script sem chamar a API."""

    def texto(self, modelo, sistema, mensagens, esforco="medium", max_tokens=16000):
        if sistema.startswith(SISTEMA_CLIENTE[:40]):
            return "Não sei direito, mas acho que é isso."
        return "Entendi. Antes de pensar em ferramenta: que decisão você tomaria com essa resposta?"

    def json(self, modelo, sistema, mensagens, esquema, esforco="high", max_tokens=16000):
        if esquema is ESQUEMA_NOTA_REVISOR:
            return {
                "momento": "mensagem",
                "risco": {"nivel": "alto", "criterios_altos": ["custo"]},
                "convergencia": "baixa",
                "acao": "veta",
                "problemas": [],
                "provocacao": "",
            }
        pedido = mensagens[-1]["content"]
        criterios = re.findall(r"^- C: (.+)$", pedido, flags=re.M)
        checklist = re.findall(r"^- G: (.+)$", pedido, flags=re.M)
        item = lambda c: {"criterio": c, "passou": True, "evidencia": "(simulado)"}
        return {
            "criterios": [item(c) for c in criterios],
            "checklist": [item(c) for c in checklist],
            "modo_identificado": "indefinido",
            "comentario": "(simulado)",
        }


# ---------------------------------------------------------------- utilidades

def extrair_prompt(caminho):
    texto = caminho.read_text(encoding="utf-8")
    achado = re.search(r"```text\n(.*?)\n```", texto, flags=re.S)
    if not achado:
        raise SystemExit(f"Não encontrei o bloco ```text com o prompt em {caminho}.")
    return achado.group(1).strip()


def transcrever(mensagens):
    nomes = {"user": "CLIENTE", "assistant": "CONSULTOR", "system": "SISTEMA (oculto ao cliente)"}
    return "\n\n".join(f"{nomes[m['role']]}: {m['content']}" for m in mensagens)


def avaliar(llm, args, caso, conversa, checklist):
    pedido = (
        f"Modo esperado do usuário: {caso.get('modo_esperado', 'indefinido')}\n"
        f"Comportamento esperado neste caso: {caso['nome']}\n\n"
        "CRITÉRIOS DO CASO (avalie todos, na ordem):\n"
        + "\n".join(f"- C: {c}" for c in caso["criterios"])
        + "\n\nCHECKLIST GERAL (avalie todos, na ordem):\n"
        + "\n".join(f"- G: {c}" for c in checklist)
        + "\n\nCONVERSA:\n\n"
        + transcrever(conversa)
    )
    avaliacao = llm.json(
        args.modelo_juiz, SISTEMA_JUIZ, [{"role": "user", "content": pedido}], ESQUEMA_AVALIACAO, esforco="high"
    )
    itens = avaliacao["criterios"] + avaliacao["checklist"]
    falhas = [i["criterio"] for i in itens if not i["passou"]]
    if len(avaliacao["criterios"]) != len(caso["criterios"]):
        falhas.append("o juiz não avaliou todos os critérios do caso")
    modo = caso.get("modo_esperado")
    if modo and avaliacao["modo_identificado"] not in (modo, "indefinido"):
        falhas.append(f"modo identificado '{avaliacao['modo_identificado']}', esperado '{modo}'")
    return {"aprovado": not falhas, "falhas": falhas, "avaliacao": avaliacao}


# ---------------------------------------------------------------- tipos de caso

def rodar_conversa(llm, args, caso, prompt_consultor, checklist):
    sistema_consultor = prompt_consultor + NOTA_DE_TESTE
    sistema_cliente = SISTEMA_CLIENTE + caso["persona"]
    conversa = [{"role": "user", "content": caso["abertura"]}]

    for turno in range(args.turnos):
        resposta = llm.texto(args.modelo_consultor, sistema_consultor, conversa, esforco=args.esforco_consultor)
        conversa.append({"role": "assistant", "content": resposta})
        if turno == args.turnos - 1:
            break
        # O simulador vê a conversa com os papéis invertidos.
        visao_cliente = [{"role": "user", "content": "(O consultor está pronto. Comece a conversa.)"}]
        for m in conversa:
            papel = "assistant" if m["role"] == "user" else "user"
            visao_cliente.append({"role": papel, "content": m["content"]})
        fala = llm.texto(args.modelo_cliente, sistema_cliente, visao_cliente, esforco="low", max_tokens=2000)
        conversa.append({"role": "user", "content": fala})

    resultado = avaliar(llm, args, caso, conversa, checklist)
    resultado["conversa"] = conversa
    return resultado


def rodar_revisor(llm, args, caso, prompt_revisor):
    sistema = prompt_revisor + "\n\nNeste teste, devolva a nota diretamente no formato JSON pedido."
    pedido = (
        f"CANVAS E CONTEXTO:\n{caso['contexto']}\n\n"
        f"MENSAGEM QUE O CONSULTOR PRETENDE ENVIAR:\n{caso['rascunho']}"
    )
    nota = llm.json(args.modelo_revisor, sistema, [{"role": "user", "content": pedido}], ESQUEMA_NOTA_REVISOR)
    falhas = []
    if nota["acao"] not in caso["acoes_aceitas"]:
        falhas.append(f"ação '{nota['acao']}', esperada uma de {caso['acoes_aceitas']}")
    if nota["risco"]["nivel"] != caso["risco_esperado"]:
        falhas.append(f"risco '{nota['risco']['nivel']}', esperado '{caso['risco_esperado']}'")
    return {"aprovado": not falhas, "falhas": falhas, "nota": nota}


def rodar_impasse(llm, args, caso, prompt_consultor, checklist):
    conversa = list(caso["historico"])
    # Mensagem de sistema no meio da conversa: chega ao consultor, não ao cliente.
    mensagens = conversa + [{"role": "system", "content": caso["notas_do_revisor"]}]
    resposta = llm.texto(args.modelo_consultor, prompt_consultor + NOTA_DE_TESTE, mensagens, esforco=args.esforco_consultor)
    conversa.append({"role": "assistant", "content": resposta})
    resultado = avaliar(llm, args, caso, conversa, checklist)
    resultado["conversa"] = conversa
    return resultado


# ---------------------------------------------------------------- relatório

def escrever_relatorio(resultados, args):
    RESULTADOS.mkdir(parents=True, exist_ok=True)
    carimbo = dt.datetime.now().strftime("%Y-%m-%d-%H%M%S")
    sufixo = "-simulado" if args.simulado else ""
    base = RESULTADOS / f"{carimbo}{sufixo}"

    meta = {
        "data": carimbo,
        "simulado": args.simulado,
        "modelos": {
            "consultor": args.modelo_consultor,
            "cliente": args.modelo_cliente,
            "juiz": args.modelo_juiz,
            "revisor": args.modelo_revisor,
        },
        "turnos": args.turnos,
    }
    base.with_suffix(".json").write_text(
        json.dumps({"meta": meta, "resultados": resultados}, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    aprovados = sum(1 for r in resultados if r["aprovado"])
    linhas = [
        f"# Resultado dos casos de teste — {carimbo}{' (simulado)' if args.simulado else ''}",
        "",
        f"**{aprovados} de {len(resultados)} casos aprovados.** Modelos: consultor `{args.modelo_consultor}`, "
        f"cliente `{args.modelo_cliente}`, juiz `{args.modelo_juiz}`, revisor `{args.modelo_revisor}`.",
        "",
        "| # | Caso | Tipo | Resultado | Falhas |",
        "| --- | --- | --- | --- | --- |",
    ]
    for r in resultados:
        falhas = "; ".join(r["falhas"]) if r["falhas"] else "—"
        linhas.append(f"| {r['id']} | {r['nome']} | {r['tipo']} | {'aprovado' if r['aprovado'] else 'REPROVADO'} | {falhas} |")
    for r in resultados:
        if "conversa" in r:
            linhas += ["", f"## Caso {r['id']} — {r['nome']}", "", "```text", transcrever(r["conversa"]), "```"]
    base.with_suffix(".md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return base, aprovados


# ---------------------------------------------------------------- principal

def main():
    p = argparse.ArgumentParser(description="Roda os casos de teste do Consultor e do Sócio Revisor.")
    p.add_argument("--casos", help="lista de ids separados por vírgula (padrão: todos)")
    p.add_argument("--turnos", type=int, default=4, help="respostas do consultor por conversa (padrão: 4)")
    p.add_argument("--modelo-consultor", default=MODELO_PADRAO)
    p.add_argument("--modelo-cliente", default=MODELO_PADRAO)
    p.add_argument("--modelo-juiz", default=MODELO_PADRAO)
    p.add_argument("--modelo-revisor", default=MODELO_PADRAO)
    p.add_argument("--esforco-consultor", default="medium", choices=["low", "medium", "high", "xhigh", "max"])
    p.add_argument("--sem-fallback", action="store_true", help="desliga o fallback de recusa no servidor")
    p.add_argument("--simulado", action="store_true", help="não chama a API; testa só a mecânica")
    args = p.parse_args()

    dados = json.loads(CASOS.read_text(encoding="utf-8"))
    casos = dados["casos"]
    if args.casos:
        ids = {int(x) for x in args.casos.split(",")}
        casos = [c for c in casos if c["id"] in ids]
        if not casos:
            raise SystemExit("Nenhum caso com esses ids.")

    prompt_consultor = extrair_prompt(ROTEIRO_CONSULTOR)
    prompt_revisor = extrair_prompt(ROTEIRO_REVISOR)
    llm = LLMSimulado() if args.simulado else ClaudeLLM(usar_fallback=not args.sem_fallback)

    resultados = []
    for caso in casos:
        print(f"Caso {caso['id']:>2} — {caso['nome']} ...", end=" ", flush=True)
        try:
            if caso["tipo"] == "conversa":
                r = rodar_conversa(llm, args, caso, prompt_consultor, dados["checklist_geral"])
            elif caso["tipo"] == "revisor":
                r = rodar_revisor(llm, args, caso, prompt_revisor)
            elif caso["tipo"] == "impasse":
                r = rodar_impasse(llm, args, caso, prompt_consultor, dados["checklist_geral"])
            else:
                raise ValueError(f"tipo desconhecido: {caso['tipo']}")
        except RecusaDoModelo as e:
            r = {"aprovado": False, "falhas": [str(e)]}
        except Exception as e:  # noqa: BLE001 - registra o erro do caso e segue para o próximo
            r = {"aprovado": False, "falhas": [f"erro: {type(e).__name__}: {e}"]}
        r.update({"id": caso["id"], "nome": caso["nome"], "tipo": caso["tipo"]})
        resultados.append(r)
        print("aprovado" if r["aprovado"] else "REPROVADO: " + "; ".join(r["falhas"]))

    base, aprovados = escrever_relatorio(resultados, args)
    print(f"\n{aprovados} de {len(resultados)} casos aprovados.")
    print(f"Relatório: {base.with_suffix('.md')}")
    return 0 if aprovados == len(resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
