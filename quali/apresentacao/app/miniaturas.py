# -*- coding: utf-8 -*-
"""Miniaturas dos slides principais para os cartões do roteiro no app de estudo.

Renderiza cada slide de ../project/slides/ no Firefox sem janela (1920 x 1080), com as fontes locais
e as figuras de ../figuras/, e grava app/slides/<id>.webp em 960 x 540. Rode depois de
gerar_slides.py sempre que os slides mudarem; o app procura as imagens em slides/<id>.webp.

Uso: python app/miniaturas.py
"""
import concurrent.futures as cf
import json
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
APRES = os.path.dirname(AQUI)
sys.path.insert(0, APRES)
import conteudo as K  # noqa: E402

SAIDA = os.path.join(AQUI, "slides")
ASSETS = json.load(open(os.path.join(APRES, "assets.json")))
BLOB_LOCAL = {v: k for k, v in ASSETS.items() if k.endswith(".png")}

# CSS base do visualizador do tipo Slides (o mesmo da pré-visualização)
CSS_BASE = """* { margin: 0 }
body { font: 32px/1.2 sans-serif; background: #fff }
body > section { width: 1920px !important; height: 1080px !important; overflow: hidden !important; box-sizing: border-box !important; position: relative; isolation: isolate; display: block }
section[hidden], aside, noscript { display: none !important }
h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
p, li, h1, h2, h3, td, th { overflow-wrap: break-word; text-wrap: pretty }
table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
x-shape, x-icon, x-embed, x-connector { display: block }
"""
FONTES = "".join(
    f"@font-face {{ font-family:'Archivo Narrow'; src:url('file://{APRES}/fontes/ArchivoNarrow-{n}.ttf'); font-weight:{w}; font-style:{st}; }}\n"
    for n, w, st in [("Regular", 400, "normal"), ("Bold", 700, "normal"), ("Bold", 600, "normal"),
                     ("Italic", 400, "italic"), ("BoldItalic", 700, "italic")])
# o navegador não desenha <x-connector>; este trecho desenha as setas como o visualizador do Slides
SETAS = r"""<script>
const NS='http://www.w3.org/2000/svg';
function seta(svg,x1,y1,x2,y2,cor,lw){
  const l=document.createElementNS(NS,'line');
  l.setAttribute('x1',x1);l.setAttribute('y1',y1);l.setAttribute('x2',x2);l.setAttribute('y2',y2);
  l.setAttribute('stroke',cor);l.setAttribute('stroke-width',lw);svg.appendChild(l);
  const a=Math.atan2(y2-y1,x2-x1),s=14;
  const p=document.createElementNS(NS,'polygon');
  const pts=[[x2,y2],[x2-s*Math.cos(a-0.45),y2-s*Math.sin(a-0.45)],[x2-s*Math.cos(a+0.45),y2-s*Math.sin(a+0.45)]];
  p.setAttribute('points',pts.map(q=>q.join(',')).join(' '));p.setAttribute('fill',cor);svg.appendChild(p);
}
document.querySelectorAll('x-connector').forEach(c=>{
  const cs=getComputedStyle(c),cor=cs.color,lw=parseFloat(cs.borderTopWidth)||2;
  const svg=document.createElementNS(NS,'svg');
  svg.setAttribute('width','1');svg.setAttribute('height','1');
  svg.style.cssText='position:absolute;left:0;top:0;overflow:visible';
  if(c.hasAttribute('x1')){
    seta(svg,+c.getAttribute('x1'),+c.getAttribute('y1'),+c.getAttribute('x2'),+c.getAttribute('y2'),cor,lw);
    c.parentElement.appendChild(svg);
  } else {
    c.style.position='relative';
    const w=c.offsetWidth,h=c.offsetHeight;
    if(w>=h) seta(svg,0,h/2,w,h/2,cor,lw); else seta(svg,w/2,0,w/2,h,cor,lw);
    c.appendChild(svg);
  }
});
</script>"""


def pagina(sid):
    h = open(os.path.join(APRES, "project", "slides", f"{sid}.html"), encoding="utf-8").read()
    for blob, nome in BLOB_LOCAL.items():
        h = h.replace(blob, f"file://{APRES}/figuras/{nome}")
    css = open(os.path.join(APRES, "project", "deck.css"), encoding="utf-8").read()
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS_BASE}{FONTES}{css}</style></head>"
            f"<body>{h}{SETAS}</body></html>")


def renderizar(args):
    k, sid, tmp = args
    perfil = os.path.join(tmp, f"perfil{k % 4}")
    os.makedirs(perfil, exist_ok=True)
    html_ = os.path.join(tmp, f"{sid}.html")
    png = os.path.join(tmp, f"{sid}.png")
    open(html_, "w", encoding="utf-8").write(pagina(sid))
    subprocess.run(["timeout", "90", "firefox", "--headless", "--no-remote", "-profile", perfil,
                    "--window-size=1920,1080", "--screenshot", png, f"file://{html_}"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not os.path.exists(png):
        return sid, False
    im = Image.open(png).convert("RGB")
    assert im.size == (1920, 1080), (sid, im.size)
    im.resize((960, 540), Image.LANCZOS).save(os.path.join(SAIDA, f"{sid}.webp"), "WEBP", quality=82, method=6)
    return sid, True


def main():
    os.makedirs(SAIDA, exist_ok=True)
    ids = [s["id"] for s in K.SLIDES]
    tmp = tempfile.mkdtemp(prefix="miniaturas_")
    falhas = []
    try:
        for i in range(0, len(ids), 4):  # quatro instâncias por vez, cada uma com o seu perfil
            lote = [(k, sid, tmp) for k, sid in enumerate(ids[i:i + 4])]
            with cf.ThreadPoolExecutor(4) as ex:
                falhas += [sid for sid, ok in ex.map(renderizar, lote) if not ok]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    assert not falhas, f"falhou: {falhas}"
    total = sum(os.path.getsize(os.path.join(SAIDA, f"{sid}.webp")) for sid in ids)
    print(f"{len(ids)} miniaturas em {SAIDA} ({total / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
