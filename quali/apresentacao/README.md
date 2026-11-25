# Apresentação da qualificação

Slides (tipo Slides do Claude) e app de estudo do roteiro, gerados a partir dos mesmos dados da quali.
Todos os números saem de `quali/tabelas/numeros*.tex`, `quali/tabelas/protocolo.tex`, `quali/dados/resumo_*.json`
e `quali/cronograma.csv`; nada é digitado à mão.

| Arquivo | O que faz |
|---|---|
| `figuras.py` | Refaz as figuras no estilo dos slides (Archivo Narrow, paleta do IBERAMIA) e grava `figuras/derivados.json`. Confere os ranks com o resumo da quali. |
| `extremos.py` | Lê os resultados por batch (exp_055 e exp_056) e grava `figuras/extremos.json`: estimativas do MRQ principal e do EMQ nas prevalências extremas e fração de datasets em que o MRQ erra menos, por prevalência (respostas sobre o slide 20). |
| `conteudo.py` | Títulos, roteiro falado (números por extenso, gerados das macros), perguntas, cartões e plano. |
| `gerar_slides.py` | Gera `project/` (deck.json, deck.css e um HTML por slide), com o roteiro nas notas do apresentador. Segue o [guia visual](../guia-de-slides.md). |
| `app/miniaturas.py` | Renderiza os 30 slides principais (Firefox sem janela) e grava `app/slides/<id>.webp`, mostrados ao lado de cada cartão do roteiro no app. |
| `app/build_app.py` | Monta o app de estudo (FSRS, roteiro, perguntas, voz em português) a partir do template do app do IBERAMIA. |
| `exportar_roteiro.py` | Gera `roteiro_qualificacao.md` (roteiro, perguntas, números e conceitos). |
| `assets.json` | Endereços das imagens já enviadas ao deck. |

Regenerar tudo:

```
python figuras.py            # se os dados mudarem; depois reenviar as imagens e atualizar assets.json
python extremos.py           # se os resultados mudarem
python gerar_slides.py
python exportar_roteiro.py
python app/miniaturas.py     # se os slides mudarem
python app/build_app.py <saida.html>
```

Links (privados):
- Slides: https://claude.ai/artifact/VfnekXhvBPzjjBuuZg15SB
- App de estudo: https://claude.ai/artifact/SNGxbGFMWQC9eacFgQEP5z

Ao publicar o app, as miniaturas vão junto como arquivos do artefato: `slides/<id>.webp` → `app/slides/<id>.webp`.
