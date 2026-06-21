import heapq

def dijkstra(grafo, inicio):
    # Distancias iniciales: infinito para todos menos el nodo de inicio
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[inicio] = 0

    # Cola de prioridad para elegir el nodo más cercano
    cola_prioridad = [(0, inicio)]
    while cola_prioridad:
        distancia_actual, nodo_actual = heapq.heappop(cola_prioridad)

        # Si encontramos una distancia mayor, no es óptima y la ignoramos
        if distancia_actual > distancias[nodo_actual]:
            continue

        # Explorar vecinos
        for vecino, peso in grafo[nodo_actual].items():
            distancia = distancia_actual + peso

            # Si encontramos una ruta más corta, actualizamos
            if distancia < distancias[vecino]:
                distancias[vecino] = distancia
                heapq.heappush(cola_prioridad, (distancia, vecino))

    return distancias

grafo = {
    'A': {'B': 4, 'C': 2, 'D': 5},
    'B': {'D': 1},
    'C': {'D': 8, 'E': 10},
    'D': {'E': 2},
    'E': {'D': 2}
}

resultado = dijkstra(grafo, 'A')
print("Distancias mínimas desde A:")
for nodo, distancia in resultado.items():
    print(f"A → {nodo}: {distancia}")

