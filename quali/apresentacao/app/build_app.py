# -*- coding: utf-8 -*-
"""App de estudo da qualificação (FSRS, roteiro, perguntas, voz em português).

Parte do template do app do IBERAMIA (app/template_base.html), aplica as
mudanças para o português e monta os cartões a partir de ../conteudo.py.

Uso: python build_app.py <saida.html>
"""
import html
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import conteudo as K  # noqa: E402
from conteudo import T  # noqa: E402

TEMPLATE = os.path.join(AQUI, "template_base.html")  # cópia do template do app do IBERAMIA


def e(s):
    return html.escape(s, quote=False)


SEC_APP = {"intro": "intro", "fund": "intro", "met": "method", "res": "results", "cons": "intro", "crono": "intro", None: "intro"}

DICAS = {
    "capa": "Abertura: olhe para a banca, não para a tela.",
    "roteiro": "Aponte rapidamente para as seis partes.",
    "quantificacao": "Aponte para o batch sem rótulos e para a barra de prevalências.",
    "cc": "Aponte para as barras de 5% e 14%.",
    "constatacoes": "Uma frase por cartão: (i), (ii), (iii).",
    "lacuna": "Percorra a tabela de cima para baixo e pare na linha do MRQ.",
    "hipotese": "Fale devagar: é a frase mais importante da apresentação.",
    "objetivos": "Objetivo geral primeiro; depois os três específicos.",
    "avaliacao": "APP à esquerda, UPP à direita (aponte um ponto perto de um vértice), AE embaixo.",
    "referencias": "Percorra a tabela de cima para baixo, uma família por linha.",
    "em": "Aponte para a equação só de passagem; o importante é a frase de baixo.",
    "meta": "Leia a tabela pela coluna do MRQ.",
    "mrq": "Percorra o diagrama: linha de cima (treino), linha de baixo (teste).",
    "metacaracteristicas": "Uma linha da tabela por conjunto; termine nos regressores.",
    "protocolo": "Diga a última frase com ênfase: o gerador é independente.",
    "analise": "Fluxo à esquerda; comparação principal e ablação à direita.",
    "res-binario": "Aponte para a barra que une MRQ-EM1 (GBR) e EMQ no diagrama.",
    "res-multiclasse": "Mesma leitura do binário; destaque o resultado sem duplicatas.",
    "res-ranks": "Aponte para as caixas do MRQ-EM1 (GBR) nos dois painéis.",
    "res-prevalencia": "Explique os eixos antes dos números: abaixo de zero, o MRQ erra menos.",
    "res-ablacao": "No mapa, quanto mais escura a célula, menor o rank; compare as linhas EM1 e SEN com a do 4MF.",
    "res-features": "Uma coluna por dataset; uma linha por metacaracterística.",
    "res-stacking": "Barras à esquerda; importância à direita; frase do stacking embaixo.",
    "limitacoes": "Fale com calma: admitir limitações conta a seu favor.",
    "conclusao-hipotese": "Binário à esquerda, multiclasse à direita; termine no viés de seleção.",
    "objetivos-status": "Leia a coluna do que falta.",
    "proximos": "O primeiro passo é o mais importante.",
    "contribuicoes": "Três itens; feche com o artigo.",
    "cronograma": "Percorra as barras de cima para baixo.",
    "final": "Fale devagar e espere as perguntas em silêncio.",
}

PRON = [("MRQ", "ême-érre-quê"), ("EM / EMQ", "ê-ême / ê-ême-quê"), ("EMQ-BCTS", "ê-ême-quê bê-cê-tê-ésse"),
        ("GBR / RF / ET", "gê-bê-érre / érre-éfe / ê-tê"), ("4MF / EM1 / SEN", "quatro-ême-éfe / ê-ême-um / ésse-ê-ene"),
        ("APP / UPP", "a-pê-pê / u-pê-pê"), ("AE / CD", "a-ê (erro absoluto) / cê-dê (diferença crítica)"),
        ("batch / batches", "bétch / bétches"), ("dataset", "dêita-sét"), ("stacking", "stéking"),
        ("out-of-fold", "áut-ov-fôuld"), ("gradient boosting", "grêidient bústing"), ("ranks", "rénks")]


def secs(s):
    return max(20, round(len(" ".join(s["fala"]).split()) / 2 + 4))


def montar_data():
    slides = []
    for i, s in enumerate(K.SLIDES, start=1):
        titulo = "Capa: MRQ" if s["id"] == "capa" else s["titulo"]
        slides.append(dict(n=i, id=s["id"], title=titulo, section=SEC_APP[s["sec"]], secs=secs(s),
                           cue=DICAS.get(s["id"], ""), chunks=s["fala"]))
    cards = []
    for i, s in enumerate(slides):
        base = 100 if s["n"] <= 10 else 300 if s["n"] <= 20 else 500
        for j, ch in enumerate(s["chunks"]):
            cards.append(dict(id=f"r-{s['id']}-{j + 1}", deck="script", prio=base + s["n"] * 10 + j, slide=s["n"],
                              part=j + 1, parts=len(s["chunks"]), title=s["title"], img=f"slides/{s['id']}.webp",
                              ctx=s["chunks"][j - 1] if j > 0 else "", back=ch))
    base_qa = {"A": 200, "B": 600, "C": 800}
    for k, q in enumerate(K.QA):
        cards.append(dict(id=f"q-{q['id']}", deck="qa", prio=base_qa[q["nivel"]] + k, tier=q["nivel"],
                          front=q["q"], frontPt="", back=q["a"], extra=q["nota"]))
    for k, (f, b) in enumerate(K.NUMEROS):
        cards.append(dict(id=f"n{k + 1:02d}", deck="number", prio=400 + k, front=e(f), back=e(b)))
    for k, (f, b) in enumerate(K.CONCEITOS):
        cards.append(dict(id=f"c{k + 1:02d}", deck="concept", prio=700 + k, front=e(f), back=e(b)))
    ids = [c["id"] for c in cards]
    assert len(ids) == len(set(ids))
    for c in cards:
        if c["deck"] == "script":
            assert os.path.exists(os.path.join(AQUI, c["img"])), f"falta {c['img']}: rode python app/miniaturas.py"
    qa = [dict(id=q["id"], tier=q["nivel"], q=q["q"], qpt="", a=q["a"], pt=q["nota"]) for q in K.QA]
    backup = [dict(n=f"A{i}", title=a["titulo"], use=a["uso"]) for i, a in enumerate(K.APENDICE, start=1)]
    total_min = sum(s["secs"] for s in slides) / 60
    partes = [("1 Introdução", "quantificacao", "objetivos"), ("2 Fundamentação teórica", "avaliacao", "meta"),
              ("3 Materiais e métodos", "mrq", "analise"), ("4 Resultados alcançados", "res-binario", "limitacoes"),
              ("5 Considerações e contribuições", "conclusao-hipotese", "contribuicoes"),
              ("6 Cronograma e encerramento", "cronograma", "final")]
    idx = {s["id"]: s for s in slides}
    linhas_mapa = ""
    for nome, a, b in partes:
        ia, ib = idx[a]["n"], idx[b]["n"]
        seg = sum(s["secs"] for s in slides if ia <= s["n"] <= ib)
        linhas_mapa += f"<tr><td>{e(nome)}</td><td>{ia}–{ib}</td><td>{seg // 60}:{seg % 60:02d}</td></tr>"
    study = [
        dict(id="m1", title="1. Mapa da apresentação", html=(
            f"<p>{len(slides)} slides principais, cerca de {total_min:.0f} minutos no ritmo do roteiro (a normativa pede de 20 a 30). "
            "Mais 8 slides de reserva para a arguição.</p>"
            f'<table class="t"><thead><tr><th>Parte</th><th>Slides</th><th>Tempo</th></tr></thead><tbody>{linhas_mapa}</tbody></table>')),
        dict(id="m2", title="2. O MRQ em cinco passos", html=(
            "<ol><li><b>Escores out-of-fold</b> para o conjunto de treinamento (validação cruzada).</li>"
            f"<li><b>Batches de treinamento</b> com prevalência conhecida, {e(T('TamLote'))} exemplos, gerador independente do teste.</li>"
            "<li><b>Metacaracterísticas</b> de cada batch: 4MF, EM1 ou SEN.</li>"
            "<li><b>Regressor multissaída</b> (RF, ET ou GBR) associa metacaracterísticas a prevalências.</li>"
            "<li><b>Aplicação</b>: batch de teste → classificador treinado com todo o conjunto → mesma descrição → regressor → corte e normalização (Equação 7).</li></ol>")),
        dict(id="m3", title="3. Os resultados em quatro frases", html=(
            f"<ul><li><b>Binário:</b> MRQ-EM1 (GBR) com rank {e(T('BinPrincipalRank'))} contra {e(T('BinMelhorBaseRank'))} do EMQ; "
            f"{e(T('BinPrincipalVit'))} vitórias e {e(T('BinPrincipalDer'))} derrotas; Wilcoxon-Holm p = {e(T('BinPrincipalPHolm'))}: empate.</li>"
            f"<li><b>Multiclasse:</b> rank {e(T('McPrincipalRank'))} contra {e(T('McMelhorBaseRank'))}; {e(T('McPrincipalVit'))} × {e(T('McPrincipalDer'))}; "
            "Wilcoxon-Holm p &lt; 0,001; o Nemenyi não separa.</li>"
            f"<li><b>Sem os {e(T('McDedupFora'))} quase duplicados:</b> rank {e(T('McDedupPrincipalRank'))} contra {e(T('McDedupMelhorBaseRank'))} do EMQ-BCTS; p = {e(T('McDedupPHolm'))}.</li>"
            "<li><b>Ablação:</b> EM1 e SEN à frente do 4MF; a estimativa do EM é a metacaracterística mais importante: stacking no nível do batch.</li></ul>")),
        dict(id="m4", title="4. Pontos fracos e como responder", html=(
            "<p>Admitir com calma passa mais segurança do que se defender. Todos estão nas perguntas, com resposta pronta.</p><ol>"
            "<li><b>Viés de seleção</b>: a configuração foi escolhida com os mesmos batches de teste. Próximo passo: escolher só com o treinamento.</li>"
            "<li><b>Binário empata</b> com o EMQ: a hipótese se sustenta só no multiclasse.</li>"
            "<li><b>Nemenyi × Wilcoxon</b>: no multiclasse, só o Wilcoxon separa o MRQ do EMQ.</li>"
            "<li><b>Onde está o meta?</b> O regressor parte da estimativa do EM (importância perto de 1).</li>"
            "<li><b>Perturbação do SEN</b> sem efeito (defeito de implementação).</li>"
            "<li><b>FM em último</b>, ao contrário de Schumacher et al. (2025).</li>"
            "<li><b>Escopo</b>: só mudança na probabilidade a priori e só regressão logística.</li></ol>")),
        dict(id="m5", title="5. Se der branco", html=(
            "<ul><li>Todo título de slide é uma frase completa: leia o título e explique com suas palavras.</li>"
            "<li>Decore perfeitamente a abertura e o fechamento; no meio, a ideia vale mais que a palavra exata.</li>"
            "<li>Nas perguntas: espere a pessoa terminar, conte dois segundos, repita a pergunta e responda em três frases.</li>"
            "<li>Se não souber: diga que não foi avaliado e o que faria.</li></ul>")),
        dict(id="m6", title="6. Sobre o SMQ (IBERAMIA)", html=(
            "<p>Na quali, o SMQ aparece só como trabalho relacionado (Seção 2.3): momentos de escores sintéticos e um regressor. "
            "Descreva o método se perguntarem, mas evite citar os números do artigo enquanto a questão da codificação dos rótulos "
            "do exp_040 não estiver resolvida com o orientador.</p>")),
    ]
    idq = {q["id"]: q for q in K.QA}
    banca, n = "", 0
    for bloco, ids in K.BANCA:
        banca += f'<p style="margin-top:8px"><b>{e(bloco)}</b></p>'
        for i in ids:
            n += 1
            q = idq[i]
            banca += (f'<details><summary style="color:var(--ink)">{n}. {e(q["q"])}</summary>'
                      f'<div class="stack" style="gap:6px;margin:8px 0 12px 18px"><p>{e(q["a"])}</p>'
                      f'<p class="small muted">Nota: {e(q["nota"])}</p></div></details>')
    study.append(dict(id="m7", title=f"7. Banca simulada: {n} perguntas em ordem", html=(
        "<p>Faça como na arguição: leia a pergunta, responda em voz alta e só depois abra a resposta. "
        "As mesmas perguntas estão nos cartões do FSRS e na aba Perguntas.</p>" + banca)))
    plan = [dict(day=d, label="", items=[list(x) for x in its]) for d, its in K.PLANO]
    return dict(slides=slides, backup=backup, pron=PRON, phrases=K.FRASES, qa=qa, study=study, plan=plan,
                cards=cards, readStop=K.IGNORAR, pronCats=[], keyPhrases=[])


NORM_PT = r'''const UN=["zero","um","dois","três","quatro","cinco","seis","sete","oito","nove","dez","onze","doze","treze","catorze","quinze","dezesseis","dezessete","dezoito","dezenove"];
const DEZ=["","","vinte","trinta","quarenta","cinquenta","sessenta","setenta","oitenta","noventa"];
const CEN=["","cento","duzentos","trezentos","quatrocentos","quinhentos","seiscentos","setecentos","oitocentos","novecentos"];
function int2w(n){
  if(n<20) return UN[n];
  if(n<100){const d=Math.floor(n/10),u=n%10; return DEZ[d]+(u?" e "+UN[u]:"")}
  if(n===100) return "cem";
  if(n<1000){const c=Math.floor(n/100),r=n%100; return CEN[c]+(r?" e "+int2w(r):"")}
  if(n<1e6){const m=Math.floor(n/1000),r=n%1000; const pre=m===1?"mil":int2w(m)+" mil"; return r===0?pre:pre+((r<100||r%100===0)?" e ":" ")+int2w(r)}
  return String(n);
}
function dec2w(a,b){ b=b.replace(/0+$/,""); const w=int2w(parseInt(a,10)); if(!b) return w; if(b[0]==="0") return w+" vírgula "+b.split("").map(d=>UN[+d]).join(" "); return w+" vírgula "+int2w(parseInt(b,10)) }
const ORD={"1º":"primeiro","2º":"segundo","3º":"terceiro","4º":"quarto","5º":"quinto","1ª":"primeira","2ª":"segunda","3ª":"terceira","4ª":"quarta","5ª":"quinta"};
/* formas equivalentes na fala: a pronúncia em inglês (score) vale como escore; uma/um, duas/dois etc. */
const NEUTRO={score:"escore",scores:"escores",uma:"um",duas:"dois",quatorze:"catorze",duzentas:"duzentos",trezentas:"trezentos",quatrocentas:"quatrocentos",quinhentas:"quinhentos",seiscentas:"seiscentos",setecentas:"setecentos",oitocentas:"oitocentos",novecentas:"novecentos"};
let SEM_ACENTO=false;  /* ligado só durante a conferência de uma resposta digitada */
function normTokens(text){
  let t=String(text).toLowerCase().replace(/[’`]/g,"'");
  t=t.replace(/(\d)\.(\d{3})(?!\d)/g,"$1$2");
  t=t.replace(/(\d+(?:[,.]\d+)?)\s*%/g,"$1 por cento").replace(/%/g," por cento ");
  t=t.replace(/(\d+)[ºª°]/g,m=>ORD[m.replace("°","º")]||m);
  t=t.replace(/\d+(?:[,.]\d+)?/g,m=>{const p=m.split(/[,.]/); return " "+(p.length>1?dec2w(p[0],p[1]):int2w(parseInt(p[0],10)))+" "});
  t=t.replace(/[^a-zà-ÿ0-9\s]/g," ");
  const raw=t.split(/\s+/).filter(Boolean), out=[];
  const solta=x=>x.length===1&&"aeoà".indexOf(x)<0;
  for(let i=0;i<raw.length;i++){
    if(solta(raw[i])&&i+1<raw.length&&solta(raw[i+1])){ let j=i,w=""; while(j<raw.length&&solta(raw[j])){w+=raw[j];j++} out.push(w); i=j-1; }
    else out.push(raw[i]);
  }
  const res=out.map(x=>NEUTRO[x]||x);
  return SEM_ACENTO?res.map(x=>x.normalize("NFD").replace(/[\u0300-\u036f]/g,"")):res;
}
'''

SHIM = r'''/* ---------------- apoio à resposta falada ---------------- */
const READ_STOP=new Set(DATA.readStop);
const PW={};
function keyOf(word){return normTokens(word).join(" ")}
function renderPron(){}
let sampleNs=null, pronReady=false;
let slideBig=false;  /* slide ampliado no cartão do roteiro; vale até recarregar a página */
function planHoje(label){ const ex=state.settings.exam; if(!ex) return false; const t=new Date(ex+"T00:00:00"); const now=new Date();
  const d0=new Date(now.getFullYear(),now.getMonth(),now.getDate()); const dd=Math.round((t-d0)/DAY);
  return (label==="Véspera"&&dd===1)||(label==="Dia da qualificação"&&dd===0) }

'''


def aplicar(t, n_slides, n_cards):
    def rep(a, b, cont=1):
        nonlocal t
        assert t.count(a) == cont, (t.count(a), a[:80])
        t = t.replace(a, b)

    def corta(ini, fim, novo):
        nonlocal t
        i = t.index(ini)
        j = t.index(fim, i)
        t = t[:i] + novo + t[j:]

    rep("<title>Ensaio SMQ IBERAMIA</title>", "<title>Ensaio da Qualificação</title>")
    rep('<div class="brand"><b>SMQ</b> · IBERAMIA 2026</div>', '<div class="brand"><b>MRQ</b> · Qualificação</div>')
    rep('      <a href="#sotaque">Sotaque</a>\n', "")
    corta('  <section id="v-sotaque"', '  <section id="v-perguntas"', "")
    rep('<span>Slide <b id="rehSlide" class="num">1</b>/13</span>', f'<span>Slide <b id="rehSlide" class="num">1</b>/{n_slides}</span>')
    corta("function renderCountdown(){", "/* ---------------- review", '''function renderCountdown(){
  const el=$("#countdown"); const ex=state.settings.exam;
  if(!ex){ el.innerHTML='<a href="#ajustes" style="color:inherit">defina a data da qualificação</a>'; return }
  const talk=new Date(ex+"T00:00:00"); const now=new Date();
  const d0=new Date(now.getFullYear(),now.getMonth(),now.getDate());
  const days=Math.round((talk-d0)/DAY);
  if(days>1) el.innerHTML="faltam <strong>"+days+" dias</strong>";
  else if(days===1) el.innerHTML="<strong>amanhã</strong> é o dia";
  else if(days===0) el.innerHTML="<strong>hoje</strong> é o dia";
  else el.textContent="qualificação feita";
}

''')
    rep('eve:"2026-11-18T19:00",', 'exam:"",')
    rep("function eveTs(){const t=Date.parse(state.settings.eve);return isNaN(t)?null:t}",
        'function eveTs(){const ex=state.settings.exam; if(!ex) return null; const d=new Date(ex+"T19:00:00"); return isNaN(d)?null:d.getTime()-DAY}')
    rep('''      <label for="set-eve">Todos vencem na véspera em</label>
      <input type="datetime-local" id="set-eve">
      <p class="help">Antes desse momento, nenhum cartão é agendado para depois dele: na véspera você revisa tudo uma vez.</p>''',
        '''      <label for="set-exam">Data da qualificação</label>
      <input type="date" id="set-exam">
      <p class="help">Com a data definida, a contagem regressiva aparece no topo e, às 19h da véspera, todos os cartões vencem: você revisa tudo uma vez.</p>''')
    rep('<p class="help">São 147 cartões. Com 50 por dia, todos entram até terça.</p>',
        f'<p class="help">São {n_cards} cartões. Com 50 por dia, todos entram em quatro dias.</p>')
    rep('$("#set-eve").value=s.eve;', '$("#set-exam").value=s.exam||"";')
    rep('bindSetting("#set-eve","eve",v=>v||null);',
        'bindSetting("#set-exam","exam",v=>v||"");\n$("#set-exam").addEventListener("change",()=>{renderCountdown();renderPlan()});')
    rep("""'<span class="pt">'+esc(c.frontPt)+'</span></div><p class="small muted">'+(current.speech?'Responda em voz alta, em inglês.':'Responda em voz alta, em inglês, antes de virar.')+'</p>'""",
        """(c.frontPt?'<span class="pt">'+esc(c.frontPt)+'</span>':'')+'</div><p class="small muted">'+(current.speech?'Responda em voz alta.':'Responda em voz alta antes de virar.')+'</p>'""")
    rep("""'<div class="q">'+esc(q.q)+'</div><div class="qpt">'+esc(q.qpt)+'</div>'""",
        """'<div class="q">'+esc(q.q)+'</div>'+(q.qpt?'<div class="qpt">'+esc(q.qpt)+'</div>':'')""")
    rep(" Para separar memória de pronúncia, use a aba Sotaque → Ler o roteiro.", "")
    rep("Slides de reserva (14 a 18): quando abrir", f"Slides de reserva (A1 a A{len(K.APENDICE)}): quando abrir")
    rep("Plano até quinta", "Plano até a qualificação")
    rep("Para uma prova em 4 dias, 0,92 a 0,95.", "Para uma prova em poucos dias, 0,92 a 0,95.")
    rep("Em 4 dias ele serve para mostrar primeiro", "Em poucos dias, ele serve para mostrar primeiro")
    rep("(110 a 115 palavras por minuto)", "(cerca de 120 palavras por minuto)")
    rep("""'<div class="hd"><span class="no">'+s.n+'/13</span>""", """'<div class="hd"><span class="no">'+s.n+'/'+DATA.slides.length+'</span>""")
    rep('tts.speak(text,{language:"en",rate:', 'tts.speak(text,{language:"pt-BR",rate:')
    rep('dict.start({language:"en"})', 'dict.start({language:"pt-BR"})')
    corta("const ONES=[", "/* The recognizer may write a compound", NORM_PT)
    corta("/* ---------------- sotaque ---------------- */", "/* ---------------- routing ---------------- */", SHIM)
    rep('const VIEWS=["revisar","roteiro","sotaque","perguntas","estudo","plano","ajustes"];',
        'const VIEWS=["revisar","roteiro","perguntas","estudo","plano","ajustes"];')
    rep('  if(currentView==="sotaque") renderPron();\n', "")
    rep('  try{ sampleNs=await c.use("sample") }catch(e){ sampleNs=null }\n', "")
    rep("    const isToday=d.day.indexOf(today)>=0;", "    const isToday=planHoje(d.day);")
    rep('<span class="muted small">\'+esc(d.label)+(isToday?" · hoje":"")+\'</span>',
        '<span class="muted small">\'+esc(d.label)+(isToday?"hoje":"")+\'</span>')
    # slide ao lado da pergunta nos cartões do roteiro
    rep(""".hint{font-family:var(--f-mono);font-size:14px;color:var(--muted);letter-spacing:.02em}""",
        """.hint{font-family:var(--f-mono);font-size:14px;color:var(--muted);letter-spacing:.02em}
.slideq{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;align-items:start}
@media (min-width:600px){.slideq{grid-template-columns:minmax(0,46%) minmax(0,1fr)}}
.slideq.big{grid-template-columns:minmax(0,1fr)}
.slidethumb{display:block;width:100%;padding:0;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff;cursor:zoom-in}
.slideq.big .slidethumb{cursor:zoom-out}
.slidethumb img{display:block;width:100%;height:auto;aspect-ratio:16/9}
.slideq-txt{display:flex;flex-direction:column;gap:12px;min-width:0}""")
    rep("""    front='<div class="ctx">'+(c.ctx?esc(c.ctx):'<span class="small">'+esc(c.title)+'</span>')+'</div>'+
          '<div class="front">'+(c.part===1?'Primeiras palavras deste slide?':'Continue:')+'<span class="pt">'+esc(c.title)+'</span></div>'+""",
        """    front='<div class="slideq'+(slideBig?' big':'')+'" id="slideq"><button type="button" class="slidethumb" id="slideThumb" title="Toque para ampliar ou reduzir" aria-label="Ampliar ou reduzir o slide">'+
          '<img src="'+esc(c.img)+'" alt="'+esc("Slide "+c.slide+": "+c.title)+'" width="960" height="540"></button>'+
          '<div class="slideq-txt"><div class="ctx">'+(c.ctx?esc(c.ctx):'<span class="small">'+esc(c.title)+'</span>')+'</div>'+
          '<div class="front">'+(c.part===1?'Primeiras palavras deste slide?':'Continue:')+'<span class="pt">'+esc(c.title)+'</span></div></div></div>'+""")
    rep("""  const hb=$("#hintBtn"); if(hb) hb.onclick=()=>{$("#hint").hidden=false;hb.hidden=true;hintOn=true};""",
        """  const hb=$("#hintBtn"); if(hb) hb.onclick=()=>{$("#hint").hidden=false;hb.hidden=true;hintOn=true};
  const st=$("#slideThumb"); if(st) st.onclick=()=>{slideBig=!slideBig; $("#slideq").classList.toggle("big",slideBig); st.blur()};""")
    # resposta digitada: mesma conta (speechScore) e mesmos limiares (RIGOR) da resposta falada
    rep(""".slideq-txt{display:flex;flex-direction:column;gap:12px;min-width:0}""",
        """.slideq-txt{display:flex;flex-direction:column;gap:12px;min-width:0}
.typebox{width:100%;min-height:104px;font-family:var(--f-read);font-size:17px;line-height:1.5;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink);resize:vertical}""")
    rep("""  const grades='<div class="grades" id="grades" hidden>'""",
        """  if(c.deck==="script"||c.deck==="qa") ctl+='<div class="stack" id="typeRow" style="gap:8px">'+
      '<div id="typeOpen"><button type="button" class="btn ghost" id="typeBtn">Digitar a resposta</button></div>'+
      '<div class="stack" id="typeArea" style="gap:8px" hidden><textarea id="typeBox" class="typebox" rows="4" aria-label="Resposta digitada" placeholder="Digite '+(c.deck==="qa"?'a resposta inteira':'o trecho inteiro')+'. Enter confere; Shift+Enter quebra a linha."></textarea>'+
      '<div class="toolbar"><button type="button" class="btn primary" id="typeCheck">Conferir</button><button type="button" class="btn ghost" id="typeCancel">Cancelar</button></div>'+
      '<p class="small muted">A nota sai da mesma conta da resposta falada: a porcentagem de palavras do texto que aparecem no que você digitou. Acentos, maiúsculas e pontuação não contam.</p></div></div>';
  const grades='<div class="grades" id="grades" hidden>'""")
    rep("""  const st=$("#slideThumb"); if(st) st.onclick=()=>{slideBig=!slideBig; $("#slideq").classList.toggle("big",slideBig); st.blur()};""",
        """  const st=$("#slideThumb"); if(st) st.onclick=()=>{slideBig=!slideBig; $("#slideq").classList.toggle("big",slideBig); st.blur()};
  const mostra=(id,on)=>{const x=$(id); if(x) x.hidden=!on};
  const tb=$("#typeBtn"); if(tb) tb.onclick=()=>{ if(sess&&sess.id==="card"){ sess.aborted=true; micStop() }
    mostra("#typeOpen",false); mostra("#typeArea",true); mostra("#sayRow",false); mostra("#showRow",false); $("#typeBox").focus() };
  const tx=$("#typeCancel"); if(tx) tx.onclick=()=>{ mostra("#typeArea",false); mostra("#typeOpen",true); mostra("#sayRow",true); mostra("#showRow",true) };
  const tc=$("#typeCheck"); if(tc) tc.onclick=()=>typedResult(current,$("#typeBox").value);
  const bx=$("#typeBox"); if(bx) bx.addEventListener("keydown",e=>{ if(e.key==="Enter"&&!e.shiftKey&&!e.isComposing){ e.preventDefault(); typedResult(current,bx.value) } });""")
    rep("""function renderSayResult(){""",
        """function typedResult(cur,text){
  if(!cur||current!==cur||shown) return;
  text=String(text||"").trim();
  if(!text){ const bx=$("#typeBox"); if(bx){ bx.placeholder="Digite a resposta antes de conferir."; bx.focus() } return }
  const c=cur.c; let r;
  SEM_ACENTO=true; try{ r=speechScore(c.back,text) } finally { SEM_ACENTO=false }
  const th=(RIGOR[state.settings.rigor]||RIGOR.normal)[c.deck==="qa"?"qa":"script"];
  const pct=Math.round(r.score*100);
  let g=pct>=th[0]?3:pct>=th[1]?2:1;
  const capped=hintOn&&g>2; if(capped) g=2;
  const u=applyGrade(c,g);
  cur.say={phase:"done",r,pct,g,auto:g,capped,u,heard:text,typed:true};
  shown=true;
  if(document.activeElement&&document.activeElement.blur) document.activeElement.blur();
  renderSayResult();
}
function renderSayResult(){""")
    rep("""'</b> · '+sy.pct+'% das palavras entendidas · nota '""",
        """'</b> · '+sy.pct+(sy.typed?'% das palavras certas':'% das palavras entendidas')+' · nota '""")
    rep("""    '<p class="small muted">Vermelho ondulado = você falou, mas não foi entendido (pronúncia). Riscado = não foi dito (memória). Nomes e siglas não contam na nota.</p>'+""",
        """    (sy.typed?'<p class="small muted">Vermelho ondulado = palavra trocada ou escrita de outro jeito. Riscado = palavra que faltou (memória). Nomes e siglas não contam na nota.</p>':'<p class="small muted">Vermelho ondulado = você falou, mas não foi entendido (pronúncia). Riscado = não foi dito (memória). Nomes e siglas não contam na nota.</p>')+""")
    rep("""'<details class="small"><summary>O que o reconhecedor ouviu</summary>""",
        """'<details class="small"><summary>'+(sy.typed?'O que você digitou':'O que o reconhecedor ouviu')+'</summary>""")
    rep("""'<div class="toolbar small"><span class="muted">O reconhecedor errou? Corrija a nota:</span>'""",
        """'<div class="toolbar small"><span class="muted">'+(sy.typed?'Quer corrigir a nota?':'O reconhecedor errou? Corrija a nota:')+'</span>'""")
    rep("""  b.hidden=false; bindBackSpeak(c);
  const sr=$("#sayRow"); if(sr) sr.hidden=true;""",
        """  b.hidden=false; bindBackSpeak(c);
  const sr=$("#sayRow"); if(sr) sr.hidden=true;
  const tr=$("#typeRow"); if(tr) tr.hidden=true; const shw=$("#showRow"); if(shw) shw.hidden=true;""")
    rep("""  const sy=$("#sayRow"); if(sy) sy.hidden=true;
  $("#grades").hidden=false;""",
        """  const sy=$("#sayRow"); if(sy) sy.hidden=true;
  const tr=$("#typeRow"); if(tr) tr.hidden=true;
  $("#grades").hidden=false;""")
    rep("""(ou Falar) e diga o texto inteiro: a nota vem do que o reconhecedor entendeu.""",
        """(ou Falar) e diga o texto inteiro: a nota vem do que o reconhecedor entendeu. Se preferir, use Digitar a resposta: a nota sai da mesma conta, com o que você escreveu.""")
    assert "sotaque" not in t.replace("/* sotaque */", ""), "restou referência à aba Sotaque"
    assert "IBERAMIA" not in t
    return t


def main():
    saida = sys.argv[1]
    data = montar_data()
    t = open(TEMPLATE, encoding="utf-8").read()
    t = aplicar(t, len(data["slides"]), len(data["cards"]))
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    assert t.count("__DATA__") == 1
    t = t.replace("__DATA__", js)
    open(saida, "w", encoding="utf-8").write(t)
    por = {}
    for c in data["cards"]:
        por[c["deck"]] = por.get(c["deck"], 0) + 1
    print("cartões:", len(data["cards"]), por, "| slides:", len(data["slides"]), "| min:", round(sum(s["secs"] for s in data["slides"]) / 60, 1))


if __name__ == "__main__":
    main()
