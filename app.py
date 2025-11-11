import pkgutil
import importlib.util

# Compatibilidad: en Python 3.14+ `pkgutil.find_loader` fue removido.
# Algunas versiones de Dash aún lo usan en enable_dev_tools; aquí
# proporcionamos una implementación ligera que delega en importlib.util.find_spec
if not hasattr(pkgutil, "find_loader"):
    def _find_loader(name):
        spec = importlib.util.find_spec(name)
        return spec.loader if spec is not None else None
    pkgutil.find_loader = _find_loader

import dash
import networkx as nx
from dash import Dash, dcc, html, Input, Output, State, callback_context
from data.nodes_data import node_geo
from logic.graph_operations import get_graph, get_nodes, calculate_route_cost  # Añadido calculate_route_cost
from map.map_generator import create_map
from ui.layout import get_layout
import os

# --------- 6) App Dash ----------
# Configurar carpeta de assets (imágenes, CSS, etc.)
assets_folder = os.path.join(os.path.dirname(__file__), 'img')
app = Dash(__name__, assets_folder=assets_folder)
app.title = "Ruta más corta - Metro de Medellín"

# Estilos CSS personalizados
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            .btn-recalc:hover {
                background-color: #003366 !important;
            }
            .btn-details:hover {
                background-color: #5a6268 !important;
            }
            body {
                font-family: 'Segoe UI', Arial, sans-serif;
                background-color: #fafafa;
                margin: 0;
                padding: 0;
            }
        </style>
    </head>
    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
'''

app.layout = get_layout()

# --------- 7) Callback único para todo ----------

@app.callback(
    [
        Output("map-container", "children"),
        Output("status", "children"),
        Output("show-details-btn", "style"),
        Output("details-modal", "style"),
        Output("modal-content", "children"),
        Output("modal-backdrop", "style"),
    ],
    [
        Input("recalc", "n_clicks"),
        Input("show-details-btn", "n_clicks"),
        Input("close-modal", "n_clicks"),
        Input("modal-close-btn", "n_clicks"),
    ],
    [
        State("start-node", "value"),
        State("end-node", "value"),
        State("disabled-nodes", "value"),
        State("details-modal", "style"),
        State("modal-content", "children"),
        State("modal-backdrop", "style"), 
    ],
)
def update_app(recalc_clicks, show_clicks, close_clicks, modal_close_clicks, start, end, disabled_nodes, modal_style, modal_content, backdrop_style):
    ctx = callback_context

    if not ctx.triggered:
        button_id = 'recalc'
    else:
        button_id = ctx.triggered[0]["prop_id"].split(".")[0]

    # --- CASO 1: Recalcular ruta ---
    if button_id == 'recalc':
        G = get_graph()
        NODES = get_nodes()
        disabled = set(disabled_nodes or [])
        if not start or not end:
            map_obj = create_map()
            return (
                html.Iframe(srcDoc=map_obj.get_root().render(), style={"width": "100%", "height": "100%", "border": "none"}),
                "📍 Selecciona inicio y fin.",
                {"display": "none"},
                {"position": "relative", "display": "none"},
                [],
                {"display": "none"}
            )

        if start in disabled or end in disabled:
            map_obj = create_map(start=start, end=end, disabled_nodes=disabled_nodes)
            return (
                html.Iframe(srcDoc=map_obj.get_root().render(), style={"width": "100%", "height": "100%", "border": "none"}),
                "⚠ El nodo de inicio o fin está deshabilitado.",
                {"display": "none"},
                {"position": "relative", "display": "none"},
                [],
                {"display": "none"}
            )

        enabled_nodes = [n for n in G.nodes() if n not in disabled]
        SG = G.subgraph(enabled_nodes).copy()

        try:
            path = nx.dijkstra_path(SG, source=start, target=end, weight="weight")
            

            # Calcular costo y trasbordos
            cost, transfers = calculate_route_cost(path)

            map_obj = create_map(path=path, start=start, end=end, disabled_nodes=disabled_nodes)
            
            msg = html.Div([
                html.Span("✅ Ruta calculada", style={"fontWeight": "bold", "color": "#004A80"})
            ])

            return (
                html.Iframe(srcDoc=map_obj.get_root().render(), style={"width": "100%", "height": "100%", "border": "none"}),
                msg,
                {"display": "inline-block", "backgroundColor": "#6c757d"},
                {"position": "relative", "display": "none"},
                [],
                {"display": "none"}
            )
            
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            map_obj = create_map(start=start, end=end, disabled_nodes=disabled_nodes)
            return (
                html.Iframe(srcDoc=map_obj.get_root().render(), style={"width": "100%", "height": "100%", "border": "none"}),
                "❌ No existe ruta con los nodos actuales.",
                {"display": "none"},
                {"position": "relative", "display": "none"},
                [],
                {"display": "none"}
            )

    # --- CASO 2: Mostrar detalles ---
    elif button_id == 'show-details-btn':
        G = get_graph()
        disabled = set(disabled_nodes or [])
        enabled_nodes = [n for n in G.nodes() if n not in disabled]
        SG = G.subgraph(enabled_nodes).copy()

        try:
            path = nx.dijkstra_path(SG, source=start, target=end, weight="weight")
            total_meters = nx.path_weight(SG, path, weight="weight")
            total_km = total_meters / 1000
            avg_speed_kmh = 40
            time_minutes = (total_km / avg_speed_kmh) * 60

            cost, transfers = calculate_route_cost(path)

            content = [
                html.Div([
                    html.H4("📏 Distancia", style={"color": "#004A80", "margin": "10px 0"}),
                    html.P(f"{total_km:.2f} km", style={"fontSize": "24px", "fontWeight": "bold", "color": "#333"})
                ]),
                html.Div([
                    html.H4("⏱ Tiempo estimado", style={"color": "#004A80", "margin": "10px 0"}),
                    html.P(f"{time_minutes:.1f} minutos", style={"fontSize": "24px", "fontWeight": "bold", "color": "#333"})
                ]),
                html.Div([
                    html.H4("💳 Costo estimado", style={"color": "#004A80", "margin": "10px 0"}),
                    html.P(f"${cost:,}", style={"fontSize": "24px", "fontWeight": "bold", "color": "#333"})
                ]),
                html.Div([
                    html.H4("🔄 Trasbordos", style={"color": "#004A80", "margin": "10px 0"}),
                    html.P(f"{transfers} cambios de línea", style={"fontSize": "20px", "fontWeight": "bold", "color": "#333"}),
                    html.P(
                        f"Un trasbordo es gratis. Cada trasbordo adicional cuesta $1.200.",
                        style={"fontSize": "12px", "color": "#666", "marginTop": "10px"}
                    )
                ]),
                html.Div([
                    html.P(
                        f"Basado en una velocidad promedio de {avg_speed_kmh} km/h. Tiempo aproximado sin considerar transbordos o espera.",
                        style={"fontSize": "12px", "color": "#666", "marginTop": "15px", "italic": True}
                    )
                ])
            ]

            return (
                dash.no_update,
                dash.no_update,
                dash.no_update,
                {"position": "fixed", "top": "0", "left": "0", "width": "100%", "height": "100%", "display": "block", "zIndex": "1000"},
                content,
                {"display": "block", "zIndex": "998"}
            )
        except Exception:
            return (
                dash.no_update,
                dash.no_update,
                dash.no_update,
                {"position": "relative", "display": "block"},
                [html.P("No se pudo calcular los detalles.", style={"color": "red"})],
                {"display": "block", "zIndex": "998"}
            )

    # --- CASO 3: Cerrar modal ---
    elif button_id in ['close-modal', 'modal-close-btn']:
        return (
            dash.no_update,
            dash.no_update,
            dash.no_update,
            {"position": "fixed", "top": "0", "left": "0", "width": "100%", "height": "100%", "display": "none", "zIndex": "1000"},
            [],
            {"display": "none"}
        )

    # --- Caso por defecto ---
    return (
        dash.no_update,
        dash.no_update,
        dash.no_update,
        {"position": "fixed", "top": "0", "left": "0", "width": "100%", "height": "100%", "display": "none", "zIndex": "1000"},
        [],
        {"display": "none"}
    )


# --------- 8) Ejecutar ----------
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8050))
    app.run_server(host='0.0.0.0', port=port, debug=False)
