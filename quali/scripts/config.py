"""Configuração única da análise da qualificação.

Tudo o que aparece no texto (nome do modelo, rótulos dos métodos, ordem,
caminhos) é definido AQUI. Para trocar o nome do modelo, mude NOME_MODELO e
rode `make` na pasta quali/.
"""
import os

# ------------------------------------------------------------------
# Nomes
# ------------------------------------------------------------------
NOME_MODELO = "MRQ"                          # sigla do modelo proposto
NOME_MODELO_EXTENSO = "Metafeature Regression Quantifier"

# variante de metacaracterísticas (coluna "variante" do exp_055) -> sufixo
VARIANTES = {"momentos": "4MF", "sens": "SEN", "emq1": "EM1"}
VAR_MOM, VAR_SEN, VAR_EM = VARIANTES["momentos"], VARIANTES["sens"], VARIANTES["emq1"]
# nomes das macros LaTeX não aceitam dígitos: rótulo -> trecho usado no nome da macro
MACRO_VARIANTE = {VAR_MOM: "Mom", VAR_SEN: "Sen", VAR_EM: "Emq"}
# regressor (coluna "modelo" do exp_055) -> rótulo
REGRESSORES = {"nosyn_rf": "RF", "nosyn_et": "ET", "nosyn_gbr": "GBR"}

# baselines: nome no CSV -> rótulo no texto (mesma grafia nos dois cenários)
BASELINES = {
    "CC": "CC", "PCC": "PCC", "ACC": "ACC", "AC": "ACC", "PACC": "PACC",
    "EMQ": "EMQ", "EMQ_BCTS": "EMQ-BCTS", "DyS": "DyS", "KDEyML": "KDEy-ML",
    "FM": "FM", "PWK": "PWK",
}


def nome_base(ds):
    """Nome curto de uma base para tabelas e figuras."""
    import re
    m = re.match(r"dataset_(\d+)_amazon-commerce-reviews_seed_(\d+)", ds)
    if m:
        return f"amazon-{m.group(1)}"
    especiais = {"dataset_1457_amazon-commerce-reviews.csv": "amazon-1457",
                 "!dataset_372_internet_usage.csv": "internet-usage-372",
                 "digits.csv": "digits (CSV)", "letter.csv": "letter (CSV)"}
    if ds in especiais:
        return especiais[ds]
    return ds.replace(".csv", "").replace("_", "-").lower()


def rotulo(modelo, variante):
    """Rótulo de exibição de um método do exp_055."""
    if modelo in REGRESSORES:
        return f"{NOME_MODELO}-{VARIANTES[variante]} ({REGRESSORES[modelo]})"
    return BASELINES[modelo]


def eh_proposto(modelo):
    return modelo in REGRESSORES

# ------------------------------------------------------------------
# Caminhos (relativos ao repositório; nada absoluto)
# ------------------------------------------------------------------
QUALI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAIZ = os.path.dirname(QUALI)
EXP = os.path.join(RAIZ, "experiments", "exp_055 (quali_final)")
# MRQ com calibração independente do teste (exp_056); as referências continuam as do exp_055,
# que não usam os lotes de calibração. "exp055" volta à versão com a coincidência de prevalências.
EXP056 = os.path.join(RAIZ, "experiments", "exp_056 (calibracao_independente)")
FONTE_MRQ = "exp056"
DADOS = os.path.join(QUALI, "dados")
TABELAS = os.path.join(QUALI, "tabelas")
FIGURAS = os.path.join(QUALI, "figuras")

CENARIOS = {
    "binario": {
        "csv": os.path.join(EXP, "results_binario_lr.csv"),
        "n_lotes": 1008,          # lotes de teste por (dataset, repetição, método)
        "n_datasets": 30,
        "n_reps": 30,
        "tem_prev": True,         # o CSV binário guarda prev_real/prev_pred
        "csv_mrq": os.path.join(EXP056, "results_mrq_binario_final.csv"),
        "titulo": "binário",
    },
    "multiclasse": {
        # referências só com tarefas do servidor Linux (juntar_linux.py do exp_056), se já existir
        "csv": (os.path.join(EXP056, "results_ref_multiclasse_final.csv")
                if os.path.exists(os.path.join(EXP056, "results_ref_multiclasse_final.csv"))
                else os.path.join(EXP, "results_multiclasse_lr_final.csv")),
        "n_lotes": 1000,
        "n_datasets": 40,
        "n_reps": 30,
        "tem_prev": False,
        "csv_mrq": os.path.join(EXP056, "results_mrq_multiclasse_final.csv"),
        "titulo": "multiclasse",
    },
}

ALFA = 0.05
