"""Confere as referências cruzadas de um documento LaTeX (guia, seção 5; banca, B13).

Segue os \\input e \\include a partir do arquivo principal e lista:
  1. referências a rótulos que não existem;
  2. referências do texto principal a rótulos definidos depois de \\appendix
     (na quali, a banca não recebeu os apêndices: a Tabela 5 e os Apêndices B a D
     ficaram como referências para nada);
  3. rótulos de figura e tabela nunca referenciados;
  4. números de tabela, figura, seção, capítulo ou apêndice escritos à mão.
Também lê o .log, se existir, e repete os avisos de referência indefinida.

Uso: python conferir_refs.py caminho/main.tex [--sem-apendices]
  --sem-apendices: trata o documento como se os apêndices não fossem entregues
                   (caso da quali), e toda referência a eles vira erro.
Sai com código 1 se houver erro.
"""
import os
import re
import sys

RE_INPUT = re.compile(r"\\(?:input|include)\{([^}]+)\}")
RE_LABEL = re.compile(r"\\label\{([^}]+)\}")
RE_REF = re.compile(r"\\(?:ref|autoref|eqref|pageref|cref|Cref)\{([^}]+)\}")
RE_APENDICE = re.compile(r"\\(?:appendix|apendices|anexos)(?![a-zA-Z])|\\begin\{apendicesenv\}")
RE_MAO = re.compile(r"\b(Tabela|Figura|Seção|Capítulo|Apêndice|Equação)s?\s+(\d+|[A-H]\b)")


def sem_comentarios(linha):
    return re.sub(r"(?<!\\)%.*", "", linha)


def ler(caminho, base, eventos, visitados, no_apendice):
    if not caminho.endswith(".tex"):
        caminho += ".tex"
    caminho = os.path.normpath(os.path.join(base, caminho)) if not os.path.isabs(caminho) else caminho
    if caminho in visitados or not os.path.exists(caminho):
        return no_apendice
    visitados.add(caminho)
    with open(caminho, encoding="utf-8") as f:
        for i, linha in enumerate(f, 1):
            linha = sem_comentarios(linha)
            if RE_APENDICE.search(linha):
                no_apendice = True
            onde = (os.path.relpath(caminho, base), i)
            for m in RE_LABEL.finditer(linha):
                eventos.append(("label", m.group(1), onde, no_apendice))
            for m in RE_REF.finditer(linha):
                for alvo in m.group(1).split(","):
                    eventos.append(("ref", alvo.strip(), onde, no_apendice))
            for m in RE_MAO.finditer(linha):
                eventos.append(("mao", m.group(0), onde, no_apendice))
            for m in RE_INPUT.finditer(linha):
                no_apendice = ler(m.group(1), base, eventos, visitados, no_apendice)
    return no_apendice


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    principal = os.path.abspath(sys.argv[1])
    sem_ap = "--sem-apendices" in sys.argv
    base = os.path.dirname(principal)
    eventos = []
    ler(os.path.basename(principal), base, eventos, set(), False)
    labels = {}
    for tipo, nome, onde, ap in eventos:
        if tipo == "label":
            labels[nome] = (onde, ap)
    refs = [(n, o, ap) for t, n, o, ap in eventos if t == "ref"]
    erros = avisos = 0

    indef = [(n, o) for n, o, _ in refs if n not in labels]
    print(f"1. Referências a rótulos inexistentes: {len(indef)}")
    for n, (arq, lin) in indef:
        print(f"   ERRO {arq}:{lin} -> {n}")
    erros += len(indef)

    ao_ap = [(n, o) for n, o, ap in refs if n in labels and labels[n][1] and not ap]
    rotulo = "ERRO" if sem_ap else "rever"
    print(f"2. Texto principal citando apêndice: {len(ao_ap)}"
          + (" (apêndices não entregues: cada uma é uma referência perdida)" if sem_ap else
             " (o texto deve se sustentar sem eles)"))
    for n, (arq, lin) in ao_ap:
        print(f"   {rotulo} {arq}:{lin} -> {n} (definido em {labels[n][0][0]}:{labels[n][0][1]})")
    if sem_ap:
        erros += len(ao_ap)
    else:
        avisos += len(ao_ap)

    citados = {n for n, _, _ in refs}
    nunca = [n for n in labels if n not in citados and n.split(":")[0] in ("fig", "tab")]
    print(f"3. Figuras e tabelas nunca citadas: {len(nunca)}")
    for n in nunca:
        print(f"   aviso {labels[n][0][0]}:{labels[n][0][1]} -> {n}")
    avisos += len(nunca)

    mao = [(n, o) for t, n, o, _ in eventos if t == "mao"]
    print(f"4. Números escritos à mão: {len(mao)}")
    for n, (arq, lin) in mao:
        print(f"   ERRO {arq}:{lin} -> \"{n}\" (use \\ref)")
    erros += len(mao)

    log = os.path.splitext(principal)[0] + ".log"
    if os.path.exists(log):
        with open(log, encoding="latin-1") as f:
            ind = [l.strip() for l in f if "undefined" in l and ("Reference" in l or "Citation" in l)]
        print(f"5. Avisos de indefinido no .log: {len(ind)}")
        for l in ind[:20]:
            print(f"   ERRO {l}")
        erros += len(ind)
    print(f"\nTotal: {erros} erros, {avisos} avisos")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
