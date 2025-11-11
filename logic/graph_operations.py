import networkx as nx
from math import radians, sin, cos, sqrt, atan2
from data.nodes_data import node_geo, line_edges, STATION_TO_LINE

# --------- 3) Función Haversine ----------
def haversine(lat1, lon1, lat2, lon2):
    R = 6371000
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon/2)**2
    a = min(1, max(0, a))
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c

# --------- 4) Crear grafo ----------
G = nx.Graph()
weighted_edges = []
for u, v, line_id in line_edges:
    if u in node_geo and v in node_geo:
        lat1, lon1 = node_geo[u]["lat"], node_geo[u]["lon"]
        lat2, lon2 = node_geo[v]["lat"], node_geo[v]["lon"]
        dist = haversine(lat1, lon1, lat2, lon2)
        weighted_edges.append((u, v, round(dist, 2)))
    else:
        print(f"⚠️ Nodo faltante: {u} o {v}")

G.add_weighted_edges_from(weighted_edges)
NODES = sorted(G.nodes())

def get_graph():
    return G

def get_nodes():
    return NODES


def calculate_route_cost(path):
    """
    Calcula el costo del recorrido según número de trasbordos.
    Reglas:
    - Pasaje base: $3.250
    - Un trasbordo es gratis
    - Cada trasbordo adicional cuesta $1.200
    """
    if len(path) < 2:
        return 3250  # Pasaje base

    # Obtener líneas de cada estación en la ruta
    lines_in_path = []
    for station in path:
        line = STATION_TO_LINE.get(station)
        if line:
            lines_in_path.append(line)
        else:
            lines_in_path.append(None)  # No se conoce la línea

    # Contar cambios de línea (trasbordos)
    transfers = 0
    current_line = lines_in_path[0]
    for i in range(1, len(lines_in_path)):
        if lines_in_path[i] and lines_in_path[i] != current_line:
            transfers += 1
            current_line = lines_in_path[i]

    # Calcular costo
    base_fare = 3250
    extra_transfer_cost = 1200
    if transfers > 1:
        total_cost = base_fare + ((transfers - 1) * extra_transfer_cost)
    else:
        total_cost = base_fare

    return total_cost, transfers

# (mantener el resto del archivo como está)