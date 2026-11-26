# Problema 2: Dijkstra con listas de adyacencia y heap binario.
# Uso: python3 dijkstra.py
import csv
import heapq  # solo el heap binario de la biblioteca estándar

INF = float("inf")


def leer_grafo(ruta):
    # Listas de adyacencia: ady[u] = [(v, w), ...] con las aristas que salen de u.
    ady = {}
    with open(ruta) as f:
        for fila in csv.DictReader(f):
            u, v, w = fila["origen"], fila["destino"], int(fila["costo"])
            ady.setdefault(u, []).append((v, w))
            ady.setdefault(v, [])
    return ady


def dijkstra(ady, s):
    dist = {v: INF for v in ady}
    pred = {v: None for v in ady}
    fijado = set()
    orden = []
    dist[s] = 0
    heap = [(0, s)]  # pares (distancia, vértice): en empate sale el nombre menor
    while heap:
        d, u = heapq.heappop(heap)
        if u in fijado:
            continue  # par viejo de un vértice ya fijado
        fijado.add(u)
        orden.append(u)
        for v, w in ady[u]:
            if v not in fijado and d + w < dist[v]:  # solo si mejora estrictamente
                dist[v] = d + w
                pred[v] = u
                heapq.heappush(heap, (dist[v], v))
    return dist, pred, orden


def camino(pred, t):
    # Sigue los predecesores desde t hasta s.
    ruta = []
    while t is not None:
        ruta.append(t)
        t = pred[t]
    ruta.reverse()
    return ruta


def suma_pesos(ady, ruta):
    total = 0
    for u, v in zip(ruta, ruta[1:]):
        for x, w in ady[u]:
            if x == v:
                total += w
    return total


for nombre in ["dijkstra_manual.csv", "dijkstra_n60.csv", "dijkstra_n240.csv"]:
    ady = leer_grafo("datos_tarea2/" + nombre)
    dist, pred, orden = dijkstra(ady, "S")
    ruta = camino(pred, "T")
    E = sum(len(ady[u]) for u in ady)
    print(f"\n{nombre}: |V| = {len(ady)}, |E| = {E}")
    if nombre == "dijkstra_manual.csv":
        print("Orden en que se fijan:", orden)
        print("Distancias:", dist)
    print("Camino S -> T:", " -> ".join(ruta))
    print(f"Costo d[T] = {dist['T']}, suma de pesos del camino = {suma_pesos(ady, ruta)}")
