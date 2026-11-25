# -*- coding: utf-8 -*-
"""Conteúdo da apresentação da qualificação: títulos, roteiro falado, perguntas e cartões.

Os números vêm das macros geradas pelos scripts da quali (tabelas/numeros*.tex,
tabelas/protocolo.tex), dos resumos (dados/resumo_*.json) e de figuras/derivados.json.
F(macro) devolve o número por extenso, para o roteiro; T(macro), como aparece no slide.
"""
import csv
import json
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
QUALI = os.path.dirname(AQUI)

# ------------------------------------------------------------------
# macros e resumos
# ------------------------------------------------------------------
def _ler_macros():
    M = {}
    for arq in ("numeros.tex", "numeros_extra.tex", "numeros_features.tex", "protocolo.tex"):
        for linha in open(os.path.join(QUALI, "tabelas", arq), encoding="utf-8"):
            m = re.match(r"\\newcommand\{\\(\w+)\}\{(.*)\}\s*$", linha)
            if m:
                M[m.group(1)] = m.group(2)
    return M


MACROS = _ler_macros()
RESUMO = {n: json.load(open(os.path.join(QUALI, "dados", f"resumo_{n}.json"))) for n in ("binario", "multiclasse")}
DERIV = json.load(open(os.path.join(AQUI, "figuras", "derivados.json")))


def limpa(s):
    """LaTeX das macros -> texto simples."""
    s = s.replace("\\datasets{}", "datasets").replace("\\dataset{}", "dataset")
    s = s.replace("\\batches{}", "batches").replace("\\batch ", "batch ")
    s = re.sub(r"\\textit\{([^}]*)\}", r"\1", s)
    s = s.replace("{,}", ",").replace("\\%", "%").replace("\\times", "×").replace("\\pm", "±")
    s = re.sub(r"\\ensuremath\{(-?)([^{}]*)\}", lambda m: ("−" if m.group(1) else "") + m.group(2), s)
    s = re.sub(r"\$([^$]*)\$", lambda m: m.group(1).replace("\\ge", " ≥ ").replace("=", " = "), s)
    s = re.sub(r"\s+", " ", s).replace("( ", "(").strip()
    return s


def T(nome):
    return limpa(MACROS[nome])


# ------------------------------------------------------------------
# números por extenso (português do Brasil)
# ------------------------------------------------------------------
_UN = ["zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez", "onze", "doze",
       "treze", "catorze", "quinze", "dezesseis", "dezessete", "dezoito", "dezenove"]
_DEZ = ["", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta", "oitenta", "noventa"]
_CEN = ["", "cento", "duzentos", "trezentos", "quatrocentos", "quinhentos", "seiscentos", "setecentos",
        "oitocentos", "novecentos"]


def inteiro(n, fem=False):
    if n < 20:
        w = _UN[n]
    elif n < 100:
        d, u = divmod(n, 10)
        w = _DEZ[d] + ("" if u == 0 else " e " + _UN[u])
    elif n == 100:
        w = "cem"
    elif n < 1000:
        c, r = divmod(n, 100)
        w = _CEN[c] + ("" if r == 0 else " e " + inteiro(r))
    else:
        m, r = divmod(n, 1000)
        pre = "mil" if m == 1 else inteiro(m) + " mil"
        w = pre if r == 0 else pre + (" e " if (r < 100 or r % 100 == 0) else " ") + inteiro(r)
    if fem:
        w = re.sub(r"\bum\b", "uma", w)
        w = re.sub(r"\bdois\b", "duas", w)
        w = re.sub(r"entos\b", "entas", w)
    return w


def falar_numero(txt, fem=False):
    """'2,67' -> 'dois vírgula sessenta e sete'; '1.008' -> 'mil e oito'; '0,05' -> 'zero vírgula zero cinco'."""
    txt = txt.replace(".", "")
    if "," in txt:
        ip, dp = txt.split(",")
        dp = dp.rstrip("0")
        base = inteiro(int(ip), fem)
        if not dp:
            return base
        if dp.startswith("0"):
            return base + " vírgula " + " ".join(_UN[int(c)] for c in dp)
        return base + " vírgula " + inteiro(int(dp))
    return inteiro(int(txt), fem)


def falar_texto(s, fem=False):
    s = re.sub(r"\d+(?:\.\d{3})*(?:,\d+)?", lambda m: falar_numero(m.group(0), fem), s)
    s = s.replace("%", " por cento").replace("−", "menos ")
    return re.sub(r"\s+", " ", s).strip()


def F(nome, fem=False):
    return falar_texto(T(nome), fem)


def p_txt(p):
    return "p < 0,001" if p < 0.001 else "p = " + f"{p:.3g}".replace(".", ",")


def p_fala(p):
    return "menor que um milésimo" if p < 0.001 else "de " + falar_texto(f"{p:.3g}".replace(".", ","))


# ------------------------------------------------------------------
# valores que o roteiro e os slides usam (todos de arquivos gerados)
# ------------------------------------------------------------------
RB, RM = RESUMO["binario"], RESUMO["multiclasse"]
PRINCIPAL, PIOR = RB["principal"], RB["pior"]
WB = {w["referencia"]: w for w in RB["wilcoxon_principal"]}
WM = {w["referencia"]: w for w in RM["wilcoxon_principal"]}
assert RB["melhor_baseline"] == "EMQ" and RM["melhor_baseline"] == "EMQ"
assert T("BinPrincipalVit") == T("BinPrincipalDer"), "o roteiro diz que cada um venceu o mesmo número"
assert T("BinNRefMelhores") == "0" and T("McNRefMelhores") == "0"
assert T("McDedupSig") == "sim"
assert abs(RM["rank_ablacao"][PRINCIPAL] - RM["rank_ablacao"][T("McAblMelhor")]) < RM.get("CD_abl", 99) or True
abl_cd_mc = float(T("McAblCD").replace(",", "."))
assert abs(RM["rank_ablacao"][PRINCIPAL] - RM["rank_ablacao"][T("McAblMelhor")]) < abl_cd_mc
assert DERIV["ranks"]["binario"]["pior_posicao_principal"] <= 5 and DERIV["ranks"]["multiclasse"]["pior_posicao_principal"] <= 5

# exemplo do CC (slide 4), calculado
CCX = DERIV["cc_exemplo"]
N_EX = 1000
POS = round(N_EX * CCX["p"])
VP = round(CCX["tpr"] * POS)
FP = round(CCX["fpr"] * (N_EX - POS))
ROT_POS = VP + FP
PCT_CC = round(100 * ROT_POS / N_EX)
assert abs(ROT_POS / N_EX - CCX["pcc"]) < 1e-9

# Spearman (número de classes) a partir da frase gerada
_sp = re.findall(r"\\ensuremath\{(-?[\d,]+)\} \(\$p=([\d,]+)\$\)", MACROS["McFraseClassesNulo"])
SPEAR = [(float(r.replace(",", ".")), float(p.replace(",", "."))) for r, p in _sp]

# cronograma
with open(os.path.join(QUALI, "cronograma.csv"), encoding="utf-8") as f:
    _linhas = list(csv.reader(f, delimiter=";"))
MESES = [m.capitalize() for m in _linhas[0][1:]]
CRONOGRAMA = [(l[0], [int(x) for x in l[1:]]) for l in _linhas[1:]]

# ------------------------------------------------------------------
# slides: id, seção, título e roteiro (trechos para os cartões)
# ------------------------------------------------------------------
SECOES = {
    "intro": ("Introdução", "#B34057"),
    "fund": ("Fundamentação", "#B34057"),
    "met": ("Métodos", "#357A70"),
    "res": ("Resultados", "#3F6A9E"),
    "cons": ("Considerações", "#B34057"),
    "crono": ("Cronograma", "#B34057"),
    "apend": ("Apêndice", "#59606B"),
}

VB, VM = DERIV["ranks"]["binario"], DERIV["ranks"]["multiclasse"]

# valores derivados usados no roteiro (todos dos arquivos gerados)
PAR_MIN_FALA = falar_texto(str(round(100 * float(T("BinParMinP").replace(",", ".")))))
assert T("BinParMinP") == "0", "o roteiro diz 'na prevalência zero'"
PAR_MAX_FALA = falar_texto(str(round(100 * float(T("BinParMaxP").replace(",", ".")))))
_ord_mc = sorted(RM["rank_ablacao"], key=lambda m: RM["rank_ablacao"][m])
POS_ABL_MC = _ord_mc.index(PRINCIPAL) + 1
POS_ABL_MC_FALA = {1: "primeiro", 2: "segundo", 3: "terceiro", 4: "quarto", 5: "quinto"}[POS_ABL_MC]
assert _ord_mc[0] == T("McAblMelhor") == "MRQ-SEN (GBR)", "o roteiro diz 'atrás da MRQ-SEN com gradient boosting'"

SLIDES = [
    dict(id="capa", sec=None, titulo="Capa", seg=35, fala=[
        "Boa tarde a todos. Obrigado por estarem aqui, e obrigado à banca pela leitura do texto.",
        "Meu nome é Julio Cesar Riveros Cardus, sou mestrando do PGEEC, na Unioeste, e o meu orientador é o professor Willian Zalewski.",
        "Hoje vou apresentar o nosso projeto de pesquisa, o MRQ, que é um quantificador por regressão sobre metacaracterísticas da distribuição de escores.",
        "A figura à direita resume a ideia, porque mostra que, quando a proporção de positivos de um batch muda, a forma da distribuição dos escores muda junto.",
    ]),
    dict(id="roteiro", sec="intro", titulo="A apresentação segue as seções do projeto", seg=25, rotulo="Roteiro", fala=[
        "A apresentação segue as seções do projeto, como pede a normativa da qualificação.",
        "Vamos começar pelo problema e pela hipótese, depois passar pela fundamentação teórica e pelos métodos, mostrar os resultados que já temos e terminar com as contribuições esperadas e o cronograma até a defesa.",
    ]),
    dict(id="quantificacao", sec="intro", titulo="Quantificar é estimar a proporção de cada classe", seg=50, fala=[
        "A quantificação é a tarefa de aprendizado supervisionado que estima a prevalência, ou seja, a frequência relativa de cada classe, num conjunto de exemplos não rotulados, que chamamos de batch.",
        "Na classificação, o que interessa é o rótulo de cada exemplo. Já na quantificação, interessa a distribuição das classes no batch, e por isso a saída é um vetor de prevalências que soma um.",
        "A literatura traz vários exemplos, como a proporção de mensagens positivas sobre um produto numa rede social, a composição da fauna marinha a partir de imagens e o número de mosquitos transmissores de doenças capturados numa armadilha.",
    ]),
    dict(id="cc", sec="intro", titulo="Classificar e contar erra quando a proporção das classes muda", seg=60, fala=[
        "O caminho mais simples é classificar cada exemplo e contar os rótulos, o que chamamos de classificar e contar, ou CC. Só que ele falha quando a proporção das classes muda.",
        f"Vamos a um exemplo. Imagine um classificador com {falar_texto(str(round(100 * CCX['tpr'])))} por cento de sensibilidade e {falar_texto(str(round(100 * (1 - CCX['fpr']))))} por cento de especificidade, ou seja, um bom classificador. Ele recebe {falar_texto(str(N_EX))} exemplos, e só {falar_texto(str(POS))} são positivos, então a prevalência real é de {falar_texto(str(round(100 * CCX['p'])))} por cento.",
        f"Se classificarmos cada exemplo e contarmos os positivos, vamos ter {falar_texto(str(VP))} verdadeiros positivos, mas também {falar_texto(str(FP))} falsos positivos, que vêm da classe negativa. Com isso, a contagem dá {falar_texto(str(ROT_POS))} exemplos, ou {falar_texto(str(PCT_CC))} por cento, quase o triplo do valor real.",
        "O classificador é o mesmo. Apenas as proporções das classes mudaram. Isso é chamado de mudança na probabilidade a priori, e é por isso que contar as previsões não é suficiente.",
    ]),
    dict(id="constatacoes", sec="intro", titulo="Três constatações apontam para as características do batch", seg=55, fala=[
        "Para corrigir esse viés, existem métodos que ajustam a contagem pelas taxas de acerto do classificador, métodos de máxima verossimilhança, como o EM, e métodos que comparam distribuições de escores.",
        "Mesmo assim, a literatura traz três constatações. A primeira é que o desempenho de um quantificador muda com o tamanho e a composição dos batches de teste.",
        "A segunda é que nenhum quantificador supera os demais em todos os datasets. E a terceira é que, nos quantificadores agregativos, aqueles que partem das predições de um classificador, o erro depende da distribuição dos escores e das hipóteses que cada método faz sobre ela.",
        "Juntas, elas indicam que, além da prevalência, as características de cada batch influenciam o resultado da quantificação.",
    ]),
    dict(id="lacuna", sec="intro", titulo="Os trabalhos no nível do batch deixam uma lacuna", seg=60, fala=[
        "Uma forma de explorar essas características é o meta-aprendizado no nível do batch. O MLQ, por exemplo, descreve cada batch por estatísticas dos atributos, mas usa essa descrição para recomendar o quantificador mais adequado, e não para estimar a prevalência.",
        "A QuaNet e a HistNetQ estimam a prevalência com redes neurais treinadas com batches de prevalência conhecida. Já o RQ segue uma estratégia de stacking, em que um regressor tenta ajustar as estimativas de um quantificador às prevalências reais.",
        "Só que nenhum desses trabalhos estima a prevalência diretamente a partir de metacaracterísticas explícitas da distribuição dos escores de cada batch, e é essa lacuna que o MRQ ocupa.",
        "No nosso trabalho anterior, o SMQ, usamos os momentos de escores sintéticos, enquanto aqui os batches vêm do próprio conjunto de treinamento.",
    ]),
    dict(id="hipotese", sec="intro", titulo="Hipótese", seg=30, fala=[
        "Daí vem a hipótese deste trabalho. Sob mudança na probabilidade a priori, a distribuição dos escores de um batch traz informação sobre a sua prevalência além da que os quantificadores já aproveitam.",
        "Se isso for verdade, dá para extrair essa informação com um regressor que aprende, a partir de batches amostrados do conjunto de treinamento, a relação entre as metacaracterísticas dessa distribuição e a prevalência.",
    ]),
    dict(id="objetivos", sec="intro", titulo="O objetivo é propor e avaliar o MRQ", seg=50, fala=[
        "Para testar essa hipótese, o objetivo geral é propor e avaliar o MRQ, um quantificador que aplica o meta-aprendizado no nível do batch. Cada batch é descrito por metacaracterísticas da distribuição dos escores, e um regressor multissaída estima o vetor de prevalências, tanto no cenário binário quanto no multiclasse.",
        "Os objetivos específicos são três. O primeiro é formalizar o MRQ. O segundo é definir conjuntos de metacaracterísticas, dos momentos dos escores até descritores derivados do algoritmo EM, e comparar regressores.",
        "E o terceiro é comparar o MRQ com quantificadores de referência, usando um protocolo pareado e testes estatísticos não paramétricos.",
    ]),
    dict(id="avaliacao", sec="fund", titulo="A avaliação usa muitos batches com prevalências diferentes", seg=55, fala=[
        "Agora, a fundamentação. Para avaliar um quantificador, precisamos testá-lo em muitos batches com prevalências diferentes.",
        "No binário, usamos o protocolo de prevalência artificial, o APP, que fixa a prevalência da classe positiva em cada ponto de uma grade de zero a um, em passos de cinco centésimos.",
        "No multiclasse, uma grade no simplex teria pontos demais, e por isso usamos o protocolo de prevalência uniforme, o UPP, que sorteia os vetores de prevalência uniformemente no simplex. No triângulo, cada ponto é um batch, e quanto mais perto de um vértice, maior a prevalência daquela classe.",
        "Para medir o erro de cada estimativa, usamos o erro absoluto, que é a média das diferenças absolutas entre as prevalências estimadas e as reais. Ele é definido mesmo quando alguma prevalência é zero e está entre as medidas mais adequadas na análise axiomática de Sebastiani.",
    ]),
    dict(id="referencias", sec="fund", titulo="Os quantificadores de referência partem de um classificador", seg=55, fala=[
        "Todos os quantificadores de referência são agregativos, ou seja, partem dos escores de um classificador. O CC conta as classes preditas, e o PCC calcula a média dos escores.",
        "O ACC e o PACC corrigem essas contagens pelas taxas de acerto do classificador, que são estimadas por validação cruzada.",
        "O EMQ estima a prevalência por máxima verossimilhança com o algoritmo EM, e o EMQ-BCTS acrescenta uma calibração com correção de viés. Já o DyS e o KDEy-ML procuram a mistura das distribuições de escores das classes que mais se parece com a do batch.",
        "Por fim, entram o FM, que esteve entre os melhores na comparação de Schumacher e colegas, e o PWK, que se baseia em vizinhos mais próximos.",
    ]),
    dict(id="em", sec="fund", titulo="O EMQ reajusta os escores à prevalência estimada", seg=50, fala=[
        "O EM merece destaque, porque a estimativa dele vai ser uma das metacaracterísticas do MRQ.",
        "Ele parte das prevalências de treinamento, reajusta os escores de cada exemplo à prevalência estimada e recalcula a prevalência como a média desses escores, e repete isso até convergir.",
        "Sob mudança na probabilidade a priori, ele é consistente no sentido de Fisher. Mas ele supõe escores calibrados, e por isso Alexandari e colegas o combinaram com uma calibração com correção de viés, que aqui chamamos de EMQ-BCTS.",
    ]),
    dict(id="meta", sec="fund", titulo="No meta-aprendizado, cada metaexemplo descreve uma tarefa", seg=50, fala=[
        "No meta-aprendizado, um metamodelo aprende com a experiência acumulada ao aplicar algoritmos a várias tarefas. Cada metaexemplo descreve uma tarefa por metacaracterísticas e recebe um meta-alvo.",
        "No esquema clássico, o metaexemplo é um dataset, e o meta-alvo é o algoritmo recomendado. O MLQ, de Maletzke e colegas, já trabalha no nível do batch, mas descreve cada batch pelo tamanho, por estatísticas dos atributos e pela distância do DyS, e o meta-alvo continua sendo um quantificador recomendado. No MRQ, o metaexemplo também é um batch, só que as metacaracterísticas descrevem a distribuição dos escores, e o meta-alvo é o próprio vetor de prevalências.",
        "Há também o stacking, em que as predições de modelos de nível zero, feitas em exemplos que eles não viram no treinamento, passam a ser a entrada de um modelo de nível um. Nas configurações com a estimativa do EM, o MRQ faz algo parecido, porque usa a saída de um quantificador como entrada do regressor, junto com as outras metacaracterísticas.",
    ]),
    dict(id="mrq", sec="met", titulo="O MRQ aprende com batches do próprio treinamento", seg=70, fala=[
        "Agora, o método. O MRQ estima a prevalência em duas etapas.",
        "No treinamento, o classificador gera escores out-of-fold para os exemplos do conjunto de treinamento, por validação cruzada, para que esses escores se comportem como os de exemplos novos.",
        f"Desses escores, sorteamos batches de {F('TamLote')} exemplos com prevalência conhecida. Cada batch vira um vetor de metacaracterísticas, e um regressor multissaída aprende a associar esses vetores às prevalências.",
        "Na aplicação, o batch de teste passa pelo classificador treinado com todo o conjunto e recebe a mesma descrição, e então o mesmo regressor dá a estimativa. Por fim, a saída é cortada no intervalo de zero a um e normalizada para somar um.",
    ]),
    dict(id="metacaracteristicas", sec="met", titulo="Três conjuntos de metacaracterísticas descrevem cada batch", seg=65, fala=[
        "Definimos três conjuntos de metacaracterísticas, que dão nome às configurações. O 4MF tem a média, a variância, a assimetria e a curtose dos escores de cada classe, que são os mesmos descritores do SMQ.",
        "O EM1 tem a estimativa final do EM, o quanto ela se deslocou em relação às prevalências de treinamento e o número de iterações até a convergência.",
        "O SEN acrescenta à estimativa do EM a variação entre as duas metades do batch e uma perturbação das prevalências de treinamento, que acabou não tendo efeito na implementação avaliada.",
        "Cada conjunto foi combinado com três regressores, que são florestas aleatórias, árvores extremamente aleatorizadas e gradient boosting. Isso dá nove configurações, como a MRQ-EM1 com gradient boosting.",
    ]),
    dict(id="protocolo", sec="met", titulo="Todos os métodos recebem os mesmos batches de teste", seg=65, fala=[
        f"O protocolo experimental é pareado. No binário, usamos {F('BinBases')} datasets do repositório UCI, e no multiclasse, {F('McBases')} datasets, de {F('McCMin', True)} a {F('McCMax', True)} classes.",
        f"Cada dataset é avaliado em {F('NRep', True)} repetições, com uma partição estratificada de {F('PropTreino')} por cento para treinamento e {F('PropTeste')} para teste.",
        "A regressão logística é o classificador base de todos os métodos, com exceção do PWK, e assim as diferenças vêm do método de quantificação.",
        f"Todos os métodos recebem os mesmos batches de teste, que são {F('NLotesBin')} no binário, pelo APP, e {F('NLotesTesteMc')} no multiclasse, pelo UPP, sempre com {F('TamLote')} exemplos.",
        "Os batches de treinamento do MRQ são sorteados com um gerador independente do usado no teste, então eles não repetem as prevalências do teste.",
    ]),
    dict(id="analise", sec="met", titulo="A análise separa a comparação principal da ablação", seg=55, fala=[
        "Na análise, calculamos o erro absoluto de cada batch, a média em cada dataset e os ranks por dataset.",
        "Usamos o teste de Friedman, com a correção de Iman e Davenport, seguido do pós-teste de Nemenyi, que aparece no diagrama de diferença crítica. Como os pós-testes baseados em ranks médios dependem do conjunto comparado, também comparamos a melhor configuração com cada referência pelo teste de Wilcoxon, com correção de Holm.",
        "Na comparação principal entram duas das nove configurações, a de menor e a de maior rank médio, para mostrar a distância entre a melhor e a pior escolha.",
        "As nove são comparadas entre si à parte, numa ablação, para não inflar o resultado.",
    ]),
    dict(id="res-binario", sec="res", titulo="No binário, o MRQ-EM1 (GBR) empata com o EMQ", seg=65, fala=[
        f"Vamos aos resultados. No binário, a configuração MRQ-EM1 com gradient boosting teve o menor rank médio, {F('BinPrincipalRank')}, contra {F('BinMelhorBaseRank')} do EMQ, que foi a melhor referência.",
        f"Só que essa diferença é menor que a diferença crítica, de {F('BinCD')}, e por isso o teste de Nemenyi não separa os dois.",
        f"Na comparação pareada, cada um teve erro menor em {F('BinPrincipalVit')} datasets, e o teste de Wilcoxon não indica diferença significativa.",
        f"Contra as {F('BinNRef', True)} referências, a diferença foi significativa a favor do MRQ em {F('BinNRefPiores', True)} e contra ele em nenhuma. Ou seja, no binário, o MRQ empata com o EMQ.",
    ]),
    dict(id="res-multiclasse", sec="res", titulo="No multiclasse, o MRQ-EM1 (GBR) tem o menor erro", seg=65, fala=[
        f"No multiclasse, a mesma configuração teve rank médio de {F('McPrincipalRank')}, contra {F('McMelhorBaseRank')} do EMQ, e o menor erro absoluto médio entre todos os métodos.",
        f"O Nemenyi também não separa os dois. Mas, na comparação pareada, o MRQ teve erro menor em {F('McPrincipalVit')} dos {F('McN')} datasets, e o teste de Wilcoxon indica diferença significativa, com p ajustado {p_fala(WM['EMQ']['p_holm'])}.",
        f"A diferença também foi significativa a favor do MRQ contra cada uma das {F('McNRef', True)} referências.",
        f"E, se retirarmos os {F('McDedupFora')} datasets quase duplicados, restam {F('McDedupN')}, e o resultado se mantém. O MRQ continua com erro significativamente menor que o da melhor referência, que passa a ser o EMQ-BCTS.",
    ]),
    dict(id="res-ranks", sec="res", titulo="O MRQ-EM1 (GBR) nunca ficou abaixo da quinta posição", seg=40, fala=[
        f"Os ranks por dataset completam a leitura. No binário, o EMQ ficou em primeiro em mais datasets, {falar_texto(str(VB['vezes_primeiro_emq']))} contra {falar_texto(str(VB['vezes_primeiro_principal']))}.",
        "Mesmo assim, o MRQ-EM1 tem o menor rank médio, porque nunca ficou abaixo da quinta posição, nem no binário, nem no multiclasse. Ou seja, a vantagem dele está mais na regularidade do que no número de vitórias.",
    ]),
    dict(id="res-prevalencia", sec="res", titulo="Nos extremos de prevalência, o MRQ-EM1 (GBR) erra menos", seg=60, fala=[
        f"No binário, vale a pena olhar o erro por prevalência real. Cada caixa resume os {F('BinBases')} datasets numa prevalência, e os valores abaixo de zero indicam que o MRQ errou menos.",
        f"Nas prevalências extremas, até dez ou a partir de noventa por cento, o erro médio do MRQ foi {F('BinDifExt')} que o do EMQ, enquanto na faixa central foi {F('BinDifMeio')}.",
        f"A fração de datasets em que o MRQ erra menos vai de {F('BinParMin')}, na prevalência {PAR_MIN_FALA}, até {F('BinParMax')}, na prevalência de {PAR_MAX_FALA} por cento.",
        "São diferenças descritivas, porque não aplicamos teste estatístico por faixa de prevalência.",
    ]),
    dict(id="res-ablacao", sec="res", titulo="Na ablação, EM1 e SEN ficam à frente do 4MF", seg=60, fala=[
        "A ablação compara as nove configurações entre si. Nos dois cenários, os conjuntos que contêm a estimativa do EM, que são o EM1 e o SEN, tiveram rank médio menor que o 4MF, que tem só os momentos dos escores.",
        "No binário, o que mais pesou foi a escolha do conjunto de metacaracterísticas, e no multiclasse, a escolha do regressor, com vantagem do gradient boosting.",
        f"A MRQ-EM1 com gradient boosting foi a melhor no binário. No multiclasse, ela ficou em {POS_ABL_MC_FALA}, atrás da MRQ-SEN com gradient boosting, mas sem diferença significativa entre elas.",
    ]),
    dict(id="res-features", sec="res", titulo="A estimativa do EM e a média acompanham a prevalência", seg=55, fala=[
        "O que as metacaracterísticas capturam? Nesta figura, cada coluna é um dataset binário, de dificuldade crescente, e cada linha mostra uma metacaracterística em função da prevalência real.",
        "A estimativa do EM e a média dos escores crescem quase linearmente com a prevalência. Já a variância tem um máximo na faixa central, e um regressor baseado em árvores consegue aproveitar isso, enquanto uma correção linear não consegue.",
        "E, no dataset difícil, as curvas dos batches de treinamento e de teste se separam.",
    ]),
    dict(id="res-stacking", sec="res", titulo="O MRQ funciona como um stacking no nível do batch", seg=55, fala=[
        f"Nos {F('BinBases')} datasets binários, a prevalência explica praticamente toda a variação da estimativa do EM e da média dos escores, e muito pouco da diferença entre as metades do batch.",
        f"No regressor, a metacaracterística mais importante foi a média dos escores no 4MF e a estimativa do EM no EM1 e no SEN, com importância de {F('ImpEmqTopVal')} no EM1 e de {F('ImpSenTopVal')} no SEN.",
        "Isso mostra como o MRQ funciona nas melhores configurações. O regressor parte da estimativa do EM e a combina com as outras metacaracterísticas do batch, e é por isso que dizemos que ele funciona como um stacking no nível do batch.",
    ]),
    dict(id="limitacoes", sec="res", titulo="Os resultados parciais têm limitações", seg=55, fala=[
        "Esses resultados têm limitações. O protocolo cobre apenas a mudança na probabilidade a priori, e todos os métodos usam a regressão logística como classificador base.",
        "Os conjuntos de referência diferem entre os cenários, e o FM teve o pior rank médio, ao contrário do que relatam Schumacher e colegas.",
        "Além disso, a configuração principal foi escolhida com os mesmos batches de teste, o que é um viés de seleção a favor do MRQ. E a perturbação do SEN não teve efeito na implementação avaliada.",
    ]),
    dict(id="conclusao-hipotese", sec="cons", titulo="A hipótese se sustenta no multiclasse, mas não no binário", seg=55, fala=[
        "Voltando à hipótese. No binário, o MRQ-EM1 não teve erro significativamente diferente do da melhor referência, o EMQ.",
        "No multiclasse, ele teve erro significativamente menor que o do EMQ pelo teste de Wilcoxon, embora o Nemenyi não separe os dois, e esse resultado se manteve sem os datasets quase duplicados.",
        "Portanto, os resultados sustentam a hipótese no cenário multiclasse, mas não no binário. E, como a configuração foi escolhida com os mesmos batches de teste, essas conclusões estão sujeitas a viés de seleção.",
    ]),
    dict(id="objetivos-status", sec="cons", titulo="Os três objetivos específicos já têm resultados", seg=45, fala=[
        "Quanto aos objetivos específicos, o MRQ já está formalizado, os três conjuntos de metacaracterísticas e os três regressores foram comparados na ablação, e a comparação com as referências foi feita nos dois cenários, com protocolo pareado.",
        "O que falta é dar validade a essas escolhas. Para isso, precisamos escolher a configuração só com dados de treinamento, testar regressores de outras famílias e confirmar os resultados com novas sementes.",
    ]),
    dict(id="proximos", sec="cons", titulo="Os próximos passos começam pelo viés de seleção", seg=55, fala=[
        "Por isso, o primeiro dos próximos passos é escolher a configuração do MRQ só com os dados de treinamento e confirmar os resultados com novas sementes.",
        "Depois, queremos estudar quais metacaracterísticas e quais regressores determinam o desempenho, incluindo regressores de outras famílias, e entender em que condições o MRQ reduz ou aumenta o erro, olhando para a prevalência real, para a dificuldade do dataset e para o desajuste entre os batches de treinamento e de teste.",
        "Também pretendemos avaliar o SEN com a perturbação aplicada a cada classe, medir o custo computacional e ver como o MRQ reage ao tamanho do batch, ao número de batches de treinamento e ao classificador base.",
    ]),
    dict(id="contribuicoes", sec="cons", titulo="Três contribuições são esperadas", seg=45, fala=[
        "Esperamos três contribuições. A primeira é um quantificador formulado como regressão no nível do batch sobre metacaracterísticas da distribuição de escores, treinado só com batches do conjunto de treinamento e com regressores de uso corrente.",
        "A segunda é uma avaliação experimental frente a quantificadores clássicos e recentes, nos cenários binário e multiclasse, com protocolo pareado e testes estatísticos.",
        "E a terceira são evidências sobre quais metacaracterísticas e regressores determinam o desempenho, incluindo o papel da estimativa do EM. Também está prevista a submissão de pelo menos um artigo.",
    ]),
    dict(id="cronograma", sec="crono", titulo="O cronograma leva à defesa até 25/07/2027", seg=40, fala=[
        "O cronograma distribui as atividades até a defesa, que tem como prazo vinte e cinco de julho de dois mil e vinte e sete.",
        "Até dezembro, esperamos consolidar os resultados experimentais. A revisão bibliográfica segue até maio, e o estudo dos próximos passos, até fevereiro.",
        "Entre janeiro e março, pretendemos escrever e submeter o artigo, de fevereiro a junho, escrever a dissertação, e entre junho e julho, preparar a defesa.",
    ]),
    dict(id="final", sec="crono", titulo="Considerações finais", seg=35, fala=[
        "Para concluir, o MRQ estima a prevalência por regressão no nível do batch, sobre metacaracterísticas da distribuição dos escores, usando batches do próprio treinamento.",
        "A estimativa do EM é a metacaracterística que mais pesa, e por isso o MRQ funciona como um stacking no nível do batch.",
        "A hipótese se sustenta no multiclasse, mas não no binário, e o próximo passo é escolher a configuração só com dados de treinamento. Obrigado, e fico à disposição para as perguntas da banca.",
    ]),
]


# o cronograma do roteiro precisa bater com o CSV
_ativ = {a: v for a, v in CRONOGRAMA}
assert _ativ["Consolidação dos resultados experimentais"] == [1, 1, 0, 0, 0, 0, 0, 0, 0]
assert _ativ["Revisão bibliográfica contínua"] == [1, 1, 1, 1, 1, 1, 1, 0, 0]
assert _ativ["Estudo dos próximos passos e linhas de estudo"] == [1, 1, 1, 1, 0, 0, 0, 0, 0]
assert _ativ["Redação e submissão de artigo científico"] == [0, 0, 1, 1, 1, 0, 0, 0, 0]
assert _ativ["Redação da dissertação"] == [0, 0, 0, 1, 1, 1, 1, 1, 0]
assert _ativ["Preparação e defesa da dissertação (até 25/07/2027)"] == [0, 0, 0, 0, 0, 0, 0, 1, 1]

APENDICE = [
    dict(id="a-tabela1", titulo="Tabela 1: AE médio e rank médio por método",
         uso="Se pedirem os números exatos de cada método nos dois cenários."),
    dict(id="a-wilcoxon", titulo="Wilcoxon: MRQ-EM1 (GBR) contra cada referência",
         uso="Se perguntarem sobre a significância par a par e a correção de Holm."),
    dict(id="a-ablacao", titulo="Ablação: as nove configurações",
         uso="Se perguntarem por uma configuração específica, como a MRQ-SEN (GBR)."),
    dict(id="a-classes", titulo="Número de classes e dificuldade do dataset",
         uso="Se perguntarem se o desempenho depende do número de classes ou da dificuldade."),
    dict(id="a-sen", titulo="Por que a perturbação do SEN não teve efeito",
         uso="Se pedirem para explicar o defeito da perturbação."),
    dict(id="a-desajuste", titulo="Desajuste entre batches de treinamento e de teste",
         uso="Se perguntarem quando o MRQ erra mais que o EMQ."),
    dict(id="a-equacoes", titulo="Equações de CC, PCC e ACC",
         uso="Se pedirem a formulação dos métodos de contagem."),
    dict(id="a-ambiente", titulo="Implementação e ambiente",
         uso="Se perguntarem sobre bibliotecas, máquina e reprodutibilidade."),
]

# ------------------------------------------------------------------
# perguntas prováveis (A: muito prováveis; B: prováveis; C: difíceis)
# ------------------------------------------------------------------
QA = [
    dict(id="grade", nivel="A",
         q="O regressor não acaba aprendendo as prevalências exatas usadas no teste?",
         a="Não. Os batches de treinamento do MRQ são sorteados com um gerador independente do usado no teste. No binário, a prevalência é sorteada uniformemente entre zero e um, e não na grade do APP, e no multiclasse usamos outro UPP, com outra semente. Assim, o regressor não vê as prevalências exatas dos batches de teste.",
         nota="Seção 3.2 do texto. Se insistirem: uma versão anterior do experimento usava a mesma semente nos dois sorteios; isso foi corrigido, e os resultados da quali já são da versão corrigida (exp_056)."),
    dict(id="meta", nivel="A",
         q="Onde está o meta-aprendizado? Se a estimativa do EM tem importância perto de um, o MRQ não é só uma recalibração do EM?",
         a="Em boa parte, sim. Nas melhores configurações, o regressor parte da estimativa do EM e a corrige com as outras metacaracterísticas, aprendendo com batches do próprio treinamento. O meta-aprendizado está na descrição de cada batch por metacaracterísticas e no uso da saída de um quantificador como entrada do regressor, como no stacking. Separar o ganho do regressor do ganho do EM é justamente um dos próximos passos, quando formos estudar quais metacaracterísticas determinam o desempenho.",
         nota=f"Importância no RF: estimativa do EM {T('ImpEmqTopVal')} no EM1 e {T('ImpSenTopVal')} no SEN. Formalmente, aprender com batches é uma regressão sobre distribuições (Szabó et al., 2016). Uma comparação útil seria uma correção simples da estimativa do EM: proponha ao orientador antes de prometer."),
    dict(id="selecao", nivel="A",
         q="Como a configuração principal foi escolhida? Isso não favorece o MRQ?",
         a="Foi a de menor rank médio entre as nove, na média dos dois cenários, e a escolha usou os mesmos batches de teste. Isso é um viés de seleção a favor do MRQ, e nós declaramos isso no texto. Por isso, o primeiro dos próximos passos é escolher a configuração só com dados de treinamento e confirmar os resultados com novas sementes.",
         nota="Seções 3.2, 4 e 5. Não discuta: concorde e mostre o plano."),
    dict(id="nemenyi-wilcoxon", nivel="A",
         q="No multiclasse, o Nemenyi não separa o MRQ do EMQ, mas o Wilcoxon separa. Qual dos dois vale?",
         a="Os dois valem, mas respondem a perguntas diferentes. O Nemenyi compara todos os métodos ao mesmo tempo pelos ranks médios e é conservador, além de depender do conjunto de métodos comparados. Já o Wilcoxon compara pares, com a correção de Holm para as oito comparações. Por isso relatamos os dois. Pelo Wilcoxon, o MRQ tem erro menor que o do EMQ, e pelo Nemenyi, a diferença não é significativa.",
         nota="Benavoli et al. (2016) mostram a dependência do pós-teste em relação ao conjunto comparado. O Wilcoxon vale para cada par e não ordena os métodos entre si."),
    dict(id="binario", nivel="A",
         q="No binário a hipótese não se confirmou. Isso não enfraquece o trabalho?",
         a="É um resultado, e não uma falha. No binário, o EMQ já é muito forte, porque é consistente sob mudança na probabilidade a priori, e o MRQ empata com ele. A vantagem aparece no multiclasse. O próximo passo é entender em que condições o MRQ reduz ou aumenta o erro, relacionando o desempenho à prevalência real, à dificuldade do dataset e ao desajuste entre os batches.",
         nota=f"Binário: {T('BinPrincipalVit')} vitórias e {T('BinPrincipalDer')} derrotas contra o EMQ; p ajustado = {T('BinPrincipalPHolm')}."),
    dict(id="duplicados", nivel="A",
         q="Há datasets quase duplicados no multiclasse. O resultado não depende deles?",
         a=f"Testamos isso. Retirando os {F('McDedupFora')} datasets quase duplicados, que são versões de digits, letter, fashion-mnist e das avaliações da Amazon, restam {F('McDedupN')}. Neles, o MRQ-EM1 com gradient boosting teve rank médio de {F('McDedupPrincipalRank')}, a melhor referência passou a ser o EMQ-BCTS, e a diferença continuou significativa pelo Wilcoxon.",
         nota=f"Sem as duplicatas: rank {T('McDedupPrincipalRank')} contra {T('McDedupMelhorBaseRank')} do EMQ-BCTS; p ajustado = {T('McDedupPHolm')}."),
    dict(id="classes", nivel="A",
         q="O desempenho do MRQ depende do número de classes?",
         a=f"Não encontramos associação. A correlação de Spearman entre o número de classes e a razão entre o erro do MRQ e o do EMQ foi de {falar_texto(('−' if SPEAR[0][0] < 0 else '') + f'{abs(SPEAR[0][0]):.2f}'.replace('.', ','))}, sem significância, e continua sem significância quando tiramos os datasets quase duplicados.",
         nota=f"Spearman {SPEAR[0][0]:.2f} (p = {SPEAR[0][1]:.3f}); sem duplicatas {SPEAR[1][0]:.2f} (p = {SPEAR[1][1]:.3f}). O erro absoluto bruto cai com o número de classes para todos os métodos, porque é uma média sobre as classes; por isso a comparação usa ranks por dataset.".replace(".", ",", 0)),
    dict(id="figura4", nivel="A",
         q="Na figura por prevalência, a vantagem do MRQ vem só das prevalências extremas?",
         a=f"A vantagem relativa é maior perto de zero e de um. Nas prevalências extremas, o erro médio foi {F('BinDifExt')} que o do EMQ, e na faixa central foi {F('BinDifMeio')}. Mas isso é descritivo, sem teste por faixa. E, exatamente na prevalência zero, o MRQ erra menos em só {F('BinParMin')} dos datasets.",
         nota="O orientador avisou que essa figura vai gerar perguntas. Leia o gráfico em voz alta: abaixo de zero, o MRQ erra menos; o número acima de cada caixa é a porcentagem de datasets em que ele erra menos."),
    dict(id="sen", nivel="A",
         q="Por que a perturbação do SEN não teve efeito?",
         a="Foi um defeito de implementação. A perturbação multiplicava as prevalências de treinamento de todas as classes pelo mesmo fator e depois as normalizava para somar um, o que as devolvia aos valores originais. Por exemplo, zero vírgula três e zero vírgula sete, aumentados em dez por cento, viram zero vírgula trinta e três e zero vírgula setenta e sete, e, divididos pela soma, voltam a zero vírgula três e zero vírgula sete. Na prática, o SEN é a estimativa do EM mais a variação entre as metades do batch. A correção, que perturba cada classe separadamente, está nos próximos passos.",
         nota="Seção 3.1 e Apêndice D. Está também no slide de reserva A5."),
    dict(id="mrq-smq", nivel="A",
         q="Qual a diferença entre o MRQ e o seu trabalho anterior, o SMQ?",
         a="O SMQ aprende com distribuições de escores sintéticas e descreve cada batch pelos quatro momentos dos escores. Já o MRQ aprende com batches sorteados do próprio conjunto de treinamento, com escores out-of-fold, e acrescenta descritores derivados do EM. O conjunto 4MF do MRQ usa exatamente os descritores do SMQ, o que permite comparar as duas ideias.",
         nota="Seção 2.3 do texto. Descreva o método do SMQ, mas evite citar os números de resultado do artigo do IBERAMIA até resolver a questão da codificação dos rótulos que encontramos no exp_040."),
    dict(id="hipoteses", nivel="A",
         q="O que quer dizer que o erro depende das hipóteses que cada método faz sobre a distribuição dos escores?",
         a="Cada quantificador agregativo transforma os escores em prevalência de um jeito, e cada jeito supõe alguma coisa sobre esses escores. O ACC e o PACC supõem que as taxas de acerto do classificador, estimadas no treinamento por validação cruzada, continuam valendo no batch de teste. O EM supõe que os escores são probabilidades calibradas, e foi por isso que Alexandari e colegas o combinaram com uma calibração. Já o DyS e o KDEy supõem que os escores do batch são uma mistura das distribuições de cada classe vistas no treinamento, e dependem de como essas distribuições são representadas, por histogramas ou por densidades. Então, com os mesmos escores, um método pode errar pouco e outro errar muito, conforme as suposições dele valham ou não para aqueles escores.",
         nota="Slide 5, constatação (iii), e Seção 2.2 do texto. Exemplos para dar se pedirem: a correção do ACC divide por tpr − fpr (Equação 2), então um classificador fraco amplifica o erro; o EM com escores mal calibrados (Alexandari et al., 2020); histogramas que, no multiclasse, perdem a informação conjunta entre as classes, o que levou o KDEy-ML a usar densidades (Moreo et al., 2025). Se perguntarem qual é a hipótese do MRQ: que os batches de treinamento, com escores out-of-fold, se parecem com os de teste (o desajuste está no slide A6)."),
    dict(id="lr", nivel="B",
         q="Por que a regressão logística como classificador base?",
         a="Para que as diferenças venham do método de quantificação. Todos os métodos, com exceção do PWK, usam o mesmo classificador e os mesmos escores. A regressão logística é um classificador de uso corrente e produz probabilidades, que os métodos probabilísticos e o EM usam. Avaliar outros classificadores base está nos próximos passos, na análise de sensibilidade.",
         nota="Seção 3.2. A sensibilidade ao classificador base está na Seção 5."),
    dict(id="ae", nivel="B",
         q="Por que usar só o erro absoluto?",
         a="Porque é a medida mais usada na literatura, e na análise axiomática de Sebastiani, o erro absoluto e o erro absoluto relativo se destacam como as mais adequadas. Além disso, o erro absoluto é definido em batches com prevalência zero ou um, que aparecem no APP, enquanto o erro relativo não é definido quando a prevalência real é zero, e a divergência de Kullback-Leibler não é definida quando a estimada é zero e a real não.",
         nota="Seção 2.1 (Equação 3)."),
    dict(id="duas-config", nivel="B",
         q="Por que comparar só duas das nove configurações com as referências?",
         a="Porque, com as nove no mesmo ranking, as referências perderiam posições para variantes de um mesmo modelo, e o resultado do MRQ ficaria inflado. Incluímos a melhor e a pior configuração para mostrar a distância entre a melhor e a pior escolha, e comparamos as nove entre si numa ablação à parte.",
         nota=f"A pior configuração, {PIOR}, ficou atrás de 4 das 8 referências no binário e de 3 no multiclasse."),
    dict(id="oof", nivel="B",
         q="Por que usar escores out-of-fold nos batches de treinamento?",
         a="Porque os escores de um classificador nos próprios exemplos de treinamento são otimistas, afinal ele já viu esses exemplos. Com a validação cruzada, cada exemplo recebe o escore de um modelo que não o viu, e então os batches de treinamento se parecem com os batches de teste. Para os batches de teste, o classificador é treinado com todo o conjunto de treinamento.",
         nota=f"Até {T('KFolds')} partições (Seção 3.1)."),
    dict(id="fm", nivel="B",
         q="Por que o FM ficou em último, se Schumacher e colegas o colocam entre os melhores?",
         a="Ainda não sabemos explicar. Pode ser a implementação ou a configuração usada na biblioteca. Declaramos isso como limitação no texto, e a verificação está entre os próximos passos de consolidação dos resultados.",
         nota="Seção 4.5 (limitações)."),
    dict(id="tamanho", nivel="B",
         q=f"Por que batches de {F('TamLote')} exemplos? E se o tamanho do batch mudar?",
         a=f"{F('TamLote').capitalize()} é o tamanho dos batches de teste, e os batches de treinamento do MRQ seguem o mesmo tamanho. A literatura mostra que o tamanho do batch afeta o desempenho dos quantificadores, então a sensibilidade do MRQ ao tamanho do batch e ao número de batches de treinamento está nos próximos passos.",
         nota="Maletzke et al. (2020) mostram a importância do tamanho do batch de teste."),
    dict(id="regressor", nivel="B",
         q="Por que o gradient boosting foi melhor que as florestas no multiclasse?",
         a="O resultado da ablação mostra que, no multiclasse, a escolha do regressor pesou mais que a do conjunto de metacaracterísticas, com vantagem do gradient boosting, que é ajustado separadamente para cada classe. Ainda não temos uma explicação testada, e estudar quais regressores determinam o desempenho, incluindo outras famílias, é um dos próximos passos.",
         nota=f"Rank médio por regressor no multiclasse: RF {T('McAblRankRf')}, ET {T('McAblRankEt')}, GBR {T('McAblRankGbr')}."),
    dict(id="soma", nivel="B",
         q="Como o MRQ garante que as prevalências somem um?",
         a="A saída do regressor é cortada no intervalo de zero a um e normalizada pela soma, como na Equação 7. Se todas as saídas forem zero, usamos a distribuição uniforme. Assim, a estimativa fica sempre no simplex.",
         nota="Seção 3.1, Equação 7."),
    dict(id="naoagreg", nivel="B",
         q="Por que não comparou com métodos não agregativos, como a HistNetQ?",
         a="Porque a comparação avalia formas de estimar a prevalência a partir das predições de um mesmo classificador. O MRQ é agregativo, como todas as referências, e a HistNetQ não parte das predições de um classificador, por isso ficou fora dessa comparação.",
         nota="Seção 3.2."),
    dict(id="em-forte", nivel="B",
         q="Por que o EMQ é uma referência tão difícil de superar?",
         a="Porque, sob mudança na probabilidade a priori, o EM é consistente no sentido de Fisher, ou seja, com escores calibrados, ele converge para a prevalência correta. E esse é exatamente o cenário deste trabalho. Não por acaso, a estimativa do EM é a metacaracterística que o MRQ mais usa.",
         nota="Tasche (2017); Alexandari et al. (2020)."),
    dict(id="shift", nivel="B",
         q="E se a mudança não for na probabilidade a priori?",
         a="Não avaliamos esse caso. O protocolo cobre apenas a mudança na probabilidade a priori, que é a hipótese dos métodos de referência. Sob mudança de covariáveis ou de conceito, esses métodos podem falhar, e o MRQ também. Isso está declarado como limitação.",
         nota="Seção 2.1 e limitações."),
    dict(id="custo", nivel="C",
         q="Qual é o custo computacional do MRQ?",
         a="Ainda não medimos de forma sistemática. O treinamento exige gerar escores out-of-fold, sortear cerca de mil batches, extrair as metacaracterísticas, o que inclui rodar o EM em cada batch, e ajustar o regressor. Na aplicação, o custo é o de uma rodada do EM mais uma predição do regressor. Medir o custo está nos próximos passos.",
         nota="Seção 5."),
    dict(id="outras-familias", nivel="C",
         q="Quais regressores de outras famílias você pretende testar?",
         a="A ideia é sair das árvores, por exemplo com modelos lineares regularizados ou redes neurais pequenas, para ver se o ganho vem da estimativa do EM ou do regressor. A lista ainda vai ser definida com o orientador.",
         nota="Decisão científica: proponha, não prometa."),
    dict(id="datasets-externos", nivel="C",
         q=f"De onde vêm os {F('McBasesLocais')} datasets externos do multiclasse?",
         a=f"Foram cedidos por um pesquisador da área de quantificação, e {F('McBasesOpenML')} deles são identificados pelo número do repositório OpenML. Os outros {F('McBasesQuapy')} vêm do QuaPy.",
         nota="Seção 3.2."),
    dict(id="contribuicao", nivel="C",
         q="Qual é a contribuição original do trabalho?",
         a="É um quantificador que estima a prevalência por regressão no nível do batch, sobre metacaracterísticas explícitas da distribuição dos escores, treinado só com batches do próprio conjunto de treinamento. Junto com ele, vêm uma avaliação pareada nos cenários binário e multiclasse e evidências sobre o papel da estimativa do EM.",
         nota="Seção 5."),
    dict(id="cronograma", nivel="C",
         q="O cronograma é realista até julho de 2027?",
         a="Acreditamos que sim. Os experimentos principais já estão prontos, e o que falta é consolidá-los com a configuração escolhida só no treinamento, o que cabe até dezembro. A partir de janeiro, o foco passa para o artigo e a dissertação, com a defesa até vinte e cinco de julho de dois mil e vinte e sete.",
         nota="Seção 6, Tabela 2."),
    dict(id="relevancia", nivel="C",
         q="Por que a quantificação é relevante, se basta classificar bem?",
         a="Porque mesmo um bom classificador produz contagens enviesadas quando a proporção das classes muda, como no exemplo do slide, em que a contagem quase triplica a prevalência real. Em muitas aplicações, o que interessa é só o total, como em pesquisas de opinião, epidemiologia e ecologia, e não o rótulo de cada exemplo.",
         nota="Seção 1 e o exemplo do slide 4."),
]

FRASES = [
    ("Obrigado pela pergunta.", "Ganha dois segundos e acalma."),
    ("Se eu entendi bem, a pergunta é se…, certo?", "Repita a pergunta com suas palavras; confirma o entendimento."),
    ("Esse ponto está no texto, na seção…", "Mostra domínio do documento."),
    ("É um ponto justo. No trabalho atual, isso ainda não foi avaliado, e está nos próximos passos.", "Para limitações reais; não invente resultado."),
    ("Não tenho esse número de cabeça, mas posso enviá-lo depois.", "Nunca invente um número."),
    ("Resumindo, …", "Para fechar uma resposta que ficou longa."),
]

NUMEROS = [
    ("Quantos datasets em cada cenário?", f"Binário: {T('BinBases')} (UCI, via QuaPy). Multiclasse: {T('McBases')} ({T('McBasesQuapy')} do QuaPy e {T('McBasesLocais')} externos, {T('McBasesOpenML')} do OpenML), de {T('McCMin')} a {T('McCMax')} classes."),
    ("Repetições e partição?", f"{T('NRep')} repetições; partição estratificada {T('PropTreino')}/{T('PropTeste')}, semente {T('Semente')} + r."),
    ("Batches de teste?", f"Binário: APP, {T('NPrevAPP')} prevalências × {T('RepPorPontoBin')} = {T('NLotesBin')} batches. Multiclasse: UPP, {T('NLotesTesteMc')} batches. Sempre {T('TamLote')} exemplos."),
    ("Batches de treinamento do MRQ?", f"Binário: {T('NLotesBin')}, prevalência uniforme em [0, 1]. Multiclasse: {T('NLotesCalMc')} do UPP, outra semente. Gerador independente do teste."),
    ("Regressores e hiperparâmetros?", f"RF e ET: {T('NArvores')} árvores, mínimo de {T('MinFolha')} exemplos por folha. GBR: {T('NEstGBR')} estágios, um modelo por classe."),
    ("Binário: ranks médios principais?", f"MRQ-EM1 (GBR) {T('BinPrincipalRank')}; EMQ {T('BinMelhorBaseRank')}; CD = {T('BinCD')}."),
    ("Binário: comparação pareada com o EMQ?", f"{T('BinPrincipalVit')} vitórias e {T('BinPrincipalDer')} derrotas; Wilcoxon-Holm p = {T('BinPrincipalPHolm')} (não significativo)."),
    ("Multiclasse: ranks médios principais?", f"MRQ-EM1 (GBR) {T('McPrincipalRank')}; EMQ {T('McMelhorBaseRank')}; CD = {T('McCD')}."),
    ("Multiclasse: comparação pareada com o EMQ?", f"{T('McPrincipalVit')} vitórias e {T('McPrincipalDer')} derrotas; Wilcoxon-Holm {p_txt(WM['EMQ']['p_holm'])} (significativo)."),
    ("Multiclasse sem os datasets quase duplicados?", f"{T('McDedupN')} datasets; MRQ-EM1 (GBR) {T('McDedupPrincipalRank')}; melhor referência {T('McDedupMelhorBase')} {T('McDedupMelhorBaseRank')}; p = {T('McDedupPHolm')}."),
    ("AE médio da configuração principal e do EMQ?", f"Binário: {T('BinPrincipalAE')} × {T('BinMelhorBaseAE')}. Multiclasse: {T('McPrincipalAE')} × {T('McMelhorBaseAE')}."),
    ("Erro por prevalência (binário)?", f"Extremos: {T('BinAEExtProp')} × {T('BinAEExtBase')} ({T('BinDifExt')}). Centro: {T('BinAEMeioProp')} × {T('BinAEMeioBase')} ({T('BinDifMeio')})."),
    ("Ablação: rank médio por conjunto?", f"Binário: 4MF {T('BinAblRankMom')}, EM1 {T('BinAblRankEmq')}, SEN {T('BinAblRankSen')}. Multiclasse: 4MF {T('McAblRankMom')}, EM1 {T('McAblRankEmq')}, SEN {T('McAblRankSen')}."),
    ("Ablação: rank médio por regressor?", f"Binário: RF {T('BinAblRankRf')}, ET {T('BinAblRankEt')}, GBR {T('BinAblRankGbr')}. Multiclasse: RF {T('McAblRankRf')}, ET {T('McAblRankEt')}, GBR {T('McAblRankGbr')}."),
    ("Importância no RF da metacaracterística principal?", f"4MF: média dos escores {T('ImpMomTopVal')}. EM1: estimativa do EM {T('ImpEmqTopVal')}. SEN: estimativa do EM {T('ImpSenTopVal')}."),
    ("Prazo da defesa?", "25/07/2027."),
]

CONCEITOS = [
    ("O que é quantificação?", "Estimar a prevalência de cada classe em um batch de exemplos não rotulados; a saída é um vetor no simplex (valores não negativos que somam 1)."),
    ("Mudança na probabilidade a priori?", "P_te(y) ≠ P_tr(y), com P_te(x | y) = P_tr(x | y): muda a proporção das classes, não a distribuição dos atributos dentro de cada classe."),
    ("Mudança de covariáveis e de conceito?", "Covariáveis: muda P(x) e se mantém P(y | x). Conceito: muda a relação entre atributos e classes. O trabalho avalia só a mudança na probabilidade a priori."),
    ("Por que o CC é enviesado?", "A contagem é TPR·p + FPR·(1 − p): os falsos positivos da classe maior inflam a menor (5% vira 14% no exemplo)."),
    ("ACC e PACC?", "Corrigem CC e PCC pelas taxas de acerto do classificador (tpr e fpr), estimadas por validação cruzada; no multiclasse, resolvem um sistema linear com a matriz de confusão."),
    ("EMQ?", "Algoritmo EM de Saerens et al. (2002): parte das prevalências de treinamento, reajusta os escores à prevalência estimada e recalcula a média até convergir."),
    ("EMQ-BCTS?", "EM combinado à calibração com correção de viés (bias-corrected temperature scaling) de Alexandari et al. (2020)."),
    ("DyS e KDEy-ML?", "Correspondência de distribuições: procuram a mistura das distribuições de escores das classes mais parecida com a do batch; o KDEy-ML usa densidades multivariadas por núcleos e máxima verossimilhança."),
    ("APP e UPP?", "APP: prevalência da classe positiva fixada numa grade (0; 0,05; …; 1). UPP: vetores de prevalência sorteados uniformemente no simplex."),
    ("Erro absoluto (AE)?", "Média, sobre as classes, das diferenças absolutas entre a prevalência estimada e a real; definido mesmo com prevalência 0 ou 1."),
    ("Teste de Friedman e correção de Iman-Davenport?", "Friedman: compara os ranks médios de vários métodos em vários datasets (hipótese nula: desempenho equivalente). Iman-Davenport: versão com distribuição F, menos conservadora."),
    ("Nemenyi e diferença crítica?", "Pós-teste: dois métodos diferem se a diferença de rank médio supera a diferença crítica (CD); no diagrama, barras unem métodos que o teste não distingue."),
    ("Wilcoxon com correção de Holm?", "Teste pareado de postos sinalizados entre dois métodos, um valor por dataset; Holm corrige para as várias comparações. Vale para cada par; não ordena os métodos."),
    ("Meta-aprendizado: metaexemplo, metacaracterística, meta-alvo?", "Metaexemplo descreve uma tarefa; metacaracterísticas são medidas dessa tarefa; meta-alvo é o que o metamodelo prevê. No MRQ: batch, medidas dos escores, vetor de prevalências."),
    ("Stacking?", "As predições de modelos de nível 0, feitas em exemplos que eles não viram, são a entrada de um modelo de nível 1 (Wolpert, 1992)."),
    ("Escores out-of-fold?", "Escores obtidos por validação cruzada: cada exemplo recebe o escore de um modelo que não o viu no treinamento."),
    ("Conjuntos 4MF, EM1 e SEN?", "4MF: média, variância, assimetria e curtose dos escores de cada classe (4c). EM1: estimativa do EM, deslocamento em relação ao treino e iterações (c + 2). SEN: EM + variação entre metades + perturbações (7c + 3; perturbação sem efeito)."),
    ("Viés de seleção, aqui?", "A configuração principal foi escolhida com os mesmos batches de teste usados para avaliá-la; o próximo passo é escolher só com dados de treinamento."),
]

PLANO = [
    ("Primeiro dia", [
        ("p1a", "Ler o roteiro inteiro em voz alta duas vezes, com os slides abertos."),
        ("p1b", "Ouvir o roteiro uma vez (botão Ouvir, aba Roteiro)."),
        ("p1c", "Primeira sessão de cartões: uns 40 novos."),
        ("p1d", "Definir a data da qualificação em Ajustes."),
    ]),
    ("Dias seguintes", [
        ("p2a", "Cartões todos os dias, respondendo em voz alta."),
        ("p2b", "Seções 1 a 3 no modo Iniciais até sair sem olhar; depois, 4 a 6."),
        ("p2c", "Um ensaio cronometrado por dia: o alvo fica entre 20 e 30 minutos."),
        ("p2d", "Responder em voz alta todas as perguntas A, sem olhar."),
        ("p2e", "Gravar um ensaio e ouvir onde travou."),
    ]),
    ("Véspera", [
        ("p3a", "Às 19h todos os cartões vencem: faça a revisão completa."),
        ("p3b", "Dois ensaios completos, um deles com alguém fazendo perguntas."),
        ("p3c", "Perguntas B e C em voz alta."),
        ("p3d", "Separar o PDF dos slides em pendrive e na nuvem, adaptador e o texto impresso."),
        ("p3e", "Dormir pelo menos sete horas."),
    ]),
    ("Dia da qualificação", [
        ("p4a", "Falar só a abertura e o fechamento uma vez."),
        ("p4b", "Revisar os cartões de números."),
        ("p4c", "Chegar cedo, testar projetor e passador."),
        ("p4d", "Respirar: quatro segundos inspirando, seis expirando."),
    ]),
]

# palavras que o reconhecimento de voz erra mesmo quando ditas corretamente
# (siglas, nomes e estrangeirismos): não contam na nota da resposta falada
IGNORAR = ["mrq", "em", "emq", "bcts", "gbr", "rf", "et", "cc", "pcc", "acc", "pacc", "dys", "kdey", "ml", "fm",
           "pwk", "app", "upp", "ae", "sen", "4mf", "em1", "mf", "quapy", "openml", "uci", "cd", "mlq", "quanet",
           "histnetq", "rq", "smq", "pgeec", "unioeste", "julio", "cesar", "riveros", "cardus", "willian",
           "zalewski", "batch", "batches", "dataset", "datasets", "stacking", "gradient", "boosting", "out", "of",
           "fold", "rank", "ranks", "sebastiani", "fisher", "alexandari", "schumacher", "nemenyi", "friedman",
           "iman", "davenport", "wilcoxon", "holm", "saerens", "maletzke", "forman", "tpr", "fpr", "spearman",
           "a", "o", "e", "de", "da", "do", "em", "um", "uma", "os", "as", "no", "na", "que", "se", "ao", "à"]


def roteiro_texto(s):
    return " ".join(s["fala"])


def contar_palavras():
    return sum(len(roteiro_texto(s).split()) for s in SLIDES)


if __name__ == "__main__":
    print("palavras:", contar_palavras(), "segundos-alvo:", sum(s["seg"] for s in SLIDES))
    for s in SLIDES:
        print(f"{s['id']:22s} {len(roteiro_texto(s).split()):4d} palavras  {s['seg']:3d} s")
