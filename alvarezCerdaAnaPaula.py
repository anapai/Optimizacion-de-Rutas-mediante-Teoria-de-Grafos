import heapq
import itertools
import matplotlib.pyplot as plt
import osmnx as ox

def dijkstra_calles(G, origen, destino, peso="length"):
    if origen == destino:
        return [origen], 0.0, 1

    costos = {origen: 0.0}
    anteriores = {origen: None}
    cola = [(0.0, origen)]
    visitados = set()
    nodos_explorados = 0

    while cola:
        costo_actual, u = heapq.heappop(cola)

        if u in visitados:
            continue

        visitados.add(u)
        nodos_explorados += 1

        if u == destino:
            break

        for v in G.successors(u):
            if v in visitados:
                continue

            aristas = G.get_edge_data(u, v)
            longitud = min(
                datos.get(peso, 1.0)
                for datos in aristas.values()
            )

            nuevo_costo = costo_actual + longitud

            if nuevo_costo < costos.get(v, float("inf")):
                costos[v] = nuevo_costo
                anteriores[v] = u
                heapq.heappush(cola, (nuevo_costo, v))

    if destino not in costos:
        return None, float("inf"), nodos_explorados

    ruta = []
    actual = destino

    while actual is not None:
        ruta.append(actual)
        actual = anteriores[actual]

    ruta.reverse()

    return ruta, costos[destino], nodos_explorados


def planificar_recorrido_completo(G, puntos, origen_nom, destino_nom):
    pendientes = [
        nombre for nombre in puntos
        if nombre not in (origen_nom, destino_nom)
    ]

    caminos = {}
    exploraciones = {}

    for a in puntos:
        for b in puntos:
            if a != b:
                ruta, distancia, explorados = dijkstra_calles(
                    G, puntos[a], puntos[b]
                )
                caminos[(a, b)] = (ruta, distancia)
                exploraciones[(a, b)] = explorados

    mejor_distancia = float("inf")
    mejor_orden = None
    mejor_ruta = None
    mejor_tramos = None
    mejor_explorados = 0

    for permutacion in itertools.permutations(pendientes):
        orden = [origen_nom] + list(permutacion) + [destino_nom]

        ruta_total = []
        distancia_total = 0.0
        explorados_total = 0
        tramos = []
        valido = True

        for i in range(len(orden) - 1):
            a, b = orden[i], orden[i + 1]
            ruta, distancia = caminos[(a, b)]

            if ruta is None:
                valido = False
                break

            ruta_total.extend(ruta if not ruta_total else ruta[1:])
            distancia_total += distancia
            explorados_total += exploraciones[(a, b)]
            tramos.append((a, b, distancia))

        if valido and distancia_total < mejor_distancia:
            mejor_distancia = distancia_total
            mejor_orden = orden
            mejor_ruta = ruta_total
            mejor_tramos = tramos
            mejor_explorados = explorados_total

    if mejor_ruta is None:
        return None, None, 0.0, 0, []

    return (
        mejor_ruta,
        mejor_orden,
        mejor_distancia,
        mejor_explorados,
        mejor_tramos
    )


def visualizar_recorrido_completo(
    G, ruta, puntos, orden_visita, origen_nom, destino_nom, margen=0.015
):
    fig, ax = ox.plot_graph_route(
        G,
        ruta,
        route_color="#FF2A55",
        route_linewidth=4,
        node_size=0,
        edge_color="#555555",
        edge_linewidth=0.6,
        bgcolor="#111111",
        show=False,
        close=False
    )

    xs, ys = [], []
    posicion_visita = {
        nombre: i + 1
        for i, nombre in enumerate(orden_visita)
    }

    for nombre, nodo in puntos.items():
        x = G.nodes[nodo]["x"]
        y = G.nodes[nodo]["y"]
        xs.append(x)
        ys.append(y)

        if nombre == origen_nom:
            color, tamano = "#00E676", 130
        elif nombre == destino_nom:
            color, tamano = "#FF5252", 130
        else:
            color, tamano = "#FFD600", 90

        etiqueta = f"{posicion_visita[nombre]}. {nombre}"

        ax.scatter(
            x, y, c=color, s=tamano,
            zorder=6, edgecolors="black", linewidth=1
        )

        ax.annotate(
            etiqueta,
            (x, y),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=9,
            fontweight="bold",
            color="white",
            bbox=dict(
                boxstyle="round,pad=0.2",
                fc="#222222",
                ec=color,
                alpha=0.92
            ),
            zorder=7
        )

    if xs and ys:
        ax.set_xlim(min(xs) - margen, max(xs) + margen)
        ax.set_ylim(min(ys) - margen, max(ys) + margen)

    ax.set_title(
        f"Recorrido optimizado: {origen_nom} -> {destino_nom}",
        color="white",
        fontsize=12,
        pad=12
    )

    plt.tight_layout()
    plt.show()


def solicitar_coordenadas(nombre):
    while True:
        try:
            entrada = input(
                f"Latitud y longitud de {nombre} (separadas por coma): "
            )
            lat, lon = map(float, entrada.split(","))

            if not (-90 <= lat <= 90 and -180 <= lon <= 180):
                raise ValueError

            return lat, lon

        except ValueError:
            print("Ingresa coordenadas válidas. Ejemplo: 21.128968, -101.625903")


def ejecutar_estudio_leon_osm():
    print("Descargando red vial de León, Guanajuato...")

    try:
        G = ox.graph_from_place(
            "León, Guanajuato, México",
            network_type="drive"
        )
    except Exception as e:
        print("Error al descargar el grafo:", e)
        return

    print("Red vial descargada correctamente.")

    while True:
        try:
            n = int(input("\n¿Cuántas ubicaciones visitará en el estudio socioeconómico? "))

            if n < 2:
                print("Debes registrar al menos 2 ubicaciones.")
                continue

            break

        except ValueError:
            print("Ingresa un número entero válido.")

    puntos = {}

    for i in range(1, n + 1):
        print(f"\n========== UBICACIÓN {i} ==========")

        nombre = input("Nombre de la ubicación: ").strip()

        while not nombre or nombre.casefold() in {
            x.casefold() for x in puntos
        }:
            print("Nombre vacío o repetido.")
            nombre = input("Ingresa otro nombre: ").strip()

        lat, lon = solicitar_coordenadas(nombre)

        try:
            nodo_cercano = ox.distance.nearest_nodes(
                G, X=lon, Y=lat
            )
        except Exception as e:
            print("No se pudo localizar el nodo:", e)
            return

        puntos[nombre] = nodo_cercano

        print(f"Ubicación registrada: {nombre}")
        print(f"Latitud: {lat} | Longitud: {lon}")
        print(f"Nodo de intersección asociado: {nodo_cercano}")

    print("\nUbicaciones registradas:", ", ".join(puntos.keys()))

    nombres = {
        nombre.casefold(): nombre
        for nombre in puntos
    }

    origen_nom = nombres.get(input("Origen: ").strip().casefold())
    destino_nom = nombres.get(input("Destino final: ").strip().casefold())

    if origen_nom is None or destino_nom is None:
        print("Error: Verifica los nombres de origen y destino final.")
        return

    if origen_nom == destino_nom:
        print("El origen y destino deben ser diferentes.")
        return

    print("\nCalculando rutas óptimas...")

    ruta, orden_visita, distancia_total, explorados, tramos = (
        planificar_recorrido_completo(
            G, puntos, origen_nom, destino_nom
        )
    )

    if ruta is None:
        print("No se pudo conectar alguna de las ubicaciones.")
        return

    print("\n========== RESULTADOS ==========")
    print("\nORDEN OPTIMIZADO:")
    print(" -> ".join(orden_visita))

    print("\nDETALLE DE TRAMOS (DIJKSTRA):")

    for a, b, distancia in tramos:
        print(
            f"{a} -> {b}: {distancia:.1f} metros "
            f"({distancia / 1000:.2f} km)"
        )

    print(f"\nUbicaciones visitadas: {len(puntos)}")
    print(f"Intersecciones totales: {len(ruta)}")
    print(f"Distancia total: {distancia_total:.1f} metros")
    print(f"Distancia total: {distancia_total / 1000:.2f} km")
    print(f"Nodos explorados: {explorados}")

    visualizar_recorrido_completo(
        G, ruta, puntos, orden_visita, origen_nom, destino_nom
    )
if __name__ == "__main__":
    ejecutar_estudio_leon_osm()
