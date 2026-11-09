# exp_055: experimento final da qualificação

Seleção de modelos feita em `experiments/selecao_qualificacao/` (ablações 051–054).
Protocolo **idêntico** ao exp_050/054 (mesmas sementes, batches e classificador),
portanto pareado com eles. Classificador base: LogisticRegression(max_iter=1000).
Validado: em iris.1 (binário) e em cmc/hcv (multiclasse), na repetição 1, os
baselines e o `nosyn_*|momentos` reproduzem o exp_050 até a 6ª casa decimal.

| | binário | multiclasse |
|---|---|---|
| datasets | 30 (UCI/QuaPy) | 40 (24 QuaPy + 16 locais; `dataset_313_spectrometer.csv` ausente) |
| repetições | 30 | 30 |
| batches | 1000 de calibração / 1008 de teste, APP, 500 instâncias | 1000 / 1000, UPP, 500 instâncias |
| NoSyn | nosyn_{rf,et,gbr} × {momentos (4MF), sens, emq1} | idem |
| baselines | CC, PCC, ACC, PACC, EMQ, **EMQ_BCTS**, DyS, KDEyML (QuaPy) | EMQ, EMQ_BCTS (QuaPy), CC, PCC, AC, FM, KDEyML, PWK (mlquantify) |
| saída | results_binario_lr.csv | results_multiclasse_lr.csv |

EMQ_BCTS no binário: QuaPy `EMQ(calib="bcts", val_split=k, exact_train_prev=True)`.
Testado: o pacote `abstention` está instalado e a calibração é aplicada (sem fallback).
Se a calibração falhar em alguma tarefa, o log registra "caiu no backup".

No multiclasse, EMQ = `EMQ_QUAPY` e EMQ_BCTS = `EMQ_BCTS_QUAPY` do exp_050.

```bash
setsid nohup python -u binario.py --workers 32 >> run_binario_lr.log 2>&1 &
setsid nohup python -u multiclasse.py --workers 32 --mem-gb 100 >> run_multiclasse_lr.log 2>&1 &
```
Os dois têm resume por (dataset, repetição): para retomar, basta rodar o mesmo comando.
