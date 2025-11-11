import folium
from branca.element import Template, MacroElement
from data.nodes_data import node_geo, line_edges, LINE_COLORS, STATION_TO_LINE
from logic.graph_operations import get_nodes

def create_map(path=None, start=None, end=None, disabled_nodes=None):
    NODES = get_nodes()
    lats = [node_geo[n]["lat"] for n in NODES if n in node_geo]
    lons = [node_geo[n]["lon"] for n in NODES if n in node_geo]
    center_lat = sum(lats) / len(lats) if lats else 6.25
    center_lon = sum(lons) / len(lons) if lons else -75.57

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=13,
        tiles=None
    )

    # Capas base
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=m&x={x}&y={y}&z={z}',
        attr='Google',
        name='Google Maps',
        overlay=False
    ).add_to(m)

    folium.TileLayer('OpenStreetMap', name='OpenStreetMap').add_to(m)
    folium.TileLayer(
        tiles='https://mt1.google.com/vt/lyrs=s&x={x}&y={y}&z={z}',
        attr='Google',
        name='Google Satellite',
        overlay=False
    ).add_to(m)

    # --- Agrupar segmentos por línea para crear FeatureGroup por línea ---
    from collections import defaultdict
    segments_by_line = defaultdict(list)
    for u, v, line_id in line_edges:
        segments_by_line[line_id].append((u, v))

    # Dibujar cada línea en su propio FeatureGroup (para poder activar/desactivar)
    for line_id, segments in segments_by_line.items():
        color = LINE_COLORS.get(line_id, "#808080")
        fg = folium.FeatureGroup(name=f"Línea {line_id}", show=True)
        for (u, v) in segments:
            if u in node_geo and v in node_geo:
                coords = [[node_geo[u]["lat"], node_geo[u]["lon"]], [node_geo[v]["lat"], node_geo[v]["lon"]]]
                folium.PolyLine(
                    locations=coords,
                    color=color,
                    weight=8,
                    opacity=0.85
                ).add_to(fg)
        fg.add_to(m)

    # Dibujar nodos (marcadores). Mantengo la lógica de color según si forman parte del path / start / end
    for station in NODES:
        if station not in node_geo:
            continue
        lat = node_geo[station]["lat"]
        lon = node_geo[station]["lon"]

        # Color por si está en la ruta, inicio o fin
        if station in (disabled_nodes or []):
            icon_color = "red"
            popup_text = f"{station} (Deshabilitado)"
            icon="exclamation-triangle"
        elif station == start:
            icon_color = "green"
            popup_text = f"{station} (Inicio)"
            icon="subway"
        elif station == end:
            icon_color = "darkblue"
            popup_text = f"{station} (Fin)"
            icon="flag"
        elif path and station in path:
            icon_color = "lightblue"
            popup_text = station
            icon="subway"
        else:
            # si conocemos la línea asignamos su color para que el usuario vea relación estación→línea
            line = STATION_TO_LINE.get(station)
            if line:
                # folium.Icon espera nombres de colores básicos; si quisieras el color hex exacto
                # se puede usar CircleMarker o divIcon; aquí usamos Icon con 'lightgray' fallback.
                icon_color = None  # usaremos CircleMarker con color hex abajo
            else:
                icon_color = None

        if icon_color:
            folium.Marker(
                location=[lat, lon],
                popup=popup_text,
                tooltip=station,
                icon=folium.Icon(icon=icon, prefix="fa", color=icon_color)
            ).add_to(m)
        else:
            # usamos CircleMarker para poder usar el HEX exacto de la línea
            line = STATION_TO_LINE.get(station)
            marker_color = LINE_COLORS.get(line, "#bdbdbd")
            folium.CircleMarker(
                location=[lat, lon],
                radius=6,
                popup=station,
                tooltip=station,
                fill=True,
                fill_opacity=0.9,
                color=marker_color,
                fill_color=marker_color,
                weight=1
            ).add_to(m)

    # Dibujar la ruta calculada (si existe)
    if path and len(path) > 1:
        path_coords = [[node_geo[s]["lat"], node_geo[s]["lon"]] for s in path if s in node_geo]
        folium.PolyLine(
            locations=path_coords,
            color="black",
            weight=6,
            opacity=0.95,
            dash_array="8,6"
        ).add_to(m)

    # Añadir LayerControl para activar/desactivar líneas
    folium.LayerControl(collapsed=False, position="topright").add_to(m)

    # --- Crear leyenda dinámica con colores y conteo de estaciones por línea ---
    # Contar estaciones por línea (según STATION_TO_LINE)
    station_count = {}
    for st, ln in STATION_TO_LINE.items():
        station_count[ln] = station_count.get(ln, 0) + 1

    # Construir HTML de items de leyenda
    items_html = ""
    # ordenamos por key para consistencia visual
    for line_id in sorted(segments_by_line.keys()):
        color = LINE_COLORS.get(line_id, "#808080")
        count = station_count.get(line_id, 0)
        items_html += f"""
            <div style="display:flex; align-items:center; margin-bottom:6px;">
                <div style="width:18px; height:14px; background:{color}; border-radius:3px; margin-right:8px; border:1px solid #ccc;"></div>
                <div style="font-weight:600; margin-right:6px;">Línea {line_id}</div>
                <div style="color:#666; font-size:12px;">({count} estaciones)</div>
            </div>
        """

    legend_html = f"""
    <div id='maplegend' style='position: fixed; 
                                bottom: 30px; left: 10px; width: 200px; z-index:9999; 
                                background: white; padding: 12px; border-radius:8px; 
                                box-shadow: 0 2px 6px rgba(0,0,0,0.2); font-family: "Segoe UI", Arial, sans-serif;'>
        <div style="font-weight:700; color:#004A80; margin-bottom:8px;">🧭 Leyenda - Líneas</div>
        {items_html}
        <div style="font-size:11px; color:#666; margin-top:8px;">
            <strong>• Azul claro</strong> = ruta calculada </br>
            • <strong>Verde</strong> = inicio </br>
            • <strong>Azul</strong> = fin </br>
            • <strong> Rojo </strong> = Deshabilitado </br>
        </div>
    </div>
    """

    template = Template(f"""
    {{% macro html(this, kwargs) %}}
        {legend_html}
    {{% endmacro %}}
    """)
    macro = MacroElement()
    macro._template = template
    m.get_root().add_child(macro)

    return m
