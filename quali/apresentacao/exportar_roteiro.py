# -*- coding: utf-8 -*-
"""Exporta o roteiro falado, as perguntas e os cartões para roteiro_qualificacao.md.

Uso: python exportar_roteiro.py
"""
import os

import conteudo as K

AQUI = os.path.dirname(os.path.abspath(__file__))


def secs(s):
    return max(20, round(len(" ".join(s["fala"]).split()) / 2 + 4))


def main():
    L = ["# Roteiro da qualificação: MRQ", ""]
    total = sum(secs(s) for s in K.SLIDES)
    L.append(f"{len(K.SLIDES)} slides principais, {K.contar_palavras()} palavras, cerca de {total // 60} min {total % 60:02d} s "
             "em ritmo calmo (cerca de 120 palavras por minuto). A normativa pede de 20 a 30 minutos. "
             "Os números vêm das macros geradas pelos scripts da quali.")
    L.append("")
    L.append("## Roteiro, slide a slide")
    L.append("")
    for i, s in enumerate(K.SLIDES, start=1):
        titulo = "Capa" if s["id"] == "capa" else s["titulo"]
        L.append(f"### {i}. {titulo}  ·  {secs(s)} s")
        L.append("")
        L.append(" ".join(s["fala"]))
        L.append("")
    L.append("## Slides de reserva (para a arguição)")
    L.append("")
    for i, a in enumerate(K.APENDICE, start=1):
        L.append(f"- **A{i}. {a['titulo']}**: {a['uso']}")
    L.append("")
    L.append("## Perguntas prováveis")
    L.append("")
    L.append("Frases-ponte:")
    L.append("")
    for f, d in K.FRASES:
        L.append(f"- *{f}* ({d})")
    L.append("")
    nomes = {"A": "Muito prováveis", "B": "Prováveis", "C": "Difíceis"}
    for n in "ABC":
        L.append(f"### {nomes[n]}")
        L.append("")
        for q in [q for q in K.QA if q["nivel"] == n]:
            L.append(f"**{q['q']}**")
            L.append("")
            L.append(f"> {q['a']}")
            L.append("")
            L.append(f"Nota: {q['nota']}")
            L.append("")
    L.append("## Banca simulada (ordem sugerida)")
    L.append("")
    idq = {q["id"]: q for q in K.QA}
    n = 0
    for bloco, ids in K.BANCA:
        L.append(f"**{bloco}**")
        L.append("")
        for i in ids:
            n += 1
            L.append(f"{n}. {idq[i]['q']}")
        L.append("")
    L.append("## Números para saber de cor")
    L.append("")
    for f, b in K.NUMEROS:
        L.append(f"- **{f}** {b}")
    L.append("")
    L.append("## Conceitos")
    L.append("")
    for f, b in K.CONCEITOS:
        L.append(f"- **{f}** {b}")
    L.append("")
    open(os.path.join(AQUI, "roteiro_qualificacao.md"), "w", encoding="utf-8").write("\n".join(L))
    print("ok", len(L), "linhas")


if __name__ == "__main__":
    main()
