# -*- coding: utf-8 -*-
"""Gera o deck da qualificação (formato do tipo Slides): project/deck.json, project/deck.css e
project/slides/<id>.html. Números das macros da quali (via conteudo.py); imagens de assets.json;
roteiro falado nas notas do apresentador.

O visual segue os slides do IBERAMIA: fundo branco, faixa colorida com o título e a página,
uma figura, tabela ou diagrama dominante por slide, frases curtas e legendas pequenas em cinza.
Não usa cartões, rótulos em caixa alta, pílulas nem caixas de destaque; a ênfase é feita com a cor
vinho no próprio texto. O corpo de cada slide fica centrado na altura útil (o título é fixo na faixa).

Uso: python gerar_slides.py
"""
import datetime
import html
import json
import os
import random

from PIL import Image

import conteudo as K
from conteudo import T, RB, RM, WB, WM, PRINCIPAL, PIOR, p_txt

AQUI = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(AQUI, "project")
SLD = os.path.join(PROJ, "slides")
ASSETS = json.load(open(os.path.join(AQUI, "assets.json")))

FAIXA = {"intro": "f-vinho", "fund": "f-vinho", "met": "f-verde", "res": "f-azul", "cons": "f-vinho",
         "crono": "f-vinho", "apend": "f-ardosia"}

VINHO, OCRE, AZUL, AZUL_CLARO = "#B34057", "#C99A4B", "#3F6A9E", "#7C9CC4"

e = lambda s: html.escape(str(s), quote=False)


def img(nome, alt, w=None, h=None, escala=0.5):
    pw, ph = Image.open(os.path.join(AQUI, "figuras", nome)).size
    if w is None and h is None:
        w, h = round(pw * escala), round(ph * escala)
    elif w is not None and h is None:
        h = round(w * ph / pw)
    elif h is not None and w is None:
        w = round(h * pw / ph)
    return (f'<img src="{ASSETS[nome]}" alt="{html.escape(alt)}" '
            f'style="width:{w}px; height:{h}px; object-fit:contain">')


def eq(nome, alt, escala=0.6):
    return img(nome, alt, escala=escala)


MAIN = [s for s in K.SLIDES]
N = len(MAIN)
NUM = {s["id"]: i + 1 for i, s in enumerate(MAIN)}


def cabecalho(sid, titulo, sec, apendice_n=None):
    pag = f"A{apendice_n}" if apendice_n else f"{NUM[sid]} / {N}"
    return (f'<div class="faixa {FAIXA[sec]}"></div>\n'
            f'<h2 class="titulo">{e(titulo)}</h2>\n'
            f'<p class="pag">{e(pag)}</p>\n')


def fonte(txt):
    return f'<p class="fonte">{e(txt)}</p>\n'


def notas(s):
    texto = " ".join(s["fala"]) if "fala" in s else s.get("uso", "")
    assert len(texto) <= 4000, s["id"]
    return f"<aside>{e(texto)}</aside>\n"


def secao(sid, corpo, classe="cont"):
    return f'<section id="{sid}" class="{classe}" data-transition="fade">\n{corpo}</section>\n'


def P(conteudo_html, cls="corpo", estilo=""):
    """Parágrafo; conteudo_html já vem escapado (pode ter <b>, <span>)."""
    st = f' style="{estilo}"' if estilo else ""
    return f'<p class="{cls}"{st}>{conteudo_html}</p>'


def V(txt):
    """Trecho em vinho, dentro de uma frase."""
    return f'<span class="vinho">{txt}</span>'


def lista(itens_html, ordenada=False, cls="lista"):
    tag = "ol" if ordenada else "ul"
    return f'<{tag} class="{cls}">' + "".join(f"<li>{x}</li>" for x in itens_html) + f"</{tag}>"


def itens(textos_html, marcas=None, citacoes=None, cls_txt="item-txt"):
    """Linhas numeradas separadas por fios finos (sem cartões)."""
    out = '<div class="itens">'
    for i, t in enumerate(textos_html):
        m = marcas[i] if marcas else str(i + 1)
        cit = f'<p class="leg">{e(citacoes[i])}</p>' if citacoes and citacoes[i] else ""
        out += ('<hr class="sep">'
                f'<div class="item"><p class="item-num">{e(m)}</p>'
                f'<div class="col g6 f1"><p class="{cls_txt}">{t}</p>{cit}</div></div>')
    return out + '<hr class="sep"></div>'


def tabela(cab, linhas, larguras, cls="tab", destaque=None, cor_col=None):
    """destaque: índice da linha escrita em vinho; cor_col: {coluna: cor} para colorir uma coluna."""
    th = "".join(f'<th style="width:{w}%">{e(x)}</th>' for x, w in zip(cab, larguras))
    corpo = ""
    for i, l in enumerate(linhas):
        cel = ""
        for j, x in enumerate(l):
            cor = VINHO if (destaque is not None and i == destaque) else (cor_col or {}).get(j)
            st = f' style="color:{cor}"' if cor else ""
            cel += f"<td{st}>{e(x)}</td>"
        corpo += f"<tr>{cel}</tr>"
    return f'<table class="{cls}"><tr class="cab">{th}</tr>{corpo}</table>'


def num2(x):
    return f"{x:.2f}".replace(".", ",")


# ------------------------------------------------------------------
# CSS compartilhado
# ------------------------------------------------------------------
CSS = """
:root {
  --tinta: #1E2430; --texto: #363C48; --apagado: #5F6672; --branco: #FFFFFF; --linha: #E4E7EB;
  --vinho: #B34057; --verde: #357A70; --azul: #3F6A9E; --ardosia: #59606B;
  --creme: #FBF3E4; --ocre: #C99A4B; --ocre-texto: #7A5210; --azul-claro: #EDF2F8; --azul-borda: #4D78A6;
}
body { font-family: 'Archivo Narrow', 'Arial Narrow', Arial, sans-serif; color: var(--texto); }
section { background: var(--branco); }
section.cont { padding: 200px 128px 160px; display: flex; flex-direction: column; justify-content: center; gap: 40px; }
.faixa { position: absolute; left: 0; top: 0; width: 1920px; height: 152px; }
.f-vinho { background: var(--vinho); }
.f-verde { background: var(--verde); }
.f-azul { background: var(--azul); }
.f-ardosia { background: var(--ardosia); }
h2.titulo { position: absolute; left: 128px; top: 44px; width: 1480px; font-size: 54px; font-weight: 600;
  line-height: 1.12; letter-spacing: -0.3px; color: var(--branco); }
p.pag { position: absolute; left: 1632px; top: 62px; width: 160px; text-align: right; font-size: 24px;
  color: var(--branco); }
p.fonte { position: absolute; left: 128px; bottom: 64px; width: 1664px; font-size: 26px; line-height: 1.25;
  color: var(--apagado); }
h3 { font-size: 38px; font-weight: 600; line-height: 1.15; color: var(--tinta); }
.lead { font-size: 40px; line-height: 1.25; color: var(--tinta); }
.corpo { font-size: 34px; line-height: 1.38; color: var(--texto); }
.tinta { color: var(--tinta); }
.leg { font-size: 28px; line-height: 1.3; color: var(--apagado); }
.leg2 { font-size: 30px; line-height: 1.3; color: var(--apagado); }
.vinho { color: var(--vinho); }
.verde { color: var(--verde); }
.azul { color: var(--azul); }
.linha { display: flex; gap: 32px; }
.col { display: flex; flex-direction: column; gap: 20px; }
.g6 { gap: 6px; }
.g10 { gap: 10px; }
.g16 { gap: 16px; }
.g24 { gap: 24px; }
.f1 { flex: 1; }
ul.lista, ol.lista { font-size: 34px; line-height: 1.38; color: var(--texto); padding-left: 44px; }
ul.lista li, ol.lista li { margin-bottom: 18px; }
ul.l28 { font-size: 30px; }
hr.sep { border: none; border-top: 2px solid var(--linha); }
.itens { display: flex; flex-direction: column; }
.item { display: flex; align-items: baseline; gap: 28px; padding: 24px 0; }
.item-num { width: 64px; font-size: 36px; font-weight: 600; color: var(--vinho); }
.item-txt { font-size: 36px; line-height: 1.3; color: var(--tinta); }
.ag { display: flex; align-items: baseline; gap: 32px; padding: 28px 0; }
.ag-num { width: 48px; font-size: 40px; font-weight: 700; }
.ag-nome { width: 600px; font-size: 40px; font-weight: 600; color: var(--tinta); }
.ag-desc { flex: 1; font-size: 30px; color: var(--apagado); }
table.tab { width: 100%; font-size: 30px; color: var(--texto); }
table.tab.p24 { font-size: 24px; }
table.tab.p28 { font-size: 28px; }
table.tab.p32 { font-size: 32px; }
table.tab.p34 { font-size: 34px; }
table.tab.p26 { font-size: 26px; }
table.tab.p30 { font-size: 30px; }
tr.cab { background: var(--linha); }
th { font-weight: 600; color: var(--tinta); }
.trilho { width: 980px; height: 88px; background: var(--linha); }
.preench { height: 88px; background: var(--vinho); }
.barra-rot { width: 420px; font-size: 32px; font-weight: 600; color: var(--tinta); }
.barra-val { width: 180px; font-size: 72px; font-weight: 700; line-height: 1; color: var(--vinho); }
.barra-linha { display: flex; align-items: center; gap: 36px; }
.hip { width: 1640px; font-size: 68px; font-weight: 600; line-height: 1.16; color: var(--tinta); }
.veredito { font-size: 96px; font-weight: 700; line-height: 1; color: var(--tinta); }
.obrigado { font-size: 80px; font-weight: 700; line-height: 1; color: var(--tinta); }
.elo { width: 344px; box-sizing: border-box; background: var(--branco); border: 2px solid #C7CBD1; padding: 18px 22px;
  display: flex; flex-direction: column; gap: 6px; }
.divisor { width: 2px; background: var(--linha); }
.passo { font-size: 32px; line-height: 1.3; color: var(--tinta); background: var(--branco);
  border: 2px solid var(--verde); padding: 20px 26px; }
.caixa { position: absolute; box-sizing: border-box; background: var(--branco); padding: 16px 20px;
  display: flex; flex-direction: column; gap: 6px; }
.caixa.cr { border: 2px solid var(--ocre); }
.caixa.az { border: 2px solid var(--azul-borda); }
.cx-t { font-size: 30px; font-weight: 600; line-height: 1.15; color: var(--tinta); }
.cx-s { font-size: 28px; line-height: 1.2; color: var(--apagado); }
.painel { position: absolute; box-sizing: border-box; }
.painel.cr { background: var(--creme); border: 2px solid var(--ocre); }
.painel.az { background: var(--azul-claro); border: 2px solid var(--azul-borda); }
.pn-rot { position: absolute; font-size: 28px; font-weight: 600; }
x-connector { color: var(--tinta); border-width: 3px; }
.eta-linha { display: flex; align-items: center; gap: 24px; }
.eta-rot { width: 430px; font-size: 30px; color: var(--texto); }
.eta-trilho { width: 520px; height: 46px; background: var(--linha); }
.eta-barra { height: 46px; background: var(--verde); }
.eta-val { width: 70px; font-size: 30px; font-weight: 600; color: var(--tinta); }
.mapa { display: grid; grid-template-columns: 110px repeat(3, 150px) 150px; gap: 6px; }
.mp-cab { font-size: 28px; font-weight: 600; color: var(--tinta); text-align: center; }
.mp-rot { font-size: 30px; font-weight: 600; color: var(--tinta); }
.mp-cel { height: 92px; display: flex; align-items: center; justify-content: center; }
.mp-val { font-size: 32px; font-weight: 600; text-align: center; }
.mp-med { font-size: 30px; color: var(--apagado); text-align: center; }
.gantt { display: grid; grid-template-columns: 520px repeat(9, 1fr); row-gap: 30px; align-items: center; }
.g-mes { font-size: 28px; font-weight: 600; color: var(--apagado); text-align: center; }
.g-rot { font-size: 30px; line-height: 1.2; color: var(--tinta); }
.g-barra { height: 44px; background: var(--vinho); border-radius: 4px; }
.seq-val { font-size: 60px; font-weight: 700; line-height: 1.05; color: var(--tinta); }
section.capa { padding: 128px 128px 112px; display: flex; gap: 96px; align-items: center; }
.capa-col { width: 780px; height: 840px; display: flex; flex-direction: column; justify-content: space-between; }
.capa-sigla { font-size: 200px; font-weight: 700; line-height: 0.9; letter-spacing: -4px; color: var(--vinho); }
h1.capa-titulo { font-size: 54px; font-weight: 600; line-height: 1.14; color: var(--tinta); }
.capa-nome { font-size: 40px; font-weight: 600; color: var(--tinta); }
.capa-logos { display: flex; gap: 40px; align-items: center; }
.capa-evento { font-size: 28px; font-weight: 600; color: var(--tinta); }
.capa-fig { flex: 1; display: flex; flex-direction: column; gap: 14px; }
"""


# ------------------------------------------------------------------
# slides
# ------------------------------------------------------------------
def s_capa(s):
    esq = f"""<div class="capa-col">
<div class="col g24">
<p class="capa-sigla">MRQ</p>
<h1 class="capa-titulo">Quantificação por regressão sobre metacaracterísticas da distribuição de escores</h1>
</div>
<div class="col g6">
<p class="capa-nome">Julio Cesar Riveros Cardus</p>
<p class="corpo">Orientador: Prof. Dr. Willian Zalewski</p>
</div>
<p class="leg">Centro de Engenharias e Ciências Exatas, Campus de Foz do Iguaçu<br>Programa de Pós-Graduação em Engenharia Elétrica e Computação (PGEEC)<br>Universidade Estadual do Oeste do Paraná (UNIOESTE)</p>
<div class="capa-logos">{img("logo_unioeste.png", "Logotipo da UNIOESTE", h=72)}{img("logo_pgeec.png", "Logotipo do PGEEC", h=72)}</div>
<p class="capa-evento">Exame de Qualificação de Mestrado · Foz do Iguaçu, Paraná, 2026</p>
</div>
"""
    dir_ = (f'<div class="capa-fig">{img("capa_escores.png", "Histogramas dos escores da classe positiva em três batches, com 20%, 50% e 80% de positivos", w=788)}'
            f'{P("Ilustração com escores simulados: a forma da distribuição dos escores muda com a prevalência do batch.", "leg")}</div>\n')
    return secao("capa", esq + dir_ + notas(s), classe="capa")


def s_roteiro(s):
    itens_ = [("1", "Introdução", "o problema, a pertinência, a hipótese e os objetivos", "vinho"),
              ("2", "Fundamentação teórica", "quantificação, quantificadores de referência e meta-aprendizado", "vinho"),
              ("3", "Materiais e métodos", "o MRQ, as metacaracterísticas e o protocolo experimental", "verde"),
              ("4", "Resultados alcançados", "comparação com as referências, ablação e discussão", "azul"),
              ("5", "Considerações e contribuições", "o que os resultados sustentam e os próximos passos", "vinho"),
              ("6", "Atividades e cronograma", "o caminho até a defesa, em julho de 2027", "vinho")]
    corpo = '<div class="itens">'
    for n, t, d, cor in itens_:
        corpo += (f'<hr class="sep"><div class="ag"><p class="ag-num {cor}">{n}</p>'
                  f'<p class="ag-nome">{e(t)}</p><p class="ag-desc">{e(d)}</p></div>')
    corpo += '<hr class="sep"></div>\n'
    c = cabecalho(s["id"], s["titulo"], "intro") + corpo
    c += fonte("Estrutura do projeto conforme a normativa do Exame de Qualificação do PGEEC.")
    return secao(s["id"], c + notas(s))


def svg_pontos(w=400, h=300, n=56, semente=3):
    rng = random.Random(semente)
    pts = "".join(f'<circle cx="{rng.uniform(16, w - 16):.0f}" cy="{rng.uniform(16, h - 16):.0f}" r="11" fill="#9AA0A8"/>'
                  for _ in range(n))
    return (f'<svg aria-label="Batch de exemplos sem rótulos" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="#FFFFFF" stroke="#C7CBD1" stroke-width="2"/>'
            f'{pts}</svg>')


def s_quantificacao(s):
    seg = [(60, "var(--vinho)", "classe 1: 60%"), (30, "var(--ocre)", "classe 2: 30%"), (10, "var(--azul)", "classe 3: 10%")]
    lb = 9  # px por ponto percentual
    barras = "".join(f'<div style="width:{v * lb}px; height:110px; background:{cor}"></div>' for v, cor, _ in seg)
    legendas = "".join(f'<p class="leg2" style="width:{max(v * lb, 170)}px">{e(t)}</p>' for v, _, t in seg)
    topo = (f'<div class="linha" style="align-items:center; gap:48px">'
            f'<div class="col g10">{svg_pontos()}{P("batch sem rótulos", "leg")}</div>'
            f'<x-connector style="width:140px"></x-connector>'
            f'<div class="col g16">{P("prevalências estimadas", "leg2")}<div class="linha" style="gap:0">{barras}</div>'
            f'<div class="linha" style="gap:0">{legendas}</div></div></div>\n')
    apl = ["Proporção de mensagens positivas sobre um produto em uma rede social",
           "Composição da fauna marinha a partir de imagens",
           "Número de mosquitos transmissores de doenças capturados por uma armadilha"]
    base = (f'<div class="linha" style="gap:80px; align-items:flex-start">'
            f'<div class="col g24" style="width:860px">'
            f'{P("Na classificação, interessa o rótulo de cada exemplo. Na quantificação, interessa a distribuição das classes no batch:")}'
            f'{eq("eq_simplex.png", "Vetor de prevalências estimadas, com valores não negativos que somam um", 0.66)}</div>'
            f'<div class="col g16 f1"><h3>Aplicações citadas na literatura</h3>{lista([e(x) for x in apl], cls="lista l28")}</div>'
            f'</div>\n')
    c = cabecalho(s["id"], s["titulo"], "intro") + topo + base
    c += fonte("González et al. (2017); Esuli et al. (2023); exemplos de Maletzke et al. (2020). Barra ilustrativa.")
    return secao(s["id"], c + notas(s))


def s_cc(s):
    real, cc = round(100 * K.CCX["p"]), K.PCT_CC
    linhas = [("Prevalência real", real), ("Classificar e contar (CC)", cc)]
    barras = "".join(f'<div class="barra-linha"><p class="barra-rot">{e(r)}</p><div class="trilho">'
                     f'<div class="preench" style="width:{round(v * 9.8)}px"></div></div><p class="barra-val">{v}%</p></div>'
                     for r, v in linhas)
    n_ex = f"{K.N_EX:,}".replace(",", ".")
    tpr, esp = round(100 * K.CCX["tpr"]), round(100 * (1 - K.CCX["fpr"]))
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += P(e(f"Um classificador com {tpr}% de sensibilidade e {esp}% de especificidade rotula {n_ex} exemplos, dos quais {K.POS} são positivos.")) + "\n"
    c += (f'<div class="col g24">{barras}'
          f'{P(e(f"Em vermelho, a fração rotulada como positiva: {K.ROT_POS} = {K.VP} verdadeiros positivos + {K.FP} falsos positivos."), "leg")}</div>\n')
    c += eq("eq_cc.png", "Estimativa do CC: TPR vezes p mais FPR vezes um menos p, igual a 0,14", 0.8) + "\n"
    c += (f'<div class="col g16">{P("O classificador é o mesmo e só as proporções das classes mudaram. É a mudança na probabilidade a priori:")}'
          f'{eq("eq_shift.png", "P de y no teste diferente de P de y no treino; P de x dado y igual nos dois", 0.8)}</div>\n')
    c += fonte("Forman (2005, 2008). Exemplo ilustrativo.")
    return secao(s["id"], c + notas(s))


def s_constatacoes(s):
    cs = ["O desempenho de um quantificador muda com o tamanho e a composição dos batches de teste.",
          "Nenhum quantificador supera os demais em todos os datasets.",
          "Nos quantificadores agregativos, o erro depende da distribuição dos escores do classificador e das hipóteses de cada método sobre ela."]
    cit = ["Maletzke et al. (2020)", "Schumacher et al. (2025); González et al. (2024)", "Alexandari et al. (2020); Moreo et al. (2025)"]
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += P("Há métodos que corrigem a contagem, que estimam a prevalência por máxima verossimilhança e que comparam distribuições de escores. Mesmo assim, a literatura mostra três coisas:") + "\n"
    c += itens([e(x) for x in cs], marcas=["(i)", "(ii)", "(iii)"], citacoes=cit) + "\n"
    c += P(f"Em conjunto: além da prevalência, {V('as características de cada batch')} influenciam o resultado da quantificação.", "lead") + "\n"
    c += fonte("Forman (2005); Bella et al. (2010); Saerens et al. (2002); Moreo et al. (2025).")
    return secao(s["id"], c + notas(s))


def s_lacuna(s):
    linhas = [("MLQ (Maletzke et al., 2020)", "tamanho, estatísticas dos atributos e distância do DyS", "recomendar o quantificador mais adequado"),
              ("QuaNet (Esuli et al., 2018)", "probabilidades a posteriori, representações e estimativas de contagem", "estimar a prevalência com uma rede neural recorrente"),
              ("HistNetQ (Pérez-Mon et al., 2024)", "histogramas em um espaço latente", "estimar a prevalência com uma rede neural"),
              ("RQ (Moreo et al., 2023)", "estimativas de um quantificador em vários batches", "ajustar essas estimativas (stacking)"),
              ("MRQ (este trabalho)", "metacaracterísticas explícitas da distribuição dos escores", "estimar a prevalência com um regressor multissaída")]
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += tabela(("Trabalho", "Descreve o batch por", "Usa a descrição para"), linhas, (26, 40, 34), destaque=4) + "\n"
    c += (f'<div class="col g16">'
          f'{P("Nenhum dos trabalhos anteriores estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada batch.", "lead")}'
          f'{P("No trabalho anterior do autor, o SMQ (Riveros et al., 2026), essas metacaracterísticas vinham de escores sintéticos; no MRQ, os batches vêm do próprio conjunto de treinamento.", "leg")}'
          f'</div>\n')
    return secao(s["id"], c + notas(s))


def s_hipotese(s):
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += ('<p class="hip">Sob mudança na probabilidade a priori, a distribuição dos escores de um batch traz '
          f'{V("informação sobre a sua prevalência")} além da que os quantificadores aproveitam.</p>\n')
    elos = [("Batches de treinamento", "prevalência conhecida"), ("Escores out-of-fold", "do classificador base"),
            ("Metacaracterísticas", "da distribuição dos escores"), ("Regressor", "estima a prevalência do batch")]
    cadeia = '<div class="linha" style="align-items:center; gap:0">'
    for i, (t, sub) in enumerate(elos):
        cadeia += f'<div class="elo"><p class="cx-t">{e(t)}</p><p class="cx-s">{e(sub)}</p></div>'
        if i < len(elos) - 1:
            cadeia += '<x-connector style="width:72px"></x-connector>'
    cadeia += "</div>"
    c += (f'<div class="col g24">'
          f'{P("Se for assim, essa informação pode ser extraída por um regressor que aprende, com batches amostrados do conjunto de treinamento, a relação entre metacaracterísticas dessa distribuição e a prevalência de cada batch.", "corpo", "width:1500px; color:var(--apagado)")}'
          f'{cadeia}</div>\n')
    return secao(s["id"], c + notas(s))


def s_objetivos(s):
    esp = ["Formalizar o MRQ: geração dos batches de treinamento a partir do conjunto de treinamento, extração das metacaracterísticas e treinamento do regressor.",
           "Definir conjuntos de metacaracterísticas de batch, dos momentos da distribuição de escores a descritores derivados do algoritmo EM, e comparar regressores.",
           "Comparar o MRQ com quantificadores de referência em datasets binários e multiclasse, com protocolo pareado e testes estatísticos não paramétricos."]
    geral = ("Propor e avaliar o MRQ (Metafeature Regression Quantifier): cada batch é descrito por metacaracterísticas da distribuição dos escores de um classificador, "
             "e um regressor multissaída, treinado com batches amostrados do próprio conjunto de treinamento, estima o vetor de prevalências, em cenários binários e multiclasse.")
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += f'<div class="col g16"><h3>Objetivo geral</h3>{P(e(geral), "corpo tinta")}</div>\n'
    c += f'<div class="col g16"><h3>Objetivos específicos</h3>{lista([e(x) for x in esp], ordenada=True)}</div>\n'
    return secao(s["id"], c + notas(s))


def svg_app(n, w=760, h=200):
    gap = 10
    bw = (w - gap * (n - 1)) / n
    rects = ""
    for i in range(n):
        p = i / (n - 1)
        x = i * (bw + gap)
        hp = p * h
        rects += (f'<rect x="{x:.1f}" y="0" width="{bw:.1f}" height="{h - hp:.1f}" fill="{AZUL_CLARO}"/>'
                  f'<rect x="{x:.1f}" y="{h - hp:.1f}" width="{bw:.1f}" height="{hp:.1f}" fill="{VINHO}"/>')
    return (f'<svg aria-label="{n} grupos de batches de teste, com a proporção de positivos crescendo de 0 a 1" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}">{rects}</svg>')


CORES_CLASSES = [(0xB3, 0x40, 0x57), (0xC9, 0x9A, 0x4B), (0x3F, 0x6A, 0x9E)]  # vinho, ocre, azul (como no slide 3)


def svg_simplex(n=150, semente=5, w=290, h=246, raio=5, traco=3):
    """Vetores sorteados uniformemente no simplex. Cada ponto tem a cor da mistura das três classes,
    pesada pela prevalência; os pontos são puxados levemente para o centro para não tocar as arestas."""
    import numpy as np
    rng = np.random.default_rng(semente)
    P_ = rng.dirichlet([1, 1, 1], n)
    m = 12  # margem do desenho
    A, B, C = (m, h - m), (w - m, h - m), (w / 2, m)
    altura = (h - m) - m
    folga = raio + traco / 2 + 2.5  # distância mínima do centro do ponto até cada aresta
    eps = 3 * folga / altura
    P_ = (1 - eps) * P_ + eps / 3
    assert (P_.min() * altura) >= folga - 1e-9
    pts = ""
    for p in P_:
        x = p[0] * A[0] + p[1] * B[0] + p[2] * C[0]
        y = p[0] * A[1] + p[1] * B[1] + p[2] * C[1]
        rgb = tuple(round(sum(p[k] * CORES_CLASSES[k][i] for k in range(3))) for i in range(3))
        pts += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{raio}" fill="#%02X%02X%02X"/>' % rgb
    return (f'<svg aria-label="Vetores de prevalência de três classes sorteados uniformemente no simplex; a cor de cada ponto mistura as cores das classes conforme as prevalências" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.0f},{C[1]}" fill="#FFFFFF" stroke="#1E2430" stroke-width="{traco}"/>{pts}</svg>')


def simplex_rotulado():
    """Triângulo com o nome de cada classe no vértice correspondente (rótulos em texto, fora do SVG)."""
    w, h, topo = 290, 246, 38
    host = f'<div style="position:relative; width:{w + 60}px; height:{topo + h + 42}px; padding-top:{topo}px; box-sizing:border-box">'
    host += svg_simplex(w=w, h=h)
    host += f'<p class="leg2" style="position:absolute; left:{w / 2 - 60:.0f}px; top:0; width:120px; text-align:center; color:var(--azul)">classe 3</p>'
    host += f'<p class="leg2" style="position:absolute; left:0; top:{topo + h + 4}px; width:120px; color:var(--vinho)">classe 1</p>'
    host += f'<p class="leg2" style="position:absolute; left:{w - 120 + 12}px; top:{topo + h + 4}px; width:120px; text-align:right; color:var(--ocre-texto)">classe 2</p>'
    return host + "</div>"


def s_avaliacao(s):
    n = int(T("NPrevAPP"))
    assert n == 21, n
    app = (f'<div class="col g24" style="width:780px"><h3>APP, no binário</h3>'
           f'{P("A prevalência da classe positiva é fixada em cada ponto de uma grade: 0; 0,05; …; 1.")}'
           f'<div class="col g6">{svg_app(n)}'
           f'<div class="linha" style="justify-content:space-between; width:760px">{P("0", "leg")}{P("0,5", "leg")}{P("1", "leg")}</div>'
           f'{P("Cada barra é um grupo de batches de teste; em vinho, a proporção de positivos.", "leg")}</div></div>')
    upp = (f'<div class="col g24 f1"><h3>UPP, no multiclasse</h3>'
           f'{P("Os vetores de prevalência são sorteados uniformemente no simplex.")}'
           f'<div class="linha" style="align-items:center; gap:24px">{simplex_rotulado()}{P("Cada ponto é um batch. Quanto mais perto de um vértice, maior a prevalência daquela classe.", "leg", "flex:1")}</div></div>')
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += f'<div class="linha" style="gap:96px; align-items:flex-start">{app}{upp}</div>\n'
    c += '<hr class="sep">\n'
    c += (f'<div class="linha" style="align-items:center; gap:56px">'
          f'{eq("eq_ae.png", "Erro absoluto: média sobre as classes da diferença absoluta entre a prevalência estimada e a real", 0.6)}'
          f'{P("Erro absoluto (AE): definido mesmo quando alguma prevalência é 0 ou 1; está entre as medidas mais adequadas na análise axiomática de Sebastiani (2020).", "corpo f1")}</div>\n')
    c += fonte("González et al. (2024); Luth Junior (2026); Sebastiani (2020).")
    return secao(s["id"], c + notas(s))


def s_referencias(s):
    linhas = [("Contagem", "CC, PCC", "contam as classes preditas ou calculam a média dos escores", "Bella et al. (2010)"),
              ("Correção", "ACC, PACC", "corrigem a contagem pelas taxas de acerto do classificador", "Forman (2005, 2008); Bella et al. (2010)"),
              ("Máxima verossimilhança", "EMQ, EMQ-BCTS", "algoritmo EM, sem e com calibração com correção de viés", "Saerens et al. (2002); Alexandari et al. (2020)"),
              ("Correspondência de distribuições", "DyS, KDEy-ML", "ajustam uma mistura das distribuições de escores das classes", "Maletzke et al. (2019); Moreo et al. (2025)"),
              ("Outros", "FM, PWK", "método de Friedman, entre os melhores na comparação de Schumacher et al. (2025); k vizinhos mais próximos ponderados", "Barranquero et al. (2013)")]
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += P("Todos são agregativos: partem dos escores de um classificador e diferem na forma de transformá-los em prevalência.") + "\n"
    c += tabela(("Família", "Métodos", "Como estimam a prevalência", "Referências"), linhas, (21, 15, 40, 24), cls="tab", cor_col={1: "var(--tinta)"}) + "\n"
    return secao(s["id"], c + notas(s))


def s_em(s):
    pts = ["Parte das prevalências de treinamento e alterna o reajuste dos escores e a média, até convergir (Saerens et al., 2002).",
           "É consistente no sentido de Fisher sob mudança na probabilidade a priori (Tasche, 2017).",
           "Supõe escores calibrados; o EMQ-BCTS acrescenta uma calibração com correção de viés (Alexandari et al., 2020)."]
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += eq("eq_em.png", "Atualização do EM: escores reajustados pela razão entre a prevalência estimada e a de treinamento; nova prevalência igual à média dos escores reajustados; início nas prevalências de treinamento", 1.0) + "\n"
    c += lista([e(x) for x in pts]) + "\n"
    c += P(f"A estimativa final do EM é uma das metacaracterísticas do MRQ, {V('nos conjuntos EM1 e SEN')}.", "lead") + "\n"
    return secao(s["id"], c + notas(s))


def s_meta(s):
    linhas = [("Metaexemplo", "um dataset", "um batch de uma parte do treinamento reservada para validação", "um batch amostrado do conjunto de treinamento"),
              ("Metacaracterísticas", "medidas do dataset: simples, estatísticas, de teoria da informação ou de landmarking", "tamanho, estatísticas dos atributos e distância do DyS", "medidas da distribuição dos escores do batch e a estimativa do EM"),
              ("Meta-alvo", "o algoritmo recomendado", "o quantificador mais adequado ao batch", "o vetor de prevalências do batch"),
              ("Metamodelo", "um classificador", "um classificador", "um regressor multissaída")]
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += P("Um metamodelo aprende com a experiência acumulada na aplicação de algoritmos a várias tarefas (Brazdil et al., 2022).") + "\n"
    c += tabela(("Elemento", "Esquema clássico (Gomes et al., 2024)", "MLQ (Maletzke et al., 2020)", "MRQ"), linhas, (17, 27, 27, 29), cls="tab p28", cor_col={3: VINHO}) + "\n"
    c += P("Stacking (Wolpert, 1992): as predições de modelos de nível 0, feitas em exemplos que eles não viram, são a entrada de um modelo de nível 1. "
           "Com a estimativa do EM entre as metacaracterísticas, o MRQ usa a saída de um quantificador como entrada do regressor, como no stacking.") + "\n"
    c += fonte("Brazdil et al. (2022); Rivolli et al. (2022); Gomes et al. (2024); Maletzke et al. (2020); Wolpert (1992).")
    return secao(s["id"], c + notas(s))


def s_mrq(s):
    L = [24, 356, 688, 1020, 1352]
    W, H = 288, 184
    TOP, BOT = 70, 368
    caixa = lambda x, y, t, sub, cl: (f'<div class="caixa {cl}" style="left:{x}px; top:{y}px; width:{W}px; height:{H}px">'
                                      f'<p class="cx-t">{e(t)}</p><p class="cx-s">{e(sub)}</p></div>')
    topo = [("Conjunto de treinamento", "escores out-of-fold (validação cruzada)"),
            ("Batches de treinamento", f"prevalência conhecida, {T('TamLote')} exemplos"),
            ("Metacaracterísticas", "4MF, EM1 ou SEN"),
            ("Regressor multissaída", "RF, ET ou GBR")]
    base = [("Batch de teste", "sem rótulos"), ("Classificador base", "treinado com todo o conjunto"),
            ("Metacaracterísticas", "a mesma descrição"), ("Mesmo regressor", "estimativa bruta"),
            ("Corte e normalização", "prevalências somam 1")]
    yc_t, yc_b = TOP + H // 2, BOT + H // 2
    host = '<div style="position:relative; width:1664px; height:580px">'
    host += '<div class="painel cr" style="left:0; top:0; width:1664px; height:270px"></div>'
    host += '<div class="painel az" style="left:0; top:298px; width:1664px; height:282px"></div>'
    host += '<p class="pn-rot" style="left:24px; top:16px; width:1100px; color:var(--ocre-texto)">Treinamento: batches do próprio conjunto de treinamento</p>'
    host += '<p class="pn-rot" style="left:24px; top:314px; width:1100px; color:var(--azul)">Aplicação a um batch de teste</p>'
    for i, (t, sub) in enumerate(topo):
        host += caixa(L[i], TOP, t, sub, "cr")
    for i, (t, sub) in enumerate(base):
        host += caixa(L[i], BOT, t, sub, "az")
    for i in range(3):
        host += f'<x-connector x1="{L[i] + W}" y1="{yc_t}" x2="{L[i + 1]}" y2="{yc_t}"></x-connector>'
    for i in range(4):
        host += f'<x-connector x1="{L[i] + W}" y1="{yc_b}" x2="{L[i + 1]}" y2="{yc_b}"></x-connector>'
    xm = L[3] + W // 2
    host += f'<x-connector x1="{xm}" y1="{TOP + H}" x2="{xm}" y2="{BOT}"></x-connector>'
    host += f'<p class="cx-s" style="position:absolute; left:{xm + 16}px; top:{BOT - 56}px; width:260px">mesmo regressor</p>'
    host += "</div>"
    c = cabecalho(s["id"], s["titulo"], "met") + host + "\n"
    c += ('<div class="linha" style="align-items:center; gap:32px">' + P("Estimativa final, com corte em [0, 1] e normalização:", "corpo")
          + eq("eq_norm.png", "Equação 7: saída de cada classe cortada entre 0 e 1 e dividida pela soma das saídas cortadas", 0.68) + "</div>\n")
    c += fonte("Fonte: elaboração própria (2026).")
    return secao(s["id"], c + notas(s))


def s_metacaracteristicas(s):
    linhas = [("4MF", "4c", "Média, variância, assimetria e curtose dos escores de cada classe no batch; os mesmos descritores do SMQ."),
              ("EM1", "c + 2", f"Estimativa final do EM; deslocamento médio absoluto em relação às prevalências de treinamento; iterações até convergir, divididas por {T('EMIter')}."),
              ("SEN", "7c + 3", f"Estimativa do EM; diferenças entre ela e as estimativas em cada metade do batch; diferenças com as prevalências de treinamento perturbadas em {T('SensDeltas')}.")]
    c = cabecalho(s["id"], s["titulo"], "met")
    c += tabela(("Conjunto", "Tamanho", "Metacaracterísticas de cada batch"), linhas, (13, 13, 74), cls="tab p32", cor_col={0: "var(--verde)"}) + "\n"
    c += (f'<div class="col g16">'
          f'{P(e(f"Cada conjunto é combinado com três regressores: RF e ET, com {T("NArvores")} árvores e mínimo de {T("MinFolha")} exemplos por folha, e GBR, com {T("NEstGBR")} estágios e um modelo por classe. São 9 configurações, como MRQ-EM1 (GBR)."))}'
          f'{P("c = número de classes. Na implementação avaliada, a perturbação do SEN não teve efeito (slide A5).", "leg")}</div>\n')
    c += fonte("Breiman (2001); Geurts et al. (2006); Friedman (2001).")
    return secao(s["id"], c + notas(s))


def s_protocolo(s):
    linhas = [("Datasets", f"{T('BinBases')}, do repositório UCI (QuaPy); {T('BinNMin')} a {T('BinNMax')} exemplos",
               f"{T('McBases')}: {T('McBasesQuapy')} do QuaPy e {T('McBasesLocais')} externos ({T('McBasesOpenML')} do OpenML); {T('McCMin')} a {T('McCMax')} classes"),
              (f"Batches de teste ({T('TamLote')} exemplos)", f"APP: {T('NPrevAPP')} prevalências × {T('RepPorPontoBin')} = {T('NLotesBin')}", f"UPP: {T('NLotesTesteMc')}"),
              ("Batches de treinamento do MRQ", f"{T('NLotesBin')}, prevalência uniforme em [0, 1]", f"{T('NLotesCalMc')} do UPP, com outra semente"),
              ("Referências", "CC, PCC, ACC, PACC, EMQ, EMQ-BCTS, DyS, KDEy-ML", "CC, PCC, ACC, FM, KDEy-ML, PWK, EMQ, EMQ-BCTS")]
    comum = [f"{T('NRep')} repetições, com partição estratificada {T('PropTreino')}/{T('PropTeste')}",
             f"regressão logística como classificador base, com escores out-of-fold (até {T('KFolds')} partições)",
             "AE médio por dataset, a partir do AE de cada batch de teste",
             "os batches de treinamento usam outro gerador aleatório e não repetem as prevalências do teste"]
    c = cabecalho(s["id"], s["titulo"], "met")
    c += tabela(("", "Binário", "Multiclasse"), linhas, (25, 36, 39)) + "\n"
    c += f'<div class="col g16"><h3>Nos dois cenários</h3>{lista([e(x) for x in comum], cls="lista l28")}</div>\n'
    c += fonte("Moreo et al. (2021); Luth Junior (2026); Vanschoren et al. (2014).")
    return secao(s["id"], c + notas(s))


def s_analise(s):
    passos = ["AE de cada batch de teste", f"AE médio por dataset: média dos batches das {T('NRep')} repetições", "Ranks por dataset (1 = menor AE)",
              "Friedman (Iman-Davenport), Nemenyi (CD) e Wilcoxon-Holm, nível de 0,05"]
    fluxo = '<div class="col" style="width:700px; gap:12px">'
    for i, t in enumerate(passos):
        fluxo += f'<p class="passo">{e(t)}</p>'
        if i < len(passos) - 1:
            fluxo += '<x-connector from="tl" style="width:4px; height:36px; align-self:center"></x-connector>'
    fluxo += "</div>"
    direita = '<div class="col f1" style="gap:28px">'
    direita += f'<div class="col g10"><h3>Comparação principal</h3>{P("8 referências e 2 das 9 configurações do MRQ: a de menor e a de maior rank médio, na média dos dois cenários, para mostrar a distância entre a melhor e a pior escolha.")}</div>'
    direita += f'<div class="col g10"><h3>Ablação</h3>{P("As 9 configurações, comparadas entre si à parte, para não inflar o resultado do MRQ.")}</div>'
    direita += P("O Wilcoxon complementa o Nemenyi porque pós-testes baseados em ranks médios dependem do conjunto comparado (Benavoli et al., 2016).", "leg2")
    direita += "</div>"
    c = cabecalho(s["id"], s["titulo"], "met") + f'<div class="linha" style="gap:80px; align-items:center">{fluxo}{direita}</div>\n'
    c += fonte("Friedman (1937); Iman e Davenport (1980); Demšar (2006); Wilcoxon (1945); Holm (1979).")
    return secao(s["id"], c + notas(s))


def s_res_binario(s):
    r = RB
    dif = r["rank_medio"]["EMQ"] - r["rank_medio"][PRINCIPAL]
    w = WB["EMQ"]
    vd = f"{w['vitorias']} vitórias e {w['derrotas']} derrotas"
    pts = [f"Rank médio {V(T('BinPrincipalRank'))} contra {T('BinMelhorBaseRank')} do EMQ: diferença de {num2(dif)}, menor que a CD ({T('BinCD')}).",
           f"Contra o EMQ, {V(vd)}; Wilcoxon-Holm {e(p_txt(w['p_holm']))}, sem diferença significativa.",
           f"Contra as {T('BinNRef')} referências: {T('BinNRefPiores')} diferenças significativas a favor e {T('BinNRefMelhores')} contra."]
    direita = (f'<div class="col f1" style="gap:28px">{lista(pts)}'
               f'{P(e(f"Friedman: {p_txt(r["p_FF"])}. AE médio: {T("BinPrincipalAE")} contra {T("BinMelhorBaseAE")} do EMQ."), "leg2")}</div>')
    c = cabecalho(s["id"], s["titulo"], "res")
    c += (f'<div class="linha" style="gap:64px; align-items:center">'
          f'{img("cd_binario.png", "Diagrama de diferença crítica no binário: MRQ-EM1 (GBR) com rank 2,67, EMQ 3,20, CD de 2,47", w=1100)}{direita}</div>\n')
    c += fonte(f"Fonte: elaboração própria (2026). {T('BinN')} datasets binários; as barras unem métodos que o teste de Nemenyi não distingue.")
    return secao(s["id"], c + notas(s))


def s_res_multiclasse(s):
    r = RM
    dif = r["rank_medio"]["EMQ"] - r["rank_medio"][PRINCIPAL]
    w = WM["EMQ"]
    pts = [f"Rank médio {V(T('McPrincipalRank'))} contra {T('McMelhorBaseRank')} do EMQ: diferença de {num2(dif)}, menor que a CD ({T('McCD')}).",
           f"AE {V('significativamente menor')} que o das {T('McNRef')} referências (Wilcoxon-Holm); contra o EMQ, {w['vitorias']} vitórias e {w['derrotas']} derrotas, {e(p_txt(w['p_holm']))}.",
           f"Sem os {T('McDedupFora')} datasets quase duplicados: {T('McDedupPrincipalRank')} contra {T('McDedupMelhorBaseRank')} da melhor referência, o {T('McDedupMelhorBase')} (p = {T('McDedupPHolm')})."]
    direita = (f'<div class="col f1" style="gap:28px">{lista(pts)}'
               f'{P(e(f"AE médio: {T("McPrincipalAE")} contra {T("McMelhorBaseAE")} do EMQ, o menor entre todos os métodos."), "leg2")}</div>')
    c = cabecalho(s["id"], s["titulo"], "res")
    c += (f'<div class="linha" style="gap:64px; align-items:center">'
          f'{img("cd_multiclasse.png", "Diagrama de diferença crítica no multiclasse: MRQ-EM1 (GBR) com rank 2,80, EMQ 3,65, CD de 2,14", w=1100)}{direita}</div>\n')
    c += fonte(f"Fonte: elaboração própria (2026). {T('McN')} datasets multiclasse; as barras unem métodos que o teste de Nemenyi não distingue.")
    return secao(s["id"], c + notas(s))


def s_res_ranks(s):
    vb = K.DERIV["ranks"]["binario"]
    c = cabecalho(s["id"], s["titulo"], "res")
    c += img("boxplot_ranks.png", "Boxplots dos ranks por dataset de cada método, no binário e no multiclasse", w=1664) + "\n"
    c += P(f"No binário, o EMQ foi o primeiro colocado em mais datasets ({vb['vezes_primeiro_emq']}, contra {vb['vezes_primeiro_principal']}); "
           f"o MRQ-EM1 (GBR) tem o menor rank médio porque {V('nunca ficou abaixo da quinta posição')}, nos dois cenários.") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Cada caixa resume os datasets; losango: rank médio; linha: mediana.")
    return secao(s["id"], c + notas(s))


def s_res_prevalencia(s):
    pts = [f"Com prevalência até 0,1 ou a partir de 0,9: AE médio {T('BinAEExtProp')} contra {T('BinAEExtBase')} do EMQ, {V(T('BinDifExt'))}.",
           f"Entre 0,3 e 0,7: {T('BinAEMeioProp')} contra {T('BinAEMeioBase')}, {T('BinDifMeio')}.",
           f"O MRQ-EM1 (GBR) erra menos que o EMQ em {T('BinParMin')} (prevalência {T('BinParMinP')}) a {T('BinParMax')} (prevalência {T('BinParMaxP')}) dos datasets; em mais da metade, em {T('BinParAcima')} das {T('BinParNiveis')} prevalências."]
    direita = (f'<div class="col f1" style="gap:24px">{lista(pts, cls="lista l28")}'
               f'{P("São diferenças descritivas: não foi aplicado teste estatístico por faixa de prevalência.", "leg2")}</div>')
    c = cabecalho(s["id"], s["titulo"], "res")
    c += (f'<div class="linha" style="gap:48px; align-items:center">'
          f'{img("prevalencia_pareada.png", "Diferença entre o AE do MRQ-EM1 (GBR) e o do EMQ em cada dataset binário, por prevalência real", w=1180)}{direita}</div>\n')
    c += fonte(f"Fonte: elaboração própria (2026). Binário, {T('BinN')} datasets; abaixo de zero, o MRQ-EM1 (GBR) tem AE menor que o do EMQ.")
    return secao(s["id"], c + notas(s))


def cor_rank(v, vmin=1.0, vmax=9.0):
    """Escala sequencial do vinho (melhor rank) ao quase branco (pior)."""
    t = max(0.0, min(1.0, (v - vmin) / (vmax - vmin)))
    a = (0xB3, 0x40, 0x57)
    b = (0xF7, 0xEC, 0xEE)
    rgb = tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))
    return "#%02X%02X%02X" % rgb, ("#FFFFFF" if t < 0.45 else "#1E2430")


def mapa_ablacao(R, pre, titulo):
    ra = R["rank_ablacao"]
    conj, regs = ("4MF", "EM1", "SEN"), ("RF", "ET", "GBR")
    macro_conj = {"4MF": "Mom", "EM1": "Emq", "SEN": "Sen"}
    macro_reg = {"RF": "Rf", "ET": "Et", "GBR": "Gbr"}
    g = '<div class="mapa">'
    g += '<p class="mp-cab"></p>' + "".join(f'<p class="mp-cab">{r}</p>' for r in regs) + '<p class="mp-cab">média</p>'
    for cj in conj:
        g += f'<p class="mp-rot" style="align-self:center">{cj}</p>'
        for r in regs:
            v = ra[f"MRQ-{cj} ({r})"]
            fundo, letra = cor_rank(v)
            g += f'<div class="mp-cel" style="background:{fundo}"><p class="mp-val" style="color:{letra}">{num2(v)}</p></div>'
        m = sum(ra[f"MRQ-{cj} ({r})"] for r in regs) / 3
        assert num2(m) == T(f"{pre}AblRank{macro_conj[cj]}"), (cj, m)
        g += f'<p class="mp-med" style="align-self:center">{num2(m)}</p>'
    g += '<p class="mp-rot">média</p>'
    for r in regs:
        m = sum(ra[f"MRQ-{cj} ({r})"] for cj in conj) / 3
        assert num2(m) == T(f"{pre}AblRank{macro_reg[r]}"), (r, m)
        g += f'<p class="mp-med">{num2(m)}</p>'
    g += '<p class="mp-med"></p></div>'
    return f'<div class="col g16"><h3>{e(titulo)}</h3>{g}</div>'


def s_res_ablacao(s):
    c = cabecalho(s["id"], s["titulo"], "res")
    c += (f'<div class="linha" style="gap:120px; justify-content:center">'
          f'{mapa_ablacao(RB, "Bin", f"Binário ({T("BinN")} datasets)")}{mapa_ablacao(RM, "Mc", f"Multiclasse ({T("McN")} datasets)")}</div>\n')
    frase = K.limpa(K.MACROS["AblFraseEM"])
    frase = frase[0].upper() + frase[1:]
    fator = K.limpa(K.MACROS["AblFraseFatorCenarios"])
    c += (f'<div class="col g10">{P(e(f"{frase}; {fator}."))}'
          f'{P(e(f"Melhor configuração: no binário, {T("BinAblMelhor")} ({T("BinAblMelhorRank")}; CD = {T("BinAblCD")}); no multiclasse, {T("McAblMelhor")} ({T("McAblMelhorRank")}; CD = {T("McAblCD")}), com a {PRINCIPAL} em terceiro ({T("McAblPrincipalRank")})."), "leg2")}</div>\n')
    c += fonte("Fonte: elaboração própria (2026). Rank médio calculado só entre as nove configurações (1 = menor AE); quanto mais escura a célula, menor o rank.")
    return secao(s["id"], c + notas(s))


def s_res_features(s):
    ae = K.DERIV["features"]["ae_emq"]
    pts = ["A estimativa do EM e a média dos escores crescem quase linearmente com a prevalência.",
           "A variância tem máximo na faixa central: um regressor baseado em árvores aproveita isso; uma correção linear, não.",
           "No dataset difícil, as curvas dos batches de treinamento e de teste se separam."]
    c = cabecalho(s["id"], s["titulo"], "res")
    c += (f'<div class="linha" style="gap:48px; align-items:center">'
          f'{img("features_prevalencia.png", "Média, variância e estimativa do EM em função da prevalência real em três datasets binários", w=1220)}'
          f'<div class="col f1">{lista([e(x) for x in pts])}</div></div>\n')
    vals = "; ".join(f"{ds} {v:.3f}".replace(".", ",") for ds, v in ae.items())
    c += fonte(f"Fonte: elaboração própria (2026). AE do EMQ: {vals}. Linha: mediana nos batches; faixa: percentis 10 a 90.")
    return secao(s["id"], c + notas(s))


def s_res_stacking(s):
    eta = [("estimativa do EM (EM1)", "EtaMedEm"), ("média dos escores (4MF)", "EtaMedMedia"), ("assimetria (4MF)", "EtaMedAssim"),
           ("variância (4MF)", "EtaMedVar"), ("curtose (4MF)", "EtaMedCurt"), ("iterações até convergir (EM1)", "EtaMedIter"),
           ("diferença entre metades (SEN)", "EtaMedSenMetades")]
    linhas = ""
    for rot, mac in eta:
        v = float(T(mac).replace(",", "."))
        linhas += (f'<div class="eta-linha"><p class="eta-rot">{e(rot)}</p><div class="eta-trilho">'
                   f'<div class="eta-barra" style="width:{round(520 * v)}px"></div></div><p class="eta-val">{e(T(mac))}</p></div>')
    esquerda = (f'<div class="col" style="width:1060px; gap:16px">'
                f'{P(f"Fração da variância explicada pela prevalência (mediana nos {T("BinN")} datasets binários)", "leg2")}{linhas}</div>')
    imp = [("4MF", K.MACROS["ImpMomTop"], T("ImpMomTopVal")), ("EM1", K.MACROS["ImpEmqTop"], T("ImpEmqTopVal")),
           ("SEN", K.MACROS["ImpSenTop"], T("ImpSenTopVal"))]
    direita = (f'<div class="col f1" style="gap:16px">{P("Metacaracterística mais importante no RF, por conjunto", "leg2")}'
               + lista([f'{cj}: {e(nome)} <span class="verde"><b>({e(v)})</b></span>' for cj, nome, v in imp]) + '</div>')
    c = cabecalho(s["id"], s["titulo"], "res")
    c += f'<div class="linha" style="gap:72px; align-items:flex-start">{esquerda}{direita}</div>\n'
    c += P(f"Nas configurações com a estimativa do EM, o regressor parte dessa estimativa e a combina com as demais metacaracterísticas, {V('como num stacking no nível do batch')} (Wolpert, 1992; Moreo et al., 2023).", "lead") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Importância por redução de impureza no RF ajustado nos batches de treinamento.")
    return secao(s["id"], c + notas(s))


def s_limitacoes(s):
    esc = ["Só a mudança na probabilidade a priori.", "Um único classificador base, a regressão logística.",
           "Referências diferentes entre os cenários: DyS e PACC só no binário; FM e PWK só no multiclasse, em que o FM teve o pior rank médio, ao contrário do que relatam Schumacher et al. (2025)."]
    val = ["A configuração principal foi escolhida com os mesmos batches de teste: viés de seleção a favor do MRQ.",
           "A perturbação do SEN não teve efeito na implementação avaliada."]
    c = cabecalho(s["id"], s["titulo"], "res")
    c += f'<div class="col g10"><h3>Escopo do protocolo</h3>{itens([e(x) for x in esc], cls_txt="item-txt")}</div>\n'
    c += f'<div class="col g10"><h3>Validade interna</h3>{itens([e(x) for x in val], marcas=["4", "5"], cls_txt="item-txt")}</div>\n'
    c += fonte("Seção 4.5 do texto.")
    return secao(s["id"], c + notas(s))


def s_conclusao_hipotese(s):
    wb, wm = WB["EMQ"], WM["EMQ"]
    b = (f'<div class="col f1" style="gap:20px">{P("Binário", "leg2")}<p class="veredito">Não sustenta</p>'
         f'{P(e(f"AE sem diferença significativa para o do EMQ: {wb["vitorias"]} vitórias e {wb["derrotas"]} derrotas, Wilcoxon-Holm {p_txt(wb["p_holm"])}."))}</div>')
    m = (f'<div class="col f1" style="gap:20px">{P("Multiclasse", "leg2")}<p class="veredito vinho">Sustenta</p>'
         f'{P(e(f"AE significativamente menor que o do EMQ ({p_txt(wm["p_holm"])}), também sem os {T("McDedupFora")} datasets quase duplicados (p = {T("McDedupPHolm")}); o Nemenyi não separa os dois."))}</div>')
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += f'<div class="linha" style="gap:64px">{b}<div class="divisor"></div>{m}</div>\n'
    c += '<hr class="sep">\n'
    c += P("As conclusões estão sujeitas a viés de seleção: a configuração MRQ-EM1 (GBR) foi escolhida com os mesmos batches de teste.", "lead") + "\n"
    return secao(s["id"], c + notas(s))


def s_objetivos_status(s):
    linhas = [("1. Formalizar o MRQ", "concluído: batches, metacaracterísticas e regressor (Seção 3.1)", "—"),
              ("2. Metacaracterísticas e regressores", "três conjuntos × três regressores comparados na ablação", "escolher a configuração só com o treinamento; regressores de outras famílias; SEN corrigido"),
              ("3. Comparação com as referências", "binário e multiclasse, protocolo pareado, Friedman, Nemenyi e Wilcoxon-Holm", "confirmar com novas sementes")]
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += tabela(("Objetivo específico", "Situação", "O que falta"), linhas, (28, 38, 34), cls="tab p34", cor_col={0: "var(--tinta)"}) + "\n"
    return secao(s["id"], c + notas(s))


def s_proximos(s):
    passos = ["Escolher a configuração só com os dados de treinamento e confirmar com novas sementes.",
              "Estudar quais metacaracterísticas e regressores determinam o desempenho, incluindo regressores de outras famílias.",
              "Explicar quando o MRQ reduz ou aumenta o erro: prevalência real, dificuldade do dataset e desajuste entre batches de treinamento e de teste.",
              "Avaliar o SEN com a perturbação aplicada a cada classe separadamente.",
              "Medir o custo computacional e a sensibilidade ao tamanho do batch, ao número de batches de treinamento e ao classificador base."]
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += itens([e(x) for x in passos]) + "\n"
    return secao(s["id"], c + notas(s))


def s_contribuicoes(s):
    cs = ["Um quantificador formulado como regressão no nível do batch sobre metacaracterísticas da distribuição de escores, treinado apenas com batches do conjunto de treinamento e com regressores de uso corrente.",
          "Uma avaliação experimental frente a quantificadores clássicos e recentes, como o EMQ-BCTS, o KDEy-ML e o FM, em cenários binários e multiclasse, com protocolo pareado e testes estatísticos.",
          "Evidências sobre quais metacaracterísticas e regressores determinam o desempenho, incluindo o papel da estimativa do EM e a relação com o número de classes."]
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += itens([e(x) for x in cs]) + "\n"
    c += P("Está prevista a submissão de ao menos um artigo.", "corpo tinta") + "\n"
    return secao(s["id"], c + notas(s))


def s_cronograma(s):
    g = '<div class="gantt">' + "".join(f'<p class="g-mes" style="grid-column:{i + 2}; grid-row:1">{e(m)}</p>' for i, m in enumerate(K.MESES))
    for r, (ativ, v) in enumerate(K.CRONOGRAMA, start=2):
        ini = v.index(1)
        fim = len(v) - 1 - v[::-1].index(1)
        assert all(v[ini:fim + 1]), ativ
        g += (f'<p class="g-rot" style="grid-column:1; grid-row:{r}">{e(ativ)}</p>'
              f'<div class="g-barra" style="grid-column:{ini + 2} / {fim + 3}; grid-row:{r}"></div>')
    g += "</div>"
    c = cabecalho(s["id"], s["titulo"], "crono") + g + "\n"
    c += '<hr class="sep">\n'
    c += P("Defesa até 25/07/2027, prazo do programa.", "corpo tinta") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Tabela 2 do texto.")
    return secao(s["id"], c + notas(s))


def s_final(s):
    pts = ["O MRQ estima a prevalência por regressão no nível do batch, sobre metacaracterísticas da distribuição dos escores, com batches do próprio treinamento.",
           "A estimativa do EM é a metacaracterística que mais pesa: o MRQ funciona como um stacking no nível do batch.",
           "A hipótese se sustenta no multiclasse, mas não no binário; o próximo passo é escolher a configuração só com dados de treinamento."]
    esq = (f'<div class="col" style="width:980px; gap:36px">{itens([e(x) for x in pts])}'
           f'<div class="col g10"><p class="obrigado">Obrigado.</p>{P("Julio Cesar Riveros Cardus · julio.cardus@unioeste.br", "corpo")}</div></div>')
    dir_ = (f'<div class="col f1 g10">{img("capa_escores.png", "Histogramas dos escores da classe positiva em três batches, com 20%, 50% e 80% de positivos", w=560)}'
            f'{P("Escores simulados, como na capa.", "leg")}</div>')
    c = cabecalho(s["id"], s["titulo"], "crono")
    c += f'<div class="linha" style="gap:96px; align-items:center">{esq}{dir_}</div>\n'
    return secao(s["id"], c + notas(s))


# ------------------------------------------------------------------
# apêndice
# ------------------------------------------------------------------
def a_tabela1(a, k):
    ordem = ["CC", "PCC", "ACC", "PACC", "EMQ", "EMQ-BCTS", "DyS", "KDEy-ML", "FM", "PWK", PRINCIPAL, PIOR]
    f4 = lambda d, m: f"{d[m]:.4f}".replace(".", ",") if m in d else "–"
    f2 = lambda d, m: f"{d[m]:.2f}".replace(".", ",") if m in d else "–"
    linhas = [(m, f4(RB["ae_medio"], m), f2(RB["rank_medio"], m), f4(RM["ae_medio"], m), f2(RM["rank_medio"], m)) for m in ordem]
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += tabela(("Método", "Binário: AE médio", "Binário: rank médio", "Multiclasse: AE médio", "Multiclasse: rank médio"), linhas, (28, 18, 18, 18, 18), cls="tab p24", destaque=10) + "\n"
    c += fonte("Fonte: elaboração própria (2026). Rank 1 = menor AE; ranks entre as duas configurações do MRQ e as referências.")
    return secao(a["id"], c + notas(a))


def a_wilcoxon(a, k):
    def tab(W):
        ls = []
        for w in sorted(W.values(), key=lambda x: x["p_holm"]):
            ls.append((w["referencia"], str(w["vitorias"]), str(w["derrotas"]), p_txt(w["p_holm"]).replace("p = ", "").replace("p ", ""), "sim" if w["p_holm"] < 0.05 else "não"))
        return tabela(("Referência", "Vitórias", "Derrotas", "p (Holm)", "Significativo"), ls, (28, 17, 17, 20, 18), cls="tab p26")
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += ('<div class="linha" style="gap:56px">'
          f'<div class="col f1 g16"><h3>Binário</h3>{tab(WB)}</div>'
          f'<div class="col f1 g16"><h3>Multiclasse</h3>{tab(WM)}</div></div>\n')
    c += fonte("Fonte: elaboração própria (2026). Vitórias e derrotas: datasets em que o MRQ-EM1 (GBR) teve AE menor ou maior; correção de Holm para as 8 comparações.")
    return secao(a["id"], c + notas(a))


def a_ablacao(a, k):
    cfgs = sorted(RB["rank_ablacao"], key=lambda m: (m.split("-")[1], m))
    f4 = lambda d, m: f"{d[m]:.4f}".replace(".", ",")
    f2 = lambda d, m: f"{d[m]:.2f}".replace(".", ",")
    linhas = [(m, f4(RB["ae_ablacao"], m), f2(RB["rank_ablacao"], m), f4(RM["ae_ablacao"], m), f2(RM["rank_ablacao"], m)) for m in cfgs]
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += tabela(("Configuração", "Binário: AE médio", "Binário: rank", "Multiclasse: AE médio", "Multiclasse: rank"), linhas, (28, 18, 18, 18, 18), cls="tab p28") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Ranks calculados só entre as nove configurações.")
    return secao(a["id"], c + notas(a))


def a_classes(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += ('<div class="linha" style="gap:48px; align-items:center">'
          + img("texto_rank_por_classes_todos.png", "Rank médio no multiclasse por número mínimo de classes", w=1000)
          + img("texto_dificuldade.png", "Razão entre o AE do MRQ e o do EMQ em função do AE do PCC no dataset", w=616) + "</div>\n")
    c += P(e(K.limpa(K.MACROS["McFraseClassesNulo"]) + "."), "corpo") + "\n"
    c += fonte("Fonte: Figuras 6 e 7 do texto (Apêndice C).")
    return secao(a["id"], c + notas(a))


def a_sen(a, k):
    pr = (0.3, 0.7)
    fator = 1.1
    pert = [x * fator for x in pr]
    soma = sum(pert)
    volta = [x / soma for x in pert]
    f = lambda x: f"{x:g}".replace(".", ",")
    passos = [("Prevalências de treinamento", f"{f(pr[0])} e {f(pr[1])}"),
              ("Perturbação de +10%", f"{f(round(pert[0], 4))} e {f(round(pert[1], 4))}"),
              ("Divididas pela soma", f"{f(round(volta[0], 4))} e {f(round(volta[1], 4))}")]
    seq = '<div class="linha" style="gap:40px; align-items:center">'
    for i, (t, v) in enumerate(passos):
        cor = " vinho" if i == 2 else ""
        sub = f'<p class="leg2">soma {f(round(soma, 4))}</p>' if i == 1 else ""
        seq += f'<div class="col g10">{P(e(t), "leg2")}<p class="seq-val{cor}">{e(v)}</p>{sub}</div>'
        if i < 2:
            seq += '<x-connector style="width:110px"></x-connector>'
    seq += "</div>"
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += P("A perturbação multiplicava as prevalências de treinamento de todas as classes pelo mesmo fator e depois as dividia pela soma, para que voltassem a somar 1:") + "\n"
    c += seq + "\n"
    c += P("O EM perturbado rodou, portanto, com as prevalências originais, e as diferenças por perturbação foram nulas. Para mudar a proporção entre as classes, cada classe teria de ser perturbada separadamente: essa correção está nos próximos passos.") + "\n"
    c += fonte(f"Seção 3.1 e Apêndice D do texto: {T('NFeatNulas')} metacaracterísticas do SEN ficaram nulas em todos os batches.")
    return secao(a["id"], c + notas(a))


def a_desajuste(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += ('<div class="linha" style="gap:56px; align-items:center">'
          + img("texto_features_desajuste.png", "Desajuste entre batches de treinamento e de teste e razão entre o AE do MRQ-EM1 (GBR) e o do EMQ", w=960)
          + '<div class="col f1" style="gap:24px">'
          + P(e(f"Correlação de Spearman entre o desajuste e a razão de AE: {T('DesajRhoRazao')} (p = {T('DesajRhoRazaoP')}), sem significância."))
          + P(e(f"Entre o desajuste e o AE do EMQ: {T('DesajRhoEMQ')} (p < 0,001). Os dois efeitos não podem ser separados com esta análise."))
          + "</div></div>\n")
    c += fonte("Fonte: Figura 11 do texto (Apêndice D). Desajuste: diferença média entre as medianas da estimativa do EM nos batches de treinamento e de teste.")
    return secao(a["id"], c + notas(a))


def a_equacoes(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += f'<div class="col g16"><h3>CC e PCC (Bella et al., 2010)</h3>{eq("eq_ccpcc.png", "CC: fração de exemplos preditos na classe j; PCC: média dos escores da classe j", 1.25)}</div>\n'
    c += '<hr class="sep">\n'
    c += (f'<div class="col g16"><h3>ACC no binário (Forman, 2005; 2008)</h3>{eq("eq_acc.png", "ACC: estimativa do CC menos a taxa de falsos positivos, dividida pela diferença entre as taxas de verdadeiros e de falsos positivos", 1.4)}'
          f'{P("No multiclasse, a correção resolve um sistema linear com a matriz de confusão (Esuli et al., 2023); o PACC aplica a mesma correção ao PCC.", "leg2")}</div>\n')
    return secao(a["id"], c + notas(a))


def a_ambiente(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    itens_ = ["Python, com scikit-learn (Pedregosa et al., 2011), QuaPy (Moreo et al., 2021) e mlquantify (Luth Junior, 2026).",
              K.limpa(K.MACROS["Procedencia"]),
              "Todos os números, tabelas e figuras do texto e destes slides saem de scripts, a partir dos arquivos de resultado.",
              f"No maior dataset multiclasse, o treinamento foi limitado a {T('MaxTreino')} exemplos."]
    c += itens([e(x) for x in itens_]) + "\n"
    return secao(a["id"], c + notas(a))


FUNCOES = {
    "capa": s_capa, "roteiro": s_roteiro, "quantificacao": s_quantificacao, "cc": s_cc, "constatacoes": s_constatacoes,
    "lacuna": s_lacuna, "hipotese": s_hipotese, "objetivos": s_objetivos, "avaliacao": s_avaliacao,
    "referencias": s_referencias, "em": s_em, "meta": s_meta, "mrq": s_mrq,
    "metacaracteristicas": s_metacaracteristicas, "protocolo": s_protocolo, "analise": s_analise,
    "res-binario": s_res_binario, "res-multiclasse": s_res_multiclasse, "res-ranks": s_res_ranks,
    "res-prevalencia": s_res_prevalencia, "res-ablacao": s_res_ablacao, "res-features": s_res_features,
    "res-stacking": s_res_stacking, "limitacoes": s_limitacoes, "conclusao-hipotese": s_conclusao_hipotese,
    "objetivos-status": s_objetivos_status, "proximos": s_proximos, "contribuicoes": s_contribuicoes,
    "cronograma": s_cronograma, "final": s_final,
}
APEND = {"a-tabela1": a_tabela1, "a-wilcoxon": a_wilcoxon, "a-ablacao": a_ablacao, "a-classes": a_classes,
         "a-sen": a_sen, "a-desajuste": a_desajuste, "a-equacoes": a_equacoes, "a-ambiente": a_ambiente}


def main():
    os.makedirs(SLD, exist_ok=True)
    ordem = []
    for s in MAIN:
        txt = FUNCOES[s["id"]](s)
        open(os.path.join(SLD, f"{s['id']}.html"), "w", encoding="utf-8").write(txt)
        ordem.append(s["id"])
    for k, a in enumerate(K.APENDICE, start=1):
        txt = APEND[a["id"]](a, k)
        open(os.path.join(SLD, f"{a['id']}.html"), "w", encoding="utf-8").write(txt)
        ordem.append(a["id"])
    open(os.path.join(PROJ, "deck.css"), "w", encoding="utf-8").write(CSS.strip() + "\n")
    agora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    deck = {
        "v": 5, "createdOnFiles": {"v": 1, "at": agora}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]},
        "title": "Qualificação MRQ", "cover": "capa", "order": ordem,
        "sections": {
            "s0": {"description": "Capa e roteiro da apresentação", "start": "capa"},
            "s1": {"description": "Introdução: o problema, a lacuna, a hipótese e os objetivos", "start": "quantificacao"},
            "s2": {"description": "Fundamentação teórica: avaliação, quantificadores de referência e meta-aprendizado", "start": "avaliacao"},
            "s3": {"description": "Materiais e métodos: o MRQ, as metacaracterísticas e o protocolo", "start": "mrq"},
            "s4": {"description": "Resultados alcançados e discussão", "start": "res-binario"},
            "s5": {"description": "Considerações parciais, próximos passos e contribuições esperadas", "start": "conclusao-hipotese"},
            "s6": {"description": "Cronograma e considerações finais", "start": "cronograma"},
            "s7": {"description": "Apêndice para a arguição", "start": "a-tabela1"},
        },
        "faces": {"archivo-narrow": {"family": "Archivo Narrow",
                                     "href": "https://fonts.googleapis.com/css2?family=Archivo+Narrow:ital,wght@0,400..700;1,400..700&display=swap"}},
        "designSystems": [],
    }
    json.dump(deck, open(os.path.join(PROJ, "deck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(ordem), "slides:", ", ".join(ordem))


if __name__ == "__main__":
    main()
