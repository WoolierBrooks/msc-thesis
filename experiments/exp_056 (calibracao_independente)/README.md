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

## Tudo no servidor Linux (10/11/2026, 15:06)

Pedido do aluno: o texto da qualificação deve dizer que tudo rodou no servidor Linux. Conferência
da procedência: das 1200 tarefas multiclasse de referência do exp_055, 368 rodaram no servidor e
832 em máquinas Windows; do MRQ multiclasse do exp_056, 181 vieram da máquina local. O binário
(exp_055 e exp_056) rodou todo no servidor.

- `multiclasse_mrq.py --modo referencias` roda só as 8 referências (CC, PCC, AC, FM, KDEyML, PWK,
  EMQ, EMQ_BCTS), com o mesmo código, sementes e lotes de teste do exp_055; `--pular` recebe a
  lista de pares (dataset, repetição) já feitos no servidor (`ref_servidor_feitos.csv`).
- `rodar_linux.sh` lança as duas reexecuções no servidor: as 181 tarefas do MRQ (resume de
  `results_mrq_multiclasse.csv`) e as 832 de referência (`results_ref_multiclasse_linux.csv`).
- `juntar_linux.py` monta `results_mrq_multiclasse_final.csv` e `results_ref_multiclasse_final.csv`
  só com tarefas do servidor e grava `procedencia.json`; `quali/scripts/config.py` passa a ler
  `results_ref_multiclasse_final.csv` quando ele existe, e `quali/scripts/protocolo.py` só afirma
  "tudo no Linux" se `procedencia.json` tiver `"todos_linux": true`.
