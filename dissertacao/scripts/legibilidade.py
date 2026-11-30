"""Tamanho das frases e dos parágrafos de um texto LaTeX (guia, seção 4; banca, B12).

Para cada arquivo .tex: nº de frases, média de palavras por frase, frases acima do limite
(padrão: 40 palavras) e parágrafos com mais de 6 frases. Remove comentários, ambientes de
equação, tabela e figura, e troca macros conhecidas pelo texto que produzem; o resto dos
comandos sai, ficando o argumento. É uma contagem aproximada, para achar o que reescrever.

Uso: python legibilidade.py arquivo.tex [mais.tex ...] [--limite 40] [--mostrar 10]
"""
import re
import sys

MACROS = {r"\batches": "batches", r"\batch": "batch", r"\datasets": "datasets",
          r"\dataset": "dataset", r"\Datasets": "Datasets", r"\NomeModelo{}": "MRQ",
          r"\NomeModelo": "MRQ", r"\NomeModeloExtenso": "Metafeature Regression Quantifier"}
AMBIENTES = ("equation", "equation*", "align", "align*", "table", "figure", "tabular", "landscape")
ABREV = ("et al.", "p.", "e.g.", "i.e.", "Fig.", "Tab.", "Eq.", "Prof.", "Dr.", "vs.", "cf.")


def limpar(txt):
    txt = re.sub(r"(?<!\\)%.*", "", txt)
    for amb in AMBIENTES:
        txt = re.sub(r"\\begin\{" + re.escape(amb) + r"\}.*?\\end\{" + re.escape(amb) + r"\}",
                     " ", txt, flags=re.S)
    txt = re.sub(r"\$\$.*?\$\$|\$[^$]*\$", " X ", txt, flags=re.S)
    txt = re.sub(r"\\(?:cite|citeasnoun|ref|label|eqref|autoref)\*?\{[^}]*\}", " R ", txt)
    for k in sorted(MACROS, key=len, reverse=True):
        txt = txt.replace(k, MACROS[k])
    txt = re.sub(r"\\(?:section|subsection|subsubsection|chapter|paragraph)\*?\{[^}]*\}", "\n\n", txt)
    txt = re.sub(r"\\item\b", "\n\n", txt)
    txt = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", txt)
    txt = txt.replace("{", " ").replace("}", " ").replace("~", " ")
    return txt


def frases(par):
    p = par
    for a in ABREV:
        p = p.replace(a, a.replace(".", "§"))
    p = re.sub(r"(\d)\.(\d)", r"\1§\2", p)
    partes = re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ(\"“])", p)
    return [s.replace("§", ".").strip() for s in partes if len(s.split()) >= 3]


def analisar(caminho, limite, mostrar):
    with open(caminho, encoding="utf-8") as f:
        txt = limpar(f.read())
    pars = [re.sub(r"\s+", " ", p).strip() for p in re.split(r"\n\s*\n", txt)]
    pars = [p for p in pars if len(p.split()) >= 8]
    todas, longos_par = [], []
    for p in pars:
        fs = frases(p)
        todas += fs
        if len(fs) > 6:
            longos_par.append((len(fs), p[:90]))
    if not todas:
        return
    tam = [len(s.split()) for s in todas]
    longas = sorted([(t, s) for t, s in zip(tam, todas) if t > limite], reverse=True)
    print(f"\n== {caminho}: {len(todas)} frases, média {sum(tam) / len(tam):.1f} palavras, "
          f"{len(longas)} acima de {limite}, {len(longos_par)} parágrafos com mais de 6 frases")
    for t, s in longas[:mostrar]:
        print(f"   [{t}] {s[:160]}{'...' if len(s) > 160 else ''}")
    for n, p in longos_par[:mostrar]:
        print(f"   parágrafo com {n} frases: {p}...")


def main():
    args = sys.argv[1:]
    limite, mostrar = 40, 10
    if "--limite" in args:
        i = args.index("--limite")
        limite = int(args[i + 1])
        del args[i:i + 2]
    if "--mostrar" in args:
        i = args.index("--mostrar")
        mostrar = int(args[i + 1])
        del args[i:i + 2]
    for a in args:
        analisar(a, limite, mostrar)


if __name__ == "__main__":
    main()
