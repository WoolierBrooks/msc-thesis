# exp_056: MRQ com calibração independente do teste

Corrige um problema do exp_055 encontrado na revisão da qualificação (10/11/2026):
no binário, os lotes de calibração do MRQ usavam a mesma grade de 21 prevalências
dos lotes de teste; no multiclasse, os dois UPP usavam a mesma semente, e os 1000
vetores de prevalência da calibração eram iguais aos do teste.

`mrq.py` muda só a geração dos lotes de calibração (binário: prevalência U(0,1);
multiclasse: UPP com semente + 1 000 000) e roda só as 9 configurações do MRQ.
Divisão, classificador, lotes de teste, metacaracterísticas e regressores vêm do
código do exp_055, importado sem alteração; as referências continuam as do exp_055
(mesmos lotes de teste, comparação pareada).

- Piloto (repetição 1): `results_mrq_binario_piloto.csv` (30 bases) e
  `results_mrq_multiclasse_piloto.csv` (12 bases mais baratas).
- Rodada completa (30 repetições): `results_mrq_binario.csv` e
  `results_mrq_multiclasse.csv`, iniciada em 10/11/2026 por `rodar.sh` (log em
  `run_completo.log`). Tem resume: para retomar, rode `bash rodar.sh` de novo.
  Para parar: `pkill -f "exp_056.*mrq.py"` ou `kill` no PID do `rodar.sh`.

## Rodada completa dividida entre servidor e máquina local (10/11/2026, 01:30)

A rodada anterior (`rodar.sh`) foi interrompida e substituída:
- servidor: `rodar_servidor.sh` (binário com `mrq.py`, 16 workers; multiclasse com
  `multiclasse_mrq.py`, 32 workers, orçamento de 70 GB, do dataset mais caro para o mais barato);
- máquina local: `exp056_local.zip` (37 datasets, do mais barato para o mais caro, reps 30→1);
- junção: `python juntar_056.py` (prioridade servidor; só tarefas completas).
`multiclasse_mrq.py` é o `multiclasse.py` do exp_055 (versão local2) com duas mudanças: semente
da calibração + 1 000 000 e só o MRQ. Conferido: em mhr, rep 1, reproduz o piloto exatamente.
As ablações 052.2 e 053 multiclasse foram pausadas (SIGSTOP) a pedido do aluno; para retomar:
`kill -CONT -2370202 -2370203`.
