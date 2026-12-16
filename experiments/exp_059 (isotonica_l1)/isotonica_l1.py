"""Regressão isotônica crescente com perda L1 (erro absoluto), para o QCal multiclasse.

A isotônica do scikit-learn minimiza o erro quadrático: cada trecho constante recebe a MÉDIA dos
pontos. Com perda L1, cada trecho recebe a MEDIANA, e a solução minimiza sum |y_i - f(x_i)| com f
crescente. O algoritmo é o PAV (pool adjacent violators) com medianas: percorre os x em ordem,
cada x distinto começa como um bloco com todos os y daquele x, e blocos vizinhos fora de ordem são
juntados até as medianas ficarem crescentes. Conferido contra programação linear em
testes_unitarios.py.

A predição segue a da isotônica do scikit-learn usada no exp_058 (IsotonicRegression com
increasing=True, out_of_bounds="clip"): interpolação linear entre os x distintos do ajuste e valor
constante fora do intervalo. Como os y (prevalências) estão em [0, 1], as medianas também estão, e
o limite [0, 1] do exp_058 vale sem corte.
"""
import numpy as np


def _mediana(v):
    """Mediana de uma lista já ordenada (média dos dois centrais quando o tamanho é par)."""
    n = len(v)
    m = n // 2
    return v[m] if n % 2 else 0.5 * (v[m - 1] + v[m])


def ajustar(x, y):
    """Devolve (xs, f): os x distintos em ordem crescente e o valor ajustado em cada um."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    ordem = np.lexsort((y, x))                  # por x e, dentro de cada x, por y
    x, y = x[ordem], y[ordem]
    xs, inicio = np.unique(x, return_index=True)
    grupos = np.split(y, inicio[1:])
    valores, medianas, tamanhos = [], [], []    # a pilha de blocos
    for g in grupos:
        v = g.tolist()                           # já ordenado
        med = _mediana(v)
        cont = 1
        while medianas and medianas[-1] > med:  # violação: junta com o bloco anterior
            v = sorted(valores.pop() + v)        # junção de duas listas ordenadas (timsort, linear)
            medianas.pop()
            cont += tamanhos.pop()
            med = _mediana(v)
        valores.append(v)
        medianas.append(med)
        tamanhos.append(cont)
    return xs, np.repeat(medianas, tamanhos)


class IsotonicaL1:
    """Mesma interface usada no exp_058: fit(x, y) e predict(x)."""

    def fit(self, x, y):
        self.xs_, self.f_ = ajustar(x, y)
        return self

    def predict(self, x):
        return np.interp(np.asarray(x, float), self.xs_, self.f_)
