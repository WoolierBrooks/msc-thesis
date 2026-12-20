# exp_061: conferência dos ajustes da restrição do simplex que não convergiram
Repetição 1 de internet_usage (K = 46), Chessgame (K = 18) e amazon-commerce-reviews 1457 (K = 50); ajuste final de cada quantificador e tamanho de batch (60 ajustes), refeito com até 2 000 000 de iterações e gap relativo de 1e-12 (conferir_convergencia.py).
- Ajustes que pararam no limite da rodada (50 000 iterações) sem gap de 1e-9: 8 de 60.
- Gap relativo desses ajustes ao parar: no máximo 5.5e-08.
- Ajuste longo: gap relativo final de no máximo 3.0e-09.
- AE médio de teste do lin_simplex, rodada × ajuste longo: maior diferença 7.3e-09; maior diferença num batch: 5.9e-07.
| dataset | batch | base | convergiu na rodada | gap ao parar | AE rodada | AE ajuste longo | maior diferença num batch |
|---|---|---|---|---|---|---|---|
| !dataset_372_internet_usage.cs | 500 | CC | não | 1.1e-08 | 0.01558 | 0.01558 | 7.0e-09 |
| !dataset_372_internet_usage.cs | 500 | PCC | não | 1.7e-08 | 0.01567 | 0.01567 | 9.0e-09 |
| !dataset_372_internet_usage.cs | 500 | EMQ | sim | 1.0e-09 | 0.01755 | 0.01755 | 4.3e-09 |
| !dataset_372_internet_usage.cs | 500 | AC | sim | 1.0e-09 | 0.01744 | 0.01744 | 1.1e-08 |
| !dataset_372_internet_usage.cs | 500 | PACC | sim | 9.9e-10 | 0.01721 | 0.01721 | 9.2e-10 |
| !dataset_372_internet_usage.cs | 500 | FM | sim | 1.0e-09 | 0.01700 | 0.01700 | 1.1e-08 |
| !dataset_372_internet_usage.cs | 500 | MS | sim | 9.9e-10 | 0.01626 | 0.01626 | 1.4e-08 |
| !dataset_372_internet_usage.cs | 500 | MM | sim | 1.0e-09 | 0.01604 | 0.01604 | 4.8e-09 |
| !dataset_372_internet_usage.cs | 500 | HDy | sim | 9.9e-10 | 0.01593 | 0.01593 | 7.6e-10 |
| !dataset_372_internet_usage.cs | 500 | KDEyML | não | 5.0e-09 | 0.01597 | 0.01597 | 1.2e-09 |
| !dataset_372_internet_usage.cs | 100 | CC | não | 7.9e-09 | 0.01572 | 0.01572 | 8.1e-10 |
| !dataset_372_internet_usage.cs | 100 | PCC | não | 5.5e-08 | 0.01618 | 0.01618 | 7.9e-08 |
| !dataset_372_internet_usage.cs | 100 | EMQ | sim | 9.8e-10 | 0.01764 | 0.01764 | 1.9e-10 |
| !dataset_372_internet_usage.cs | 100 | AC | sim | 1.0e-09 | 0.01667 | 0.01667 | 6.5e-09 |
| !dataset_372_internet_usage.cs | 100 | PACC | sim | 1.0e-09 | 0.01793 | 0.01793 | 2.5e-08 |
| !dataset_372_internet_usage.cs | 100 | FM | não | 2.5e-09 | 0.01892 | 0.01892 | 2.5e-07 |
| !dataset_372_internet_usage.cs | 100 | MS | sim | 9.1e-10 | 0.01921 | 0.01921 | 5.9e-07 |
| !dataset_372_internet_usage.cs | 100 | MM | sim | 1.0e-09 | 0.01590 | 0.01590 | 5.0e-08 |
| !dataset_372_internet_usage.cs | 100 | HDy | sim | 1.0e-09 | 0.01621 | 0.01621 | 8.1e-09 |
| !dataset_372_internet_usage.cs | 100 | KDEyML | não | 1.1e-08 | 0.01581 | 0.01581 | 3.6e-09 |
| Chessgame.csv | 500 | CC | sim | 1.0e-09 | 0.03722 | 0.03722 | 9.8e-10 |
| Chessgame.csv | 500 | PCC | sim | 1.0e-09 | 0.03816 | 0.03816 | 7.5e-10 |
| Chessgame.csv | 500 | EMQ | sim | 9.9e-10 | 0.03427 | 0.03427 | 8.1e-10 |
| Chessgame.csv | 500 | AC | sim | 7.2e-10 | 0.03643 | 0.03643 | 1.4e-10 |
| Chessgame.csv | 500 | PACC | sim | 9.7e-10 | 0.03483 | 0.03483 | 1.2e-10 |
| Chessgame.csv | 500 | FM | sim | 6.8e-10 | 0.03705 | 0.03705 | 6.3e-11 |
| Chessgame.csv | 500 | MS | sim | 2.8e-16 | 0.03964 | 0.03964 | 0.0e+00 |
| Chessgame.csv | 500 | MM | sim | 8.1e-10 | 0.03292 | 0.03292 | 6.8e-11 |
| Chessgame.csv | 500 | HDy | sim | 8.5e-10 | 0.03260 | 0.03260 | 2.1e-10 |
| Chessgame.csv | 500 | KDEyML | sim | 1.0e-09 | 0.03625 | 0.03625 | 2.9e-10 |
| Chessgame.csv | 100 | CC | sim | 1.0e-09 | 0.03760 | 0.03760 | 2.3e-10 |
| Chessgame.csv | 100 | PCC | sim | 1.0e-09 | 0.03823 | 0.03823 | 1.3e-09 |
| Chessgame.csv | 100 | EMQ | sim | 9.4e-10 | 0.03652 | 0.03652 | 3.1e-10 |
| Chessgame.csv | 100 | AC | sim | 5.7e-10 | 0.03744 | 0.03744 | 5.2e-11 |
| Chessgame.csv | 100 | PACC | sim | 7.7e-10 | 0.03653 | 0.03653 | 3.7e-11 |
| Chessgame.csv | 100 | FM | sim | 8.2e-10 | 0.03768 | 0.03768 | 3.3e-11 |
| Chessgame.csv | 100 | MS | sim | 9.5e-17 | 0.03958 | 0.03958 | 0.0e+00 |
| Chessgame.csv | 100 | MM | sim | 7.6e-10 | 0.03577 | 0.03577 | 5.1e-11 |
| Chessgame.csv | 100 | HDy | sim | 9.2e-10 | 0.03545 | 0.03545 | 5.9e-10 |
| Chessgame.csv | 100 | KDEyML | não | 2.2e-09 | 0.03714 | 0.03714 | 2.7e-09 |
| dataset_1457_amazon-commerce-r | 500 | CC | sim | 1.0e-09 | 0.00618 | 0.00618 | 2.3e-11 |
| dataset_1457_amazon-commerce-r | 500 | PCC | sim | 9.9e-10 | 0.00791 | 0.00791 | 1.5e-10 |
| dataset_1457_amazon-commerce-r | 500 | EMQ | sim | 9.7e-10 | 0.00653 | 0.00653 | 1.0e-10 |
| dataset_1457_amazon-commerce-r | 500 | AC | sim | 9.8e-10 | 0.00737 | 0.00737 | 1.8e-11 |
| dataset_1457_amazon-commerce-r | 500 | PACC | sim | 9.4e-10 | 0.00678 | 0.00678 | 6.8e-11 |
| dataset_1457_amazon-commerce-r | 500 | FM | sim | 9.7e-10 | 0.01344 | 0.01344 | 7.9e-11 |
| dataset_1457_amazon-commerce-r | 500 | MS | sim | 1.0e-09 | 0.00872 | 0.00872 | 2.0e-09 |
| dataset_1457_amazon-commerce-r | 500 | MM | sim | 9.5e-10 | 0.00635 | 0.00635 | 2.1e-11 |
| dataset_1457_amazon-commerce-r | 500 | HDy | sim | 9.8e-10 | 0.01057 | 0.01057 | 1.2e-10 |
| dataset_1457_amazon-commerce-r | 500 | KDEyML | sim | 9.7e-10 | 0.00598 | 0.00598 | 1.3e-11 |
| dataset_1457_amazon-commerce-r | 100 | CC | sim | 9.9e-10 | 0.00722 | 0.00722 | 2.3e-11 |
| dataset_1457_amazon-commerce-r | 100 | PCC | sim | 1.0e-09 | 0.00881 | 0.00881 | 2.6e-10 |
| dataset_1457_amazon-commerce-r | 100 | EMQ | sim | 1.0e-09 | 0.00797 | 0.00797 | 1.4e-10 |
| dataset_1457_amazon-commerce-r | 100 | AC | sim | 9.8e-10 | 0.00820 | 0.00820 | 3.1e-11 |
| dataset_1457_amazon-commerce-r | 100 | PACC | sim | 9.8e-10 | 0.00815 | 0.00815 | 4.9e-11 |
| dataset_1457_amazon-commerce-r | 100 | FM | sim | 1.0e-09 | 0.01421 | 0.01421 | 2.7e-09 |
| dataset_1457_amazon-commerce-r | 100 | MS | sim | 1.0e-09 | 0.01002 | 0.01002 | 1.7e-09 |
| dataset_1457_amazon-commerce-r | 100 | MM | sim | 9.7e-10 | 0.00756 | 0.00756 | 3.1e-11 |
| dataset_1457_amazon-commerce-r | 100 | HDy | sim | 9.9e-10 | 0.01216 | 0.01216 | 2.5e-10 |
| dataset_1457_amazon-commerce-r | 100 | KDEyML | sim | 9.9e-10 | 0.00729 | 0.00729 | 2.8e-10 |
