# -*- coding: utf-8 -*-
"""Gera o deck da qualificação (formato do tipo Slides): project/deck.json, project/deck.css e
project/slides/<id>.html. Números das macros da quali (via conteudo.py); imagens de assets.json;
roteiro falado nas notas do apresentador.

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

e = lambda s: html.escape(s, quote=False)


def img(nome, alt, w=None, h=None, escala=0.5, extra=""):
    pw, ph = Image.open(os.path.join(AQUI, "figuras", nome)).size
    if w is None and h is None:
        w, h = round(pw * escala), round(ph * escala)
    elif w is not None and h is None:
        h = round(w * ph / pw)
    elif h is not None and w is None:
        w = round(h * pw / ph)
    return (f'<img src="{ASSETS[nome]}" alt="{html.escape(alt)}" '
            f'style="width:{w}px; height:{h}px; object-fit:contain;{extra}">')


def eq(nome, alt, escala=0.6):
    return img(nome, alt, escala=escala)


MAIN = [s for s in K.SLIDES]
N = len(MAIN)
NUM = {s["id"]: i + 1 for i, s in enumerate(MAIN)}


def cabecalho(sid, titulo, sec, apendice_n=None):
    label, _ = K.SECOES[sec]
    pag = f"Apêndice · A{apendice_n}" if apendice_n else f"{label} · {NUM[sid]} / {N}"
    return (f'<div class="faixa {FAIXA[sec]}"></div>\n'
            f'<h2 class="titulo">{e(titulo)}</h2>\n'
            f'<p class="pag">{e(pag)}</p>\n')


def fonte(txt):
    return f'<p class="fonte">{e(txt)}</p>\n'


def notas(s):
    texto = " ".join(s["fala"]) if "fala" in s else s.get("uso", "")
    assert len(texto) <= 4000, s["id"]
    return f"<aside>{e(texto)}</aside>\n"


def secao(sid, corpo, classe="cont", transicao="fade"):
    return f'<section id="{sid}" class="{classe}" data-transition="{transicao}">\n{corpo}</section>\n'


def cartao(conteudo_html, cls="", f1=False):
    return f'<div class="cartao {cls}{" f1" if f1 else ""}">{conteudo_html}</div>'


def p(txt, cls="corpo"):
    return f'<p class="{cls}">{e(txt)}</p>'


# ------------------------------------------------------------------
# CSS compartilhado
# ------------------------------------------------------------------
CSS = """
:root {
  --tinta: #1E2430; --texto: #363C48; --apagado: #5F6672; --papel: #FCFCFA; --branco: #FFFFFF; --linha: #E4E7EB;
  --vinho: #B34057; --verde: #357A70; --azul: #3F6A9E; --ardosia: #59606B;
  --vinho-claro: #F7E9EC; --verde-claro: #E6F0EE; --azul-claro: #EDF2F8; --creme: #FBF3E4;
  --ocre: #C99A4B; --ocre-texto: #7A5210; --azul-borda: #4D78A6; --claro: #FCFCFA;
}
body { font-family: 'Archivo Narrow', 'Arial Narrow', Arial, sans-serif; color: var(--texto); }
section { background: var(--papel); }
section.cont { padding: 208px 128px 160px; display: flex; flex-direction: column; gap: 28px; }
.faixa { position: absolute; left: 0; top: 0; width: 1920px; height: 152px; }
.f-vinho { background: var(--vinho); }
.f-verde { background: var(--verde); }
.f-azul { background: var(--azul); }
.f-ardosia { background: var(--ardosia); }
h2.titulo { position: absolute; left: 128px; top: 44px; width: 1400px; font-size: 54px; font-weight: 600;
  line-height: 1.12; letter-spacing: -0.3px; color: var(--claro); }
p.pag { position: absolute; left: 1492px; top: 66px; width: 300px; text-align: right; font-size: 24px;
  color: var(--claro); }
p.fonte { position: absolute; left: 128px; bottom: 64px; width: 1664px; font-size: 24px; line-height: 1.25;
  color: var(--apagado); }
h3 { font-size: 40px; font-weight: 600; line-height: 1.15; color: var(--tinta); }
.corpo { font-size: 30px; line-height: 1.38; color: var(--texto); }
.peq { font-size: 24px; line-height: 1.32; color: var(--apagado); }
.rot { font-size: 24px; font-weight: 600; letter-spacing: 2px; text-transform: uppercase; color: var(--apagado); }
.grande { font-size: 96px; font-weight: 700; line-height: 1; color: var(--vinho); }
.medio { font-size: 54px; font-weight: 700; line-height: 1.05; color: var(--tinta); }
.vinho { color: var(--vinho); }
.verde { color: var(--verde); }
.azul { color: var(--azul); }
.linha { display: flex; gap: 32px; }
.col { display: flex; flex-direction: column; gap: 20px; }
.cartao { display: flex; flex-direction: column; gap: 14px; background: var(--branco);
  border: 2px solid var(--linha); padding: 28px 32px; }
.cartao.creme { background: var(--creme); border-color: var(--ocre); }
.cartao.azul-c { background: var(--azul-claro); border-color: var(--azul-borda); }
.cartao.vinho-c { background: var(--vinho-claro); border-color: var(--vinho); }
.cartao.verde-c { background: var(--verde-claro); border-color: var(--verde); }
.f1 { flex: 1; }
.grade3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
.num-sec { font-size: 54px; font-weight: 700; line-height: 1; }
table.tab { width: 100%; font-size: 26px; color: var(--texto); }
table.tab.p24 { font-size: 24px; }
table.tab.p30 { font-size: 30px; }
tr.cab { background: var(--linha); }
tr.dest { background: var(--vinho-claro); }
th { font-weight: 600; color: var(--tinta); }
.pilula { font-size: 24px; background: var(--linha); color: var(--tinta); padding: 8px 18px; border-radius: 6px; }
.pilulas { display: flex; flex-wrap: wrap; gap: 12px; }
.trilho { width: 1000px; height: 48px; background: var(--linha); }
.preench { height: 48px; background: var(--vinho); }
.barra-rot { width: 380px; font-size: 30px; font-weight: 600; color: var(--tinta); }
.barra-val { font-size: 54px; font-weight: 700; color: var(--vinho); width: 160px; }
.barra-linha { display: flex; align-items: center; gap: 32px; }
.passo { font-size: 28px; line-height: 1.3; color: var(--tinta); background: var(--branco);
  border: 2px solid var(--verde); padding: 18px 24px; }
.caixa { position: absolute; box-sizing: border-box; background: var(--branco); padding: 14px 18px;
  display: flex; flex-direction: column; gap: 4px; }
.caixa.cr { border: 2px solid var(--ocre); }
.caixa.az { border: 2px solid var(--azul-borda); }
.cx-t { font-size: 26px; font-weight: 600; line-height: 1.15; color: var(--tinta); }
.cx-s { font-size: 24px; line-height: 1.2; color: var(--apagado); }
.painel { position: absolute; box-sizing: border-box; }
.painel.cr { background: var(--creme); border: 2px solid var(--ocre); }
.painel.az { background: var(--azul-claro); border: 2px solid var(--azul-borda); }
.pn-rot { position: absolute; font-size: 24px; font-weight: 600; }
x-connector { color: var(--tinta); border-width: 3px; }
.eta-linha { display: flex; align-items: center; gap: 20px; }
.eta-rot { width: 420px; font-size: 26px; color: var(--texto); }
.eta-trilho { width: 560px; height: 28px; background: var(--linha); }
.eta-barra { height: 28px; background: var(--verde); }
.eta-val { width: 80px; font-size: 26px; font-weight: 600; color: var(--tinta); }
.gantt { display: grid; grid-template-columns: 560px repeat(9, 1fr); row-gap: 18px; align-items: center; }
.g-mes { font-size: 24px; font-weight: 600; color: var(--apagado); text-align: center; }
.g-rot { font-size: 26px; color: var(--tinta); }
.g-barra { height: 34px; background: var(--vinho); border-radius: 4px; }
.passo-num { font-size: 54px; font-weight: 700; color: var(--vinho); width: 64px; line-height: 1; }
section.capa { padding: 128px; display: flex; gap: 72px; align-items: center; }
.capa-col { width: 980px; display: flex; flex-direction: column; gap: 22px; }
.capa-sigla { font-size: 200px; font-weight: 700; line-height: 0.9; letter-spacing: -4px; color: var(--vinho); }
h1.capa-titulo { font-size: 54px; font-weight: 600; line-height: 1.12; color: var(--tinta); }
.capa-nome { font-size: 40px; font-weight: 600; color: var(--tinta); }
.capa-logos { display: flex; gap: 36px; align-items: center; }
.capa-fig { flex: 1; display: flex; flex-direction: column; gap: 12px; }
section.enunciado { background: var(--vinho); padding: 128px; display: flex; flex-direction: column;
  justify-content: center; gap: 40px; }
.en-rot { font-size: 28px; font-weight: 600; letter-spacing: 3px; text-transform: uppercase; color: #F6DDE3; }
.en-texto { width: 1520px; font-size: 54px; font-weight: 600; line-height: 1.2; color: var(--claro); }
.en-sub { width: 1320px; font-size: 30px; line-height: 1.4; color: #F6DDE3; }
p.pag-claro { position: absolute; left: 1492px; top: 66px; width: 300px; text-align: right; font-size: 24px;
  color: #F6DDE3; }
"""


# ------------------------------------------------------------------
# slides
# ------------------------------------------------------------------
def s_capa(s):
    c = f"""<div class="capa-col">
<p class="rot">Exame de Qualificação de Mestrado</p>
<p class="capa-sigla">MRQ</p>
<h1 class="capa-titulo">Quantificação por regressão sobre metacaracterísticas da distribuição de escores</h1>
<div class="col" style="gap:6px">
<p class="capa-nome">Julio Cesar Riveros Cardus</p>
<p class="corpo">Orientador: Prof. Dr. Willian Zalewski</p>
</div>
<p class="peq">Centro de Engenharias e Ciências Exatas · Campus de Foz do Iguaçu<br>Programa de Pós-Graduação em Engenharia Elétrica e Computação (PGEEC)<br>Universidade Estadual do Oeste do Paraná (UNIOESTE)</p>
<div class="capa-logos">{img("logo_unioeste.png", "Logotipo da UNIOESTE", h=64)}{img("logo_pgeec.png", "Logotipo do PGEEC", h=64)}<p class="peq">Foz do Iguaçu – Paraná · 2026</p></div>
</div>
<div class="capa-fig">
{img("capa_escores.png", "Histogramas dos escores da classe positiva em três batches, com 20%, 50% e 80% de positivos", w=600)}
<p class="peq">Ilustração com escores simulados: a forma da distribuição dos escores muda com a prevalência do batch.</p>
</div>
"""
    return secao("capa", c + notas(s), classe="capa")


def s_roteiro(s):
    itens = [("1", "Introdução", "O problema, a pertinência, a hipótese e os objetivos", "vinho"),
             ("2", "Fundamentação teórica", "Quantificação, quantificadores de referência e meta-aprendizado", "vinho"),
             ("3", "Materiais e métodos", "O MRQ, as metacaracterísticas e o protocolo experimental", "verde"),
             ("4", "Resultados alcançados", "Comparação com as referências, ablação e discussão", "azul"),
             ("5", "Considerações e contribuições", "O que os resultados sustentam e os próximos passos", "vinho"),
             ("6", "Atividades e cronograma", "O caminho até a defesa, em julho de 2027", "vinho")]
    cards = "".join(cartao(f'<p class="num-sec {cor}">{n}</p><h3>{e(t)}</h3>{p(d, "corpo")}') for n, t, d, cor in itens)
    c = cabecalho(s["id"], s["titulo"], "intro") + f'<div class="grade3">{cards}</div>\n'
    c += fonte("Estrutura do projeto conforme a normativa do Exame de Qualificação do PGEEC.")
    return secao(s["id"], c + notas(s))


def svg_pontos(w=300, h=230, n=48, semente=3):
    rng = random.Random(semente)
    pts = "".join(f'<circle cx="{rng.uniform(14, w - 14):.0f}" cy="{rng.uniform(14, h - 14):.0f}" r="9" fill="#9AA0A8"/>'
                  for _ in range(n))
    return (f'<svg aria-label="Batch de exemplos sem rótulos" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" fill="#FFFFFF" stroke="#C7CBD1" stroke-width="2"/>'
            f'{pts}</svg>')


def s_quantificacao(s):
    seg = [(60, "var(--vinho)", "classe 1 · 60%"), (30, "var(--ocre)", "classe 2 · 30%"), (10, "var(--azul)", "classe 3 · 10%")]
    barras = "".join(f'<div style="width:{v * 5}px; height:64px; background:{cor}"></div>' for v, cor, _ in seg)
    legendas = "".join(f'<p class="peq" style="width:{max(v * 5, 150)}px">{e(t)}</p>' for v, _, t in seg)
    esquerda = f"""<div class="col" style="width:900px; gap:24px">
<div class="linha" style="align-items:center; gap:28px">
<div class="col" style="gap:8px">{svg_pontos()}<p class="peq">batch sem rótulos</p></div>
<x-connector style="width:90px"></x-connector>
<div class="col" style="gap:10px"><p class="rot">prevalências estimadas</p><div class="linha" style="gap:0">{barras}</div><div class="linha" style="gap:0">{legendas}</div></div>
</div>
{eq("eq_simplex.png", "Vetor de prevalências estimadas, com valores não negativos que somam um")}
{p("Na classificação interessa o rótulo de cada exemplo; na quantificação, interessa a distribuição das classes no batch.")}
</div>"""
    ex = [("Opinião", "Proporção de mensagens positivas sobre um produto em uma rede social"),
          ("Ecologia", "Composição da fauna marinha a partir de imagens"),
          ("Saúde pública", "Número de mosquitos transmissores de doenças capturados por uma armadilha")]
    direita = '<div class="col" style="flex:1; gap:16px"><p class="rot">Aplicações citadas na literatura</p>' + "".join(
        cartao(f'<p class="rot vinho">{e(a)}</p>{p(b)}') for a, b in ex) + "</div>"
    c = cabecalho(s["id"], s["titulo"], "intro") + f'<div class="linha" style="gap:64px">{esquerda}{direita}</div>\n'
    c += fonte("González et al. (2017); Esuli et al. (2023); exemplos de Maletzke et al. (2020). Barra ilustrativa.")
    return secao(s["id"], c + notas(s))


def s_cc(s):
    real, cc = round(100 * K.CCX["p"]), K.PCT_CC
    linhas = [("Prevalência real", real), ("Classificar e contar (CC)", cc)]
    barras = "".join(f'<div class="barra-linha"><p class="barra-rot">{e(r)}</p><div class="trilho"><div class="preench" style="width:{v * 10}px"></div></div><p class="barra-val">{v}%</p></div>' for r, v in linhas)
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += p(f"Um classificador com {round(100 * K.CCX['tpr'])}% de sensibilidade e {round(100 * (1 - K.CCX['fpr']))}% de especificidade rotula {f"{K.N_EX:,}".replace(",", ".")} exemplos, dos quais {K.POS} são positivos.") + "\n"
    c += f'<div class="col" style="gap:14px">{barras}<p class="peq">Em vermelho: fração rotulada como positiva. {K.ROT_POS} = {K.VP} verdadeiros positivos + {K.FP} falsos positivos.</p></div>\n'
    c += eq("eq_cc.png", "Estimativa do CC: TPR vezes p mais FPR vezes um menos p, igual a 0,14") + "\n"
    c += cartao(p("O classificador é o mesmo; só mudou a distribuição das classes. É a mudança na probabilidade a priori:") +
                eq("eq_shift.png", "P de y no teste diferente de P de y no treino; P de x dado y igual nos dois"), "creme") + "\n"
    c += fonte("Forman (2005, 2008). Exemplo ilustrativo.")
    return secao(s["id"], c + notas(s))


def s_constatacoes(s):
    cs = [("(i)", "O desempenho de um quantificador muda com o tamanho e a composição dos batches de teste.", "Maletzke et al. (2020)"),
          ("(ii)", "Nenhum quantificador supera os demais em todos os datasets.", "Schumacher et al. (2025); González et al. (2024)"),
          ("(iii)", "O erro depende da distribuição dos escores do classificador e das hipóteses de cada método sobre ela.", "Alexandari et al. (2020); Moreo et al. (2025)")]
    cards = "".join(cartao(f'<p class="num-sec vinho">{n}</p>{p(t)}<p class="peq">{e(r)}</p>', f1=True) for n, t, r in cs)
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += p("Há métodos que corrigem a contagem, que estimam a prevalência por máxima verossimilhança e que comparam distribuições de escores. Mesmo assim, a literatura mostra três coisas:") + "\n"
    c += f'<div class="linha">{cards}</div>\n'
    c += cartao(p("Em conjunto: as características de cada batch, e não só a sua prevalência, influenciam o resultado da quantificação.", "corpo"), "creme") + "\n"
    c += fonte("Forman (2005); Bella et al. (2010); Saerens et al. (2002); Moreo et al. (2025).")
    return secao(s["id"], c + notas(s))


def tabela(cab, linhas, larguras, cls="tab", destaque=None):
    th = "".join(f'<th style="width:{w}%">{e(x)}</th>' for x, w in zip(cab, larguras))
    corpo = ""
    for i, l in enumerate(linhas):
        cl = ' class="dest"' if destaque is not None and i == destaque else ""
        corpo += f"<tr{cl}>" + "".join(f"<td>{e(x)}</td>" for x in l) + "</tr>"
    return f'<table class="{cls}"><tr class="cab">{th}</tr>{corpo}</table>'


def s_lacuna(s):
    linhas = [("MLQ (Maletzke et al., 2020)", "tamanho, estatísticas dos atributos e distância do DyS", "recomendar o quantificador mais adequado"),
              ("QuaNet (Esuli et al., 2018)", "probabilidades a posteriori, representações e estimativas de contagem", "estimar a prevalência com uma rede neural recorrente"),
              ("HistNetQ (Pérez-Mon et al., 2024)", "histogramas em um espaço latente", "estimar a prevalência com uma rede neural"),
              ("RQ (Moreo et al., 2023)", "estimativas de um quantificador em vários batches", "ajustar essas estimativas (stacking)"),
              ("MRQ (este trabalho)", "metacaracterísticas explícitas da distribuição dos escores", "estimar a prevalência com um regressor multissaída")]
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += tabela(("Trabalho", "Descreve o batch por", "Usa a descrição para"), linhas, (27, 40, 33), destaque=4) + "\n"
    c += cartao(p("Lacuna: nenhum dos trabalhos anteriores estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada batch.") +
                p("No trabalho anterior do autor, o SMQ (Riveros et al., 2026), essas metacaracterísticas vinham de escores sintéticos; no MRQ, os batches vêm do próprio conjunto de treinamento.", "peq"), "creme") + "\n"
    return secao(s["id"], c + notas(s))


def s_hipotese(s):
    label, _ = K.SECOES["intro"]
    c = f'<p class="pag-claro">{e(label)} · {NUM[s["id"]]} / {N}</p>\n'
    c += '<p class="en-rot">Hipótese</p>\n'
    c += '<p class="en-texto">Sob mudança na probabilidade a priori, a distribuição dos escores de um batch traz informação sobre a sua prevalência além da que os quantificadores aproveitam.</p>\n'
    c += '<p class="en-sub">Se for assim, essa informação pode ser extraída por um regressor que aprende, com batches amostrados do conjunto de treinamento, a relação entre metacaracterísticas dessa distribuição e a prevalência de cada batch.</p>\n'
    return secao(s["id"], c + notas(s), classe="enunciado")


def s_objetivos(s):
    esp = ["Formalizar o MRQ: geração dos batches de treinamento a partir do conjunto de treinamento, extração das metacaracterísticas e treinamento do regressor.",
           "Definir conjuntos de metacaracterísticas de batch, dos momentos da distribuição de escores a descritores derivados do algoritmo EM, e comparar regressores.",
           "Comparar o MRQ com quantificadores de referência em datasets binários e multiclasse, com protocolo pareado e testes estatísticos não paramétricos."]
    c = cabecalho(s["id"], s["titulo"], "intro")
    c += cartao('<p class="rot" style="color:var(--ocre-texto)">Objetivo geral</p>' + p(
        "Propor e avaliar o MRQ (Metafeature Regression Quantifier): cada batch é descrito por metacaracterísticas da distribuição dos escores de um classificador, e um regressor multissaída, treinado com batches amostrados do próprio conjunto de treinamento, estima o vetor de prevalências, em cenários binários e multiclasse."), "creme") + "\n"
    c += '<p class="rot">Objetivos específicos</p>\n'
    c += '<div class="linha">' + "".join(cartao(f'<p class="num-sec vinho">{i + 1}</p>{p(t, "corpo")}', f1=True) for i, t in enumerate(esp)) + "</div>\n"
    return secao(s["id"], c + notas(s))


def svg_grade():
    w, h = 640, 60
    pts = "".join(f'<circle cx="{20 + i * (w - 40) / 20:.1f}" cy="30" r="9" fill="#B34057"/>' for i in range(21))
    return (f'<svg aria-label="Grade de 21 prevalências entre zero e um" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<line x1="20" y1="30" x2="{w - 20}" y2="30" stroke="#59606B" stroke-width="3"/>{pts}</svg>')


def svg_simplex(n=150, semente=5):
    import numpy as np
    rng = np.random.default_rng(semente)
    P = rng.dirichlet([1, 1, 1], n)
    A, B, C = (40, 250), (300, 250), (170, 25)
    pts = ""
    for a, b, c in P:
        x = a * A[0] + b * B[0] + c * C[0]
        y = a * A[1] + b * B[1] + c * C[1]
        pts += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#3F6A9E"/>'
    return (f'<svg aria-label="Vetores de prevalência sorteados uniformemente no simplex de três classes" width="340" height="270" viewBox="0 0 340 270">'
            f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="#FFFFFF" stroke="#1E2430" stroke-width="3"/>{pts}</svg>')


def s_avaliacao(s):
    app = cartao('<h3>APP: binário</h3>' + p("A prevalência da classe positiva é fixada em cada ponto de uma grade: 0; 0,05; …; 1.") +
                 f'<div class="col" style="gap:4px">{svg_grade()}<div class="linha" style="justify-content:space-between; width:640px"><p class="peq">0</p><p class="peq">0,5</p><p class="peq">1</p></div></div>', f1=True)
    upp = cartao('<h3>UPP: multiclasse</h3>' + p("Os vetores de prevalência são sorteados uniformemente no simplex.") +
                 f'<div class="linha" style="align-items:flex-end; gap:20px">{svg_simplex()}<p class="peq">exemplo com três classes</p></div>', f1=True)
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += f'<div class="linha">{app}{upp}</div>\n'
    c += cartao('<div class="linha" style="align-items:center; gap:48px">' + eq("eq_ae.png", "Erro absoluto: média sobre as classes da diferença absoluta entre a prevalência estimada e a real") +
                p("Erro absoluto (AE): definido mesmo quando alguma prevalência é 0 ou 1; entre as medidas mais adequadas na análise axiomática de Sebastiani (2020).") + "</div>", "creme") + "\n"
    c += fonte("González et al. (2024); Luth Junior (2026); Sebastiani (2020).")
    return secao(s["id"], c + notas(s))


def s_referencias(s):
    cs = [("Contagem", "CC · PCC", "Contam as classes preditas ou calculam a média dos escores.", "Bella et al. (2010)"),
          ("Correção", "ACC · PACC", "Corrigem a contagem pelas taxas de acerto do classificador.", "Forman (2005, 2008); Bella et al. (2010)"),
          ("Máxima verossimilhança", "EMQ · EMQ-BCTS", "Algoritmo EM, sem e com calibração com correção de viés.", "Saerens et al. (2002); Alexandari et al. (2020)"),
          ("Correspondência de distribuições", "DyS · KDEy-ML", "Ajustam uma mistura das distribuições de escores das classes.", "Maletzke et al. (2019); Moreo et al. (2025)")]
    cards = "".join(cartao(f'<p class="rot">{e(a)}</p><h3>{e(b)}</h3>{p(d, "corpo")}<p class="peq">{e(r)}</p>', f1=True) for a, b, d, r in cs)
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += p("Todos são agregativos: partem dos escores de um classificador e diferem na forma de transformá-los em prevalência.") + "\n"
    c += f'<div class="linha" style="gap:24px">{cards}</div>\n'
    c += p("Também entram o FM, entre os melhores na comparação de Schumacher et al. (2025), e o PWK, baseado em k vizinhos mais próximos ponderados (Barranquero et al., 2013).") + "\n"
    return secao(s["id"], c + notas(s))


def s_em(s):
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += cartao(eq("eq_em.png", "Atualização do EM: escores reajustados pela razão entre a prevalência estimada e a de treinamento; nova prevalência igual à média dos escores reajustados; início nas prevalências de treinamento", escala=0.7), "") + "\n"
    cs = [("Como funciona", "Parte das prevalências de treinamento e alterna o reajuste dos escores e a média, até convergir (Saerens et al., 2002)."),
          ("Por que é forte", "É consistente no sentido de Fisher sob mudança na probabilidade a priori (Tasche, 2017)."),
          ("O que supõe", "Escores calibrados; o EMQ-BCTS acrescenta uma calibração com correção de viés (Alexandari et al., 2020).")]
    c += '<div class="linha">' + "".join(cartao(f'<p class="rot">{e(a)}</p>{p(b)}', f1=True) for a, b in cs) + "</div>\n"
    c += cartao(p("A estimativa final do EM é uma das metacaracterísticas do MRQ, nos conjuntos EM1 e SEN."), "creme") + "\n"
    return secao(s["id"], c + notas(s))


def s_meta(s):
    linhas = [("Metaexemplo", "um dataset", "um batch"),
              ("Metacaracterísticas", "medidas do dataset: simples, estatísticas, de teoria da informação ou de landmarking", "medidas da distribuição dos escores do batch e a estimativa do EM"),
              ("Meta-alvo", "o algoritmo recomendado", "o vetor de prevalências do batch"),
              ("Metamodelo", "um classificador", "um regressor multissaída")]
    c = cabecalho(s["id"], s["titulo"], "fund")
    c += p("Um metamodelo aprende com a experiência acumulada na aplicação de algoritmos a várias tarefas (Brazdil et al., 2022).") + "\n"
    c += tabela(("Elemento", "Esquema clássico (Gomes et al., 2024)", "MRQ"), linhas, (24, 42, 34), destaque=None) + "\n"
    c += cartao(p("Stacking (Wolpert, 1992): as predições de modelos de nível 0, feitas em exemplos que eles não viram, são a entrada de um modelo de nível 1. Com a estimativa do EM entre as metacaracterísticas, o MRQ também é um stacking."), "creme") + "\n"
    c += fonte("Brazdil et al. (2022); Rivolli et al. (2022); Gomes et al. (2024); Wolpert (1992).")
    return secao(s["id"], c + notas(s))


def s_mrq(s):
    L = [24, 358, 692, 1026, 1360]
    W, H = 280, 150
    TOP, BOT = 66, 336
    caixa = lambda x, y, t, sub, cl: (f'<div class="caixa {cl}" style="left:{x}px; top:{y}px; width:{W}px; height:{H}px">'
                                      f'<p class="cx-t">{e(t)}</p><p class="cx-s">{e(sub)}</p></div>')
    topo = [("Conjunto de treinamento", "escores out-of-fold (validação cruzada)"),
            ("Batches de treinamento", f"prevalência conhecida, {T('TamLote')} exemplos"),
            ("Metacaracterísticas", "4MF, EM1 ou SEN"),
            ("Regressor multissaída", "RF, ET ou GBR")]
    base = [("Batch de teste", "sem rótulos"), ("Classificador base", "treinado com todo o conjunto"),
            ("Metacaracterísticas", "a mesma descrição"), ("Mesmo regressor", "estimativa bruta"),
            ("Corte e normalização", "prevalências que somam 1")]
    yc_t, yc_b = TOP + H // 2, BOT + H // 2
    host = '<div style="position:relative; width:1664px; height:520px">'
    host += '<div class="painel cr" style="left:0; top:0; width:1664px; height:240px"></div>'
    host += '<div class="painel az" style="left:0; top:280px; width:1664px; height:240px"></div>'
    host += '<p class="pn-rot" style="left:24px; top:16px; width:1100px; color:var(--ocre-texto)">Treinamento: batches do próprio conjunto de treinamento</p>'
    host += '<p class="pn-rot" style="left:24px; top:294px; width:1100px; color:var(--azul)">Aplicação a um batch de teste</p>'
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
    host += f'<p class="cx-s" style="position:absolute; left:{xm + 16}px; top:248px; width:260px">mesmo regressor</p>'
    host += "</div>"
    c = cabecalho(s["id"], s["titulo"], "met") + host + "\n"
    c += '<div class="linha" style="align-items:center; gap:32px">' + p("Estimativa final, com corte em [0, 1] e normalização:", "peq") + eq("eq_norm.png", "Equação 7: saída de cada classe cortada entre 0 e 1 e dividida pela soma das saídas cortadas") + "</div>\n"
    c += fonte("Fonte: elaboração própria (2026).")
    return secao(s["id"], c + notas(s))


def s_metacaracteristicas(s):
    cs = [("4MF", "4c valores", "Média, variância, assimetria e curtose dos escores de cada classe no batch.", "Os mesmos descritores do SMQ."),
          ("EM1", "c + 2 valores", f"Estimativa final do EM; deslocamento médio absoluto em relação às prevalências de treinamento; iterações até convergir, divididas por {T('EMIter')}.", ""),
          ("SEN", "7c + 3 valores", f"Estimativa do EM; diferenças entre ela e as estimativas em cada metade do batch; diferenças com as prevalências de treinamento perturbadas em {T('SensDeltas')}.", "Na implementação avaliada, a perturbação não teve efeito (slide A5).")]
    cards = "".join(cartao(f'<h3 class="verde">{e(a)}</h3><p class="pilula" style="align-self:flex-start">{e(b)}</p>{p(d)}' + (p(x, "peq") if x else ""), f1=True) for a, b, d, x in cs)
    c = cabecalho(s["id"], s["titulo"], "met")
    c += f'<div class="linha">{cards}</div>\n'
    c += cartao(p(f"× 3 regressores: RF e ET, com {T('NArvores')} árvores e mínimo de {T('MinFolha')} exemplos por folha; GBR, com {T('NEstGBR')} estágios, um modelo por classe. São 9 configurações, como MRQ-EM1 (GBR)."), "verde-c") + "\n"
    c += fonte("Breiman (2001); Geurts et al. (2006); Friedman (2001). c = número de classes.")
    return secao(s["id"], c + notas(s))


def s_protocolo(s):
    chips = [f"{T('NRep')} repetições", f"partição estratificada {T('PropTreino')}/{T('PropTeste')}", "regressão logística como classificador base",
             f"escores out-of-fold, até {T('KFolds')} partições", "AE médio por dataset"]
    linhas = [("Datasets", f"{T('BinBases')}, do repositório UCI (QuaPy); {T('BinNMin')} a {T('BinNMax')} exemplos",
               f"{T('McBases')}: {T('McBasesQuapy')} do QuaPy e {T('McBasesLocais')} externos ({T('McBasesOpenML')} do OpenML); {T('McCMin')} a {T('McCMax')} classes"),
              (f"Batches de teste ({T('TamLote')} exemplos)", f"APP: {T('NPrevAPP')} prevalências × {T('RepPorPontoBin')} = {T('NLotesBin')}", f"UPP: {T('NLotesTesteMc')}"),
              ("Batches de treinamento do MRQ", f"{T('NLotesBin')}, prevalência uniforme em [0, 1]", f"{T('NLotesCalMc')} do UPP, com outra semente"),
              ("Referências", "CC, PCC, ACC, PACC, EMQ, EMQ-BCTS, DyS, KDEy-ML", "CC, PCC, ACC, FM, KDEy-ML, PWK, EMQ, EMQ-BCTS")]
    c = cabecalho(s["id"], s["titulo"], "met")
    c += '<div class="pilulas">' + "".join(f'<p class="pilula">{e(x)}</p>' for x in chips) + "</div>\n"
    c += tabela(("", "Binário", "Multiclasse"), linhas, (25, 37, 38)) + "\n"
    c += cartao(p("Os batches de treinamento usam um gerador de números aleatórios independente do usado no teste: não repetem as prevalências do teste."), "azul-c") + "\n"
    c += fonte("Moreo et al. (2021); Luth Junior (2026); Vanschoren et al. (2014).")
    return secao(s["id"], c + notas(s))


def s_analise(s):
    passos = ["AE de cada batch de teste", f"AE médio por dataset: média dos batches das {T('NRep')} repetições", "Ranks por dataset (1 = menor AE)",
              "Friedman (Iman-Davenport), Nemenyi (CD) e Wilcoxon-Holm, nível de 0,05"]
    fluxo = '<div class="col" style="width:720px; gap:10px">'
    for i, t in enumerate(passos):
        fluxo += f'<p class="passo">{e(t)}</p>'
        if i < len(passos) - 1:
            fluxo += '<x-connector from="tl" style="width:4px; height:30px; align-self:center"></x-connector>'
    fluxo += "</div>"
    direita = '<div class="col" style="flex:1; gap:24px">'
    direita += cartao('<h3>Comparação principal</h3>' + p("8 referências + 2 das 9 configurações: a de menor e a de maior rank médio na média dos dois cenários, para mostrar a distância entre a melhor e a pior escolha."), "")
    direita += cartao('<h3>Ablação</h3>' + p("As 9 configurações comparadas entre si, à parte, para não inflar o resultado do MRQ."), "")
    direita += p("O Wilcoxon complementa o Nemenyi porque pós-testes baseados em ranks médios dependem do conjunto comparado (Benavoli et al., 2016).", "peq")
    direita += "</div>"
    c = cabecalho(s["id"], s["titulo"], "met") + f'<div class="linha" style="gap:56px">{fluxo}{direita}</div>\n'
    c += fonte("Friedman (1937); Iman e Davenport (1980); Demšar (2006); Wilcoxon (1945); Holm (1979).")
    return secao(s["id"], c + notas(s))


def bloco(rotulo, valor, sub, cor="tinta"):
    return (f'<div class="col" style="gap:6px"><p class="rot">{e(rotulo)}</p>'
            f'<p class="medio" style="color:var(--{cor})">{e(valor)}</p><p class="peq">{e(sub)}</p></div>')


def num2(x):
    return f"{x:.2f}".replace(".", ",")


def s_res_binario(s):
    r = RB
    dif = r["rank_medio"]["EMQ"] - r["rank_medio"][PRINCIPAL]
    w = WB["EMQ"]
    painel = '<div class="col" style="flex:1; gap:34px">'
    painel += bloco("Rank médio · MRQ-EM1 (GBR) × EMQ", f"{T('BinPrincipalRank')} × {T('BinMelhorBaseRank')}", f"diferença de {num2(dif)}, menor que CD = {T('BinCD')}: o Nemenyi não distingue os dois", "vinho")
    painel += bloco("Comparação pareada com o EMQ", f"{w['vitorias']} × {w['derrotas']}", f"vitórias × derrotas; Wilcoxon-Holm {p_txt(w['p_holm'])}: diferença não significativa")
    painel += bloco(f"Contra as {T('BinNRef')} referências", f"{T('BinNRefPiores')} a favor · {T('BinNRefMelhores')} contra", "comparações com diferença significativa (Wilcoxon-Holm)")
    painel += f'<p class="peq">Friedman: {p_txt(r["p_FF"])}. AE médio: {T("BinPrincipalAE")} × {T("BinMelhorBaseAE")}.</p></div>'
    c = cabecalho(s["id"], s["titulo"], "res")
    c += f'<div class="linha" style="gap:56px; align-items:center">{img("cd_binario.png", "Diagrama de diferença crítica no binário: MRQ-EM1 (GBR) com rank 2,67, EMQ 3,20, CD de 2,47", w=1000)}{painel}</div>\n'
    c += fonte(f"Fonte: elaboração própria (2026). {T('BinN')} datasets binários; as barras unem métodos que o teste de Nemenyi não distingue.")
    return secao(s["id"], c + notas(s))


def s_res_multiclasse(s):
    r = RM
    dif = r["rank_medio"]["EMQ"] - r["rank_medio"][PRINCIPAL]
    w = WM["EMQ"]
    painel = '<div class="col" style="flex:1; gap:30px">'
    painel += bloco("Rank médio · MRQ-EM1 (GBR) × EMQ", f"{T('McPrincipalRank')} × {T('McMelhorBaseRank')}", f"diferença de {num2(dif)}, menor que CD = {T('McCD')}: o Nemenyi não distingue os dois", "vinho")
    painel += bloco("Comparação pareada com o EMQ", f"{w['vitorias']} × {w['derrotas']}", f"Wilcoxon-Holm {p_txt(w['p_holm'])}; significativo contra as {T('McNRef')} referências")
    painel += bloco(f"Sem os {T('McDedupFora')} datasets quase duplicados", f"{T('McDedupPrincipalRank')} × {T('McDedupMelhorBaseRank')}", f"melhor referência: {T('McDedupMelhorBase')}; Wilcoxon-Holm p = {T('McDedupPHolm')}")
    painel += f'<p class="peq">AE médio: {T("McPrincipalAE")} × {T("McMelhorBaseAE")}, o menor entre todos os métodos.</p></div>'
    c = cabecalho(s["id"], s["titulo"], "res")
    c += f'<div class="linha" style="gap:56px; align-items:center">{img("cd_multiclasse.png", "Diagrama de diferença crítica no multiclasse: MRQ-EM1 (GBR) com rank 2,80, EMQ 3,65, CD de 2,14", w=1000)}{painel}</div>\n'
    c += fonte(f"Fonte: elaboração própria (2026). {T('McN')} datasets multiclasse; as barras unem métodos que o teste de Nemenyi não distingue.")
    return secao(s["id"], c + notas(s))


def s_res_ranks(s):
    vb = K.DERIV["ranks"]["binario"]
    c = cabecalho(s["id"], s["titulo"], "res")
    c += img("boxplot_ranks.png", "Boxplots dos ranks por dataset de cada método, no binário e no multiclasse", w=1664) + "\n"
    c += p(f"No binário, o EMQ foi o primeiro colocado em mais datasets ({vb['vezes_primeiro_emq']}, contra {vb['vezes_primeiro_principal']}); o MRQ-EM1 (GBR) tem o menor rank médio por nunca ter ficado abaixo da quinta posição, nos dois cenários.") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Cada caixa resume os datasets; losango: rank médio; linha: mediana.")
    return secao(s["id"], c + notas(s))


def s_res_prevalencia(s):
    painel = '<div class="col" style="flex:1; gap:26px">'
    painel += bloco("Prevalência ≤ 0,1 ou ≥ 0,9", T("BinDifExt"), f"AE médio {T('BinAEExtProp')} × {T('BinAEExtBase')} do EMQ", "vinho")
    painel += bloco("Prevalência entre 0,3 e 0,7", T("BinDifMeio"), f"AE médio {T('BinAEMeioProp')} × {T('BinAEMeioBase')} do EMQ")
    painel += p(f"Datasets em que o MRQ-EM1 (GBR) erra menos: de {T('BinParMin')} (prevalência {T('BinParMinP')}) a {T('BinParMax')} (prevalência {T('BinParMaxP')}); acima de 50% em {T('BinParAcima')} das {T('BinParNiveis')} prevalências.", "peq")
    painel += cartao(p("Diferenças descritivas: não foi aplicado teste estatístico por faixa de prevalência.", "peq"), "creme")
    painel += "</div>"
    c = cabecalho(s["id"], s["titulo"], "res")
    c += f'<div class="linha" style="gap:40px; align-items:center">{img("prevalencia_pareada.png", "Diferença entre o AE do MRQ-EM1 (GBR) e o do EMQ em cada dataset binário, por prevalência real", w=1160)}{painel}</div>\n'
    c += fonte(f"Fonte: elaboração própria (2026). Binário, {T('BinN')} datasets; abaixo de zero, o MRQ-EM1 (GBR) tem AE menor que o do EMQ.")
    return secao(s["id"], c + notas(s))


def s_res_ablacao(s):
    t1 = tabela(("Conjunto", "Binário", "Multiclasse"),
                [("4MF", T("BinAblRankMom"), T("McAblRankMom")), ("EM1", T("BinAblRankEmq"), T("McAblRankEmq")), ("SEN", T("BinAblRankSen"), T("McAblRankSen"))],
                (40, 30, 30))
    t2 = tabela(("Regressor", "Binário", "Multiclasse"),
                [("RF", T("BinAblRankRf"), T("McAblRankRf")), ("ET", T("BinAblRankEt"), T("McAblRankEt")), ("GBR", T("BinAblRankGbr"), T("McAblRankGbr"))],
                (40, 30, 30))
    c = cabecalho(s["id"], s["titulo"], "res")
    c += ('<div class="linha" style="gap:64px">'
          f'<div class="col" style="flex:1; gap:12px"><p class="rot">Rank médio por conjunto (média dos três regressores)</p>{t1}</div>'
          f'<div class="col" style="flex:1; gap:12px"><p class="rot">Rank médio por regressor (média dos três conjuntos)</p>{t2}</div></div>\n')
    frase = K.limpa(K.MACROS["AblFraseEM"])
    frase = frase[0].upper() + frase[1:]
    fator = K.limpa(K.MACROS["AblFraseFatorCenarios"])
    c += cartao(p(f"{frase}; {fator}.") +
                p(f"Melhor configuração na ablação: no binário, {T('BinAblMelhor')} ({T('BinAblMelhorRank')}; CD = {T('BinAblCD')}); no multiclasse, {T('McAblMelhor')} ({T('McAblMelhorRank')}; CD = {T('McAblCD')}), com a {PRINCIPAL} em terceiro ({T('McAblPrincipalRank')}).", "peq"), "creme") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Ranks calculados só entre as nove configurações (1 = menor AE).")
    return secao(s["id"], c + notas(s))


def s_res_features(s):
    ae = K.DERIV["features"]["ae_emq"]
    pontos = ["A estimativa do EM e a média dos escores crescem quase linearmente com a prevalência.",
              "A variância tem máximo na faixa central: um regressor baseado em árvores aproveita isso; uma correção linear, não.",
              "No dataset difícil, as curvas dos batches de treinamento e de teste se separam."]
    direita = '<div class="col" style="flex:1; gap:22px">' + "".join(cartao(p(t)) for t in pontos) + "</div>"
    c = cabecalho(s["id"], s["titulo"], "res")
    c += f'<div class="linha" style="gap:40px; align-items:center">{img("features_prevalencia.png", "Média, variância e estimativa do EM em função da prevalência real em três datasets binários", w=1180)}{direita}</div>\n'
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
                   f'<div class="eta-barra" style="width:{round(560 * v)}px"></div></div><p class="eta-val">{e(T(mac))}</p></div>')
    esquerda = f'<div class="col" style="width:1100px; gap:14px"><p class="rot">Fração da variância explicada pela prevalência (mediana, 30 datasets binários)</p>{linhas}</div>'
    tiles = [("4MF", T("ImpMomTopVal"), K.MACROS["ImpMomTop"]), ("EM1", T("ImpEmqTopVal"), K.MACROS["ImpEmqTop"]), ("SEN", T("ImpSenTopVal"), K.MACROS["ImpSenTop"])]
    direita = '<div class="col" style="flex:1; gap:14px"><p class="rot">Importância no RF da principal</p>' + "".join(
        cartao(f'<div class="linha" style="align-items:baseline; gap:20px"><p class="medio verde">{e(v)}</p><p class="corpo">{e(a)}: {e(b)}</p></div>', "") for a, v, b in tiles) + "</div>"
    c = cabecalho(s["id"], s["titulo"], "res")
    c += f'<div class="linha" style="gap:48px">{esquerda}{direita}</div>\n'
    c += cartao(p("Nas configurações com a estimativa do EM, o regressor parte dessa estimativa e a combina às demais metacaracterísticas: um stacking no nível do batch (Wolpert, 1992; Moreo et al., 2023)."), "creme") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Importância por redução de impureza no RF ajustado nos batches de treinamento.")
    return secao(s["id"], c + notas(s))


def s_limitacoes(s):
    esc = ["Só a mudança na probabilidade a priori.", "Um único classificador base, a regressão logística.",
           "Referências diferentes entre os cenários: DyS e PACC só no binário; FM e PWK só no multiclasse, em que o FM teve o pior rank médio, ao contrário do que relatam Schumacher et al. (2025)."]
    val = ["A configuração principal foi escolhida com os mesmos batches de teste: viés de seleção a favor do MRQ.",
           "A perturbação do SEN não teve efeito na implementação avaliada."]
    lista = lambda xs, ini: '<div class="col" style="gap:14px">' + "".join(f'<p class="corpo">{ini + i}. {e(x)}</p>' for i, x in enumerate(xs)) + "</div>"
    c = cabecalho(s["id"], s["titulo"], "res")
    c += '<div class="linha">' + cartao('<h3>Escopo do protocolo</h3>' + lista(esc, 1), f1=True) + cartao('<h3>Validade interna</h3>' + lista(val, 4), "creme", f1=True) + "</div>\n"
    c += fonte("Seção 4.5 do texto.")
    return secao(s["id"], c + notas(s))


def s_conclusao_hipotese(s):
    wb, wm = WB["EMQ"], WM["EMQ"]
    b = cartao(f'<p class="rot">Binário</p><p class="medio">Não sustenta</p>' + p(f"AE sem diferença significativa para o do EMQ ({wb['vitorias']} vitórias e {wb['derrotas']} derrotas; Wilcoxon-Holm {p_txt(wb['p_holm'])})."), f1=True)
    m = cartao(f'<p class="rot">Multiclasse</p><p class="medio vinho">Sustenta</p>' + p(f"AE significativamente menor que o do EMQ ({p_txt(wm['p_holm'])}), também sem os {T('McDedupFora')} datasets quase duplicados (p = {T('McDedupPHolm')}); o Nemenyi não separa os dois."), "vinho-c", f1=True)
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += f'<div class="linha">{b}{m}</div>\n'
    c += cartao(p("As conclusões estão sujeitas a viés de seleção: a configuração MRQ-EM1 (GBR) foi escolhida com os mesmos batches de teste."), "creme") + "\n"
    return secao(s["id"], c + notas(s))


def s_objetivos_status(s):
    linhas = [("1. Formalizar o MRQ", "concluído: batches, metacaracterísticas e regressor (Seção 3.1)", "—"),
              ("2. Metacaracterísticas e regressores", "três conjuntos × três regressores comparados na ablação", "escolher a configuração só com o treinamento; regressores de outras famílias; SEN corrigido"),
              ("3. Comparação com as referências", "binário e multiclasse, protocolo pareado, Friedman, Nemenyi e Wilcoxon-Holm", "confirmar com novas sementes")]
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += tabela(("Objetivo específico", "Situação", "O que falta"), linhas, (28, 38, 34), cls="tab p30") + "\n"
    return secao(s["id"], c + notas(s))


def s_proximos(s):
    passos = ["Escolher a configuração só com os dados de treinamento e confirmar com novas sementes.",
              "Estudar quais metacaracterísticas e regressores determinam o desempenho, incluindo regressores de outras famílias.",
              "Explicar quando o MRQ reduz ou aumenta o erro: prevalência real, dificuldade do dataset e desajuste entre batches de treinamento e de teste.",
              "Avaliar o SEN com a perturbação aplicada a cada classe separadamente.",
              "Medir o custo computacional e a sensibilidade ao tamanho do batch, ao número de batches de treinamento e ao classificador base."]
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += '<div class="col" style="gap:22px">' + "".join(
        f'<div class="linha" style="align-items:flex-start; gap:24px"><p class="passo-num">{i + 1}</p>{p(t)}</div>' for i, t in enumerate(passos)) + "</div>\n"
    return secao(s["id"], c + notas(s))


def s_contribuicoes(s):
    cs = ["Um quantificador formulado como regressão no nível do batch sobre metacaracterísticas da distribuição de escores, treinado apenas com batches do conjunto de treinamento e com regressores de uso corrente.",
          "Uma avaliação experimental frente a quantificadores clássicos e recentes, como o EMQ-BCTS, o KDEy-ML e o FM, em cenários binários e multiclasse, com protocolo pareado e testes estatísticos.",
          "Evidências sobre quais metacaracterísticas e regressores determinam o desempenho, incluindo o papel da estimativa do EM e a relação com o número de classes."]
    c = cabecalho(s["id"], s["titulo"], "cons")
    c += '<div class="linha">' + "".join(cartao(f'<p class="num-sec vinho">{i + 1}</p>{p(t)}', f1=True) for i, t in enumerate(cs)) + "</div>\n"
    c += p("Está prevista a submissão de ao menos um artigo.") + "\n"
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
    c += p("Defesa até 25/07/2027, prazo do programa.", "peq") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Tabela 2 do texto.")
    return secao(s["id"], c + notas(s))


def s_final(s):
    pts = ["O MRQ estima a prevalência por regressão no nível do batch, sobre metacaracterísticas da distribuição dos escores, com batches do próprio treinamento.",
           "A estimativa do EM é a metacaracterística que mais pesa: o MRQ funciona como um stacking no nível do batch.",
           "A hipótese se sustenta no multiclasse, mas não no binário; o próximo passo é escolher a configuração só com dados de treinamento."]
    c = cabecalho(s["id"], s["titulo"], "crono")
    c += '<div class="col" style="gap:22px">' + "".join(
        f'<div class="linha" style="align-items:flex-start; gap:24px"><p class="passo-num">{i + 1}</p>{p(t)}</div>' for i, t in enumerate(pts)) + "</div>\n"
    c += ('<div class="linha" style="align-items:baseline; gap:40px; margin-top:20px"><p class="medio">Obrigado.</p>'
          '<p class="corpo">Julio Cesar Riveros Cardus · julio.cardus@unioeste.br</p></div>\n')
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
        return tabela(("Referência", "Vitórias", "Derrotas", "p (Holm)", "Significativo"), ls, (28, 17, 17, 20, 18), cls="tab p24")
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += ('<div class="linha" style="gap:56px">'
          f'<div class="col" style="flex:1; gap:12px"><p class="rot">Binário</p>{tab(WB)}</div>'
          f'<div class="col" style="flex:1; gap:12px"><p class="rot">Multiclasse</p>{tab(WM)}</div></div>\n')
    c += fonte("Fonte: elaboração própria (2026). Vitórias e derrotas: datasets em que o MRQ-EM1 (GBR) teve AE menor ou maior; correção de Holm para as 8 comparações.")
    return secao(a["id"], c + notas(a))


def a_ablacao(a, k):
    cfgs = sorted(RB["rank_ablacao"], key=lambda m: (m.split("-")[1], m))
    f4 = lambda d, m: f"{d[m]:.4f}".replace(".", ",")
    f2 = lambda d, m: f"{d[m]:.2f}".replace(".", ",")
    linhas = [(m, f4(RB["ae_ablacao"], m), f2(RB["rank_ablacao"], m), f4(RM["ae_ablacao"], m), f2(RM["rank_ablacao"], m)) for m in cfgs]
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += tabela(("Configuração", "Binário: AE médio", "Binário: rank", "Multiclasse: AE médio", "Multiclasse: rank"), linhas, (28, 18, 18, 18, 18), cls="tab p24") + "\n"
    c += fonte("Fonte: elaboração própria (2026). Ranks calculados só entre as nove configurações.")
    return secao(a["id"], c + notas(a))


def a_classes(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += ('<div class="linha" style="gap:40px; align-items:center">'
          + img("texto_rank_por_classes_todos.png", "Rank médio no multiclasse por número mínimo de classes", w=980)
          + img("texto_dificuldade.png", "Razão entre o AE do MRQ e o do EMQ em função do AE do PCC no dataset", w=640) + "</div>\n")
    c += p(K.limpa(K.MACROS["McFraseClassesNulo"]) + ".", "peq") + "\n"
    c += fonte("Fonte: Figuras 6 e 7 do texto (Apêndice C).")
    return secao(a["id"], c + notas(a))


def a_sen(a, k):
    pr = (0.3, 0.7)
    fator = 1.1
    pert = [x * fator for x in pr]
    soma = sum(pert)
    volta = [x / soma for x in pert]
    f = lambda x: f"{x:g}".replace(".", ",")
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += p("A perturbação multiplicava as prevalências de treinamento de todas as classes pelo mesmo fator e depois as dividia pela soma, para que voltassem a somar 1:") + "\n"
    passos = [("Prevalências de treinamento", f"{f(pr[0])} e {f(pr[1])}"), ("Perturbação de +10%", f"{f(round(pert[0], 4))} e {f(round(pert[1], 4))} (soma {f(round(soma, 4))})"),
              ("Divididas pela soma", f"{f(round(volta[0], 4))} e {f(round(volta[1], 4))}")]
    c += '<div class="linha" style="gap:24px; align-items:center">'
    for i, (t, v) in enumerate(passos):
        c += cartao(f'<p class="rot">{e(t)}</p><p class="medio">{e(v)}</p>', "creme" if i == 2 else "", f1=True)
        if i < 2:
            c += '<x-connector style="width:60px"></x-connector>'
    c += "</div>\n"
    c += p("O EM perturbado rodou, portanto, com as prevalências originais, e as diferenças por perturbação foram nulas. Para mudar a proporção entre as classes, cada classe teria de ser perturbada separadamente: essa correção está nos próximos passos.") + "\n"
    c += fonte(f"Seção 3.1 e Apêndice D do texto: {T('NFeatNulas')} metacaracterísticas do SEN ficaram nulas em todos os batches.")
    return secao(a["id"], c + notas(a))


def a_desajuste(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += ('<div class="linha" style="gap:48px; align-items:center">'
          + img("texto_features_desajuste.png", "Desajuste entre batches de treinamento e de teste e razão entre o AE do MRQ-EM1 (GBR) e o do EMQ", w=820)
          + '<div class="col" style="flex:1; gap:20px">'
          + p(f"Correlação de Spearman entre o desajuste e a razão de AE: {T('DesajRhoRazao')} (p = {T('DesajRhoRazaoP')}), sem significância.")
          + p(f"Entre o desajuste e o AE do EMQ: {T('DesajRhoEMQ')} (p < 0,001): os dois efeitos não podem ser separados com esta análise.")
          + "</div></div>\n")
    c += fonte("Fonte: Figura 11 do texto (Apêndice D). Desajuste: diferença média entre as medianas da estimativa do EM nos batches de treinamento e de teste.")
    return secao(a["id"], c + notas(a))


def a_equacoes(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    c += cartao('<p class="rot">CC e PCC (Bella et al., 2010)</p>' + eq("eq_ccpcc.png", "CC: fração de exemplos preditos na classe j; PCC: média dos escores da classe j", 0.7))
    c += cartao('<p class="rot">ACC no binário (Forman, 2005; 2008)</p>' + eq("eq_acc.png", "ACC: estimativa do CC menos a taxa de falsos positivos, dividida pela diferença entre as taxas de verdadeiros e de falsos positivos", 0.7) +
                p("No multiclasse, a correção resolve um sistema linear com a matriz de confusão (Esuli et al., 2023); o PACC aplica a mesma correção ao PCC.", "peq"))
    return secao(a["id"], c + notas(a))


def a_ambiente(a, k):
    c = cabecalho(a["id"], a["titulo"], "apend", k)
    itens = ["Python, com scikit-learn (Pedregosa et al., 2011), QuaPy (Moreo et al., 2021) e mlquantify (Luth Junior, 2026).",
             K.limpa(K.MACROS["Procedencia"]),
             "Todos os números, tabelas e figuras do texto e destes slides saem de scripts, a partir dos arquivos de resultado.",
             f"No maior dataset multiclasse, o treinamento foi limitado a {T('MaxTreino')} exemplos."]
    c += '<div class="col" style="gap:20px">' + "".join(cartao(p(x)) for x in itens) + "</div>\n"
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
