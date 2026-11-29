#!/usr/bin/env python3
"""Verifica se o Canvas Vivo está pronto para o plano.

Lê o Canvas no formato de `registrar_diagnostico` (docs/roteiro-consultor.md)
e informa o que falta, item por item. Usa apenas a biblioteca padrão.

Uso: python verificar_canvas.py canvas.json
Sai com código 0 se o Canvas está pronto para o plano e 1 se não está.
"""

import json
import sys

ORIGENS = {"fato_cliente", "hipotese_consultor", "verificado", "pendente"}
MODOS = {"dono_negocio", "tecnico"}

# Itens com {texto/campos..., "origem": ...}
ITENS_COM_ORIGEM = ["contexto", "problema", "decisao", "valor_estimado", "regra_de_parada"]
# Itens que só precisam existir (podem estar incompletos)
ITENS_ESTRUTURADOS = ["hipoteses", "dado_minimo_viavel", "restricoes"]
# Itens que bloqueiam o plano se estiverem pendentes
ESSENCIAIS = {"problema", "decisao"}


def _origem(item):
    if isinstance(item, dict):
        return item.get("origem")
    return None


def verificar(canvas):
    """Devolve (pronto, faltas, avisos)."""
    faltas, avisos = [], []

    if not isinstance(canvas, dict):
        return False, ["O Canvas precisa ser um objeto JSON."], avisos

    modo = canvas.get("modo")
    if modo not in MODOS:
        faltas.append(f"modo não identificado (use {sorted(MODOS)}).")

    for nome in ITENS_COM_ORIGEM:
        item = canvas.get(nome)
        if item is None:
            faltas.append(f"{nome}: ausente.")
            continue
        origem = _origem(item)
        if origem not in ORIGENS:
            faltas.append(f"{nome}: sem origem válida (use {sorted(ORIGENS)}).")
            continue
        if nome in ESSENCIAIS and origem == "pendente":
            faltas.append(f"{nome}: ainda pendente; sem isso não há plano.")
        elif origem == "pendente":
            avisos.append(f"{nome}: pendente (não bloqueia, mas entra nas pendências do plano).")

    problema = canvas.get("problema")
    if _origem(problema) == "hipotese_consultor":
        faltas.append("problema: reformulação ainda não confirmada pelo cliente.")

    decisao = canvas.get("decisao")
    if isinstance(decisao, dict) and _origem(decisao) != "pendente":
        for campo in ("acao", "dono"):
            if not decisao.get(campo):
                faltas.append(f"decisao: falta '{campo}'.")
        if not decisao.get("prazo"):
            avisos.append("decisao: sem prazo definido.")

    for nome in ITENS_ESTRUTURADOS:
        if nome not in canvas:
            faltas.append(f"{nome}: ausente.")

    hipoteses = canvas.get("hipoteses") or []
    if isinstance(hipoteses, list):
        if not hipoteses:
            avisos.append("hipoteses: nenhuma registrada.")
        for i, h in enumerate(hipoteses):
            if _origem(h) not in ORIGENS:
                faltas.append(f"hipoteses[{i}]: sem origem válida.")
    else:
        faltas.append("hipoteses: precisa ser uma lista.")

    dmv = canvas.get("dado_minimo_viavel")
    if isinstance(dmv, dict) and not dmv.get("fontes") and not dmv.get("proxies"):
        avisos.append("dado_minimo_viavel: sem fontes nem proxies; considere o degrau 0 ou a skill radar-proxies.")

    restricoes = canvas.get("restricoes")
    if isinstance(restricoes, dict) and not restricoes.get("lgpd"):
        avisos.append("restricoes: LGPD não verificada.")

    # Modo Técnico: hipóteses do consultor viram perguntas para quem decide
    if modo == "tecnico":
        deduzidos = [n for n in ITENS_COM_ORIGEM if _origem(canvas.get(n)) == "hipotese_consultor"]
        deduzidos += [
            f"hipoteses[{i}]" for i, h in enumerate(hipoteses if isinstance(hipoteses, list) else [])
            if _origem(h) == "hipotese_consultor"
        ]
        if deduzidos and not canvas.get("perguntas_para_quem_decide"):
            avisos.append(
                "modo técnico com itens deduzidos (" + ", ".join(deduzidos)
                + ") e nenhuma pergunta para quem decide."
            )

    return not faltas, faltas, avisos


def main(argv):
    if len(argv) != 2:
        print("Uso: python verificar_canvas.py canvas.json", file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            canvas = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Não foi possível ler o JSON: {exc}", file=sys.stderr)
        return 1

    pronto, faltas, avisos = verificar(canvas)
    for a in avisos:
        print(f"AVISO: {a}")
    for f in faltas:
        print(f"FALTA: {f}")
    if pronto:
        print("Pronto para o plano.")
        return 0
    print(f"Ainda não está pronto: {len(faltas)} item(ns) faltando.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
