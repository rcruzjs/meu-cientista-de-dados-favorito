#!/usr/bin/env python3
"""Valida a saída da skill escada-de-solucoes.

Confere o formato (esquema_saida.json) e as regras de raciocínio da escada:
nenhum degrau pulado sem motivo, Robusto acima do Frugal, esforço só em ordem
de grandeza. Usa apenas a biblioteca padrão.

Uso: python validar_saida.py saida.json
Sai com código 0 se válido (avisos não reprovam) e 1 se houver erros.
"""

import json
import re
import sys

NIVEIS_CONFIANCA = {"baixa", "media", "alta"}
STATUS = {"classificado", "provisorio", "precisa_decisao"}


def _degrau_valido(valor):
    return isinstance(valor, int) and not isinstance(valor, bool) and 0 <= valor <= 5


def _texto(valor):
    return isinstance(valor, str) and valor.strip() != ""


def validar(saida):
    """Devolve (erros, avisos) para um dicionário de saída."""
    erros, avisos = [], []

    if not isinstance(saida, dict):
        return ["A saída precisa ser um objeto JSON."], avisos

    status = saida.get("status")
    if status not in STATUS:
        return [f"status inválido: {status!r}. Use um de {sorted(STATUS)}."], avisos

    if status == "precisa_decisao":
        if not _texto(saida.get("pergunta_faltante")):
            erros.append("status precisa_decisao exige pergunta_faltante.")
        if "caminho_frugal" in saida or "caminho_robusto" in saida:
            erros.append("Sem decisão definida, não proponha caminhos.")
        return erros, avisos

    if status == "provisorio" and not saida.get("pendencias"):
        erros.append("status provisorio exige a lista de pendencias.")

    confianca = saida.get("confianca_necessaria")
    if confianca not in NIVEIS_CONFIANCA:
        erros.append(f"confianca_necessaria inválida: {confianca!r}.")

    frugal = saida.get("caminho_frugal")
    robusto = saida.get("caminho_robusto")
    avaliados = saida.get("degraus_avaliados")

    if not isinstance(frugal, dict):
        erros.append("Falta caminho_frugal.")
        frugal = {}
    if not isinstance(robusto, dict):
        erros.append("Falta caminho_robusto.")
        robusto = {}
    if not isinstance(avaliados, list) or not avaliados:
        erros.append("Falta degraus_avaliados.")
        avaliados = []

    # Formato de cada degrau avaliado
    por_degrau = {}
    for i, item in enumerate(avaliados):
        if not isinstance(item, dict):
            erros.append(f"degraus_avaliados[{i}] precisa ser um objeto.")
            continue
        d = item.get("degrau")
        if not _degrau_valido(d):
            erros.append(f"degraus_avaliados[{i}]: degrau inválido {d!r}.")
            continue
        if not isinstance(item.get("basta"), bool):
            erros.append(f"Degrau {d}: 'basta' precisa ser true ou false.")
        if not _texto(item.get("motivo")):
            erros.append(f"Degrau {d}: falta o motivo.")
        por_degrau[d] = item

    # Caminho Frugal
    d_frugal = frugal.get("degrau")
    if frugal:
        if not _degrau_valido(d_frugal):
            erros.append(f"caminho_frugal.degrau inválido: {d_frugal!r}.")
            d_frugal = None
        if not frugal.get("passos"):
            erros.append("caminho_frugal precisa de pelo menos um passo.")
        if not _texto(frugal.get("descricao")):
            erros.append("caminho_frugal precisa de descricao.")

    # Nenhum degrau pulado sem motivo
    if d_frugal is not None and por_degrau:
        for d in range(0, d_frugal):
            item = por_degrau.get(d)
            if item is None:
                erros.append(
                    f"Degrau {d} foi pulado: registre por que ele não basta antes de propor o degrau {d_frugal}."
                )
            elif item.get("basta") is True and not _texto(saida.get("atalho_criativo")):
                erros.append(
                    f"Degrau {d} foi marcado como suficiente, mas o Frugal está no degrau {d_frugal}. Use o degrau mais baixo que basta."
                )
        escolhido = por_degrau.get(d_frugal)
        if escolhido is None:
            erros.append(f"O degrau do Caminho Frugal ({d_frugal}) não aparece em degraus_avaliados.")
        elif escolhido.get("basta") is not True:
            erros.append(f"O degrau do Caminho Frugal ({d_frugal}) está marcado como insuficiente.")

    # Caminho Robusto
    if robusto:
        d_robusto = robusto.get("degrau")
        if not _degrau_valido(d_robusto):
            erros.append(f"caminho_robusto.degrau inválido: {d_robusto!r}.")
        elif d_frugal is not None and d_robusto <= d_frugal:
            erros.append("O Caminho Robusto precisa estar acima do Frugal na escada.")
        if not isinstance(robusto.get("recomendado"), bool):
            erros.append("caminho_robusto.recomendado precisa ser true ou false.")
        if not _texto(robusto.get("motivo")):
            erros.append("caminho_robusto precisa de motivo (por que vale ou não vale subir).")

    # Esforço só em ordem de grandeza
    for nome, caminho in (("caminho_frugal", frugal), ("caminho_robusto", robusto)):
        esforco = caminho.get("esforco_indicativo", "")
        if isinstance(esforco, str) and re.search(r"R\$|\d", esforco):
            erros.append(
                f"{nome}.esforco_indicativo tem número ou valor em reais; use só ordem de grandeza (horas, dias, semanas, meses)."
            )

    # Avisos de raciocínio
    if d_frugal is not None and d_frugal >= 4:
        avisos.append("Frugal no degrau 4 ou acima: confira as quatro condições do modelo preditivo.")
    if confianca == "alta" and d_frugal is not None and d_frugal <= 1:
        avisos.append("Confiança alta com Frugal no degrau 0 ou 1: a evidência basta para uma decisão desse peso?")
    if robusto.get("degrau") == 5 and robusto.get("recomendado") is True and d_frugal is not None and d_frugal < 4:
        avisos.append("Robusto no degrau 5 sem passar pelo 4: um sistema em produção antes de provar o modelo?")
    if not _texto(saida.get("ganho_rapido")):
        avisos.append("Sem ganho_rapido: o cliente deveria levar algo para fazer ainda esta semana.")

    return erros, avisos


def main(argv):
    if len(argv) != 2:
        print("Uso: python validar_saida.py saida.json", file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            saida = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Não foi possível ler o JSON: {exc}", file=sys.stderr)
        return 1

    erros, avisos = validar(saida)
    for a in avisos:
        print(f"AVISO: {a}")
    for e in erros:
        print(f"ERRO: {e}")
    if erros:
        print(f"Reprovado: {len(erros)} erro(s).")
        return 1
    print("Válido.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
