# Problema 1: Dynamic Time Warping con programación dinámica.
# Uso: python3 dtw.py
import csv

INF = float("inf")


def leer_series(ruta):
    # Cada fila es serie,indice,valor. Se ordena cada serie por indice.
    X, Y = [], []
    with open(ruta) as f:
        for fila in csv.DictReader(f):
            par = (int(fila["indice"]), float(fila["valor"]))
            if fila["serie"] == "X":
                X.append(par)
            else:
                Y.append(par)
    X.sort()
    Y.sort()
    return [v for _, v in X], [v for _, v in Y]


def dtw(X, Y):
    # D[i][j] = costo mínimo de alinear x_1..x_i con y_1..y_j terminando en (i, j).
    # Fila 0 y columna 0 valen infinito (salvo D[0][0] = 0) para que todo parta en (1, 1).
    n, m = len(X), len(Y)
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    D[0][0] = 0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            costo = abs(X[i - 1] - Y[j - 1])
            D[i][j] = costo + min(D[i - 1][j - 1], D[i - 1][j], D[i][j - 1])
    return D


def reconstruir(D):
    # Desde (n, m) hacia (1, 1), eligiendo el vecino con menor D.
    # En empate gana el primero de la lista: diagonal, vertical, horizontal.
    i, j = len(D) - 1, len(D[0]) - 1
    camino = [(i, j)]
    while (i, j) != (1, 1):
        vecinos = [(i - 1, j - 1), (i - 1, j), (i, j - 1)]
        mejor = vecinos[0]
        for a, b in vecinos:
            if D[a][b] < D[mejor[0]][mejor[1]]:
                mejor = (a, b)
        i, j = mejor
        camino.append((i, j))
    camino.reverse()
    return camino


def exhaustivo(X, Y, i=1, j=1):
    # Prueba todos los alineamientos desde (i, j) hasta (n, m).
    # Devuelve (costo mínimo, cantidad de alineamientos revisados).
    n, m = len(X), len(Y)
    costo = abs(X[i - 1] - Y[j - 1])
    if (i, j) == (n, m):
        return costo, 1
    mejor, total = INF, 0
    for a, b in [(i + 1, j + 1), (i + 1, j), (i, j + 1)]:
        if a <= n and b <= m:
            c, t = exhaustivo(X, Y, a, b)
            mejor = min(mejor, c)
            total += t
    return costo + mejor, total


for nombre in ["dtw_manual.csv", "dtw_n40.csv", "dtw_n160.csv"]:
    X, Y = leer_series("datos_tarea2/" + nombre)
    D = dtw(X, Y)
    camino = reconstruir(D)
    suma = sum(abs(X[i - 1] - Y[j - 1]) for i, j in camino)
    print(f"\n{nombre}: n = {len(X)}, m = {len(Y)}")
    print(f"Costo mínimo D[n][m] = {D[len(X)][len(Y)]:.3f}")
    print(f"Suma de costos del camino = {suma:.3f}, pares = {len(camino)}")
    if nombre == "dtw_manual.csv":
        for fila in D[1:]:
            print("   ", fila[1:])
        print("Alineamiento:", camino)
        c, t = exhaustivo(X, Y)
        print(f"Exhaustivo: {t} alineamientos, costo mínimo = {c}")
