from dash import html, dcc
from logic.graph_operations import get_nodes

NODES = get_nodes()

NODES = get_nodes()

def get_layout():
    return html.Div([
        # Encabezado con logo y título
        html.Div([
            html.Img(
                src="/assets/LogoMetroMedellin.svg",
                style={
                    "height": "60px",
                    "marginRight": "20px",
                    "borderRadius": "8px"
                }
            ),
            html.H1("Ruta más corta en el sistema de transporte de Medellín", style={
                "margin": "0",
                "fontSize": "28px",
                "fontWeight": "bold",
                "color": "#004A80",
                "fontFamily": "Segoe UI, Arial, sans-serif"
            })
        ], style={
            "display": "flex",
            "alignItems": "center",
            "padding": "15px 20px",
            "backgroundColor": "#F5F5F5",
            "borderBottom": "2px solid #004A80",
            "boxShadow": "0 2px 5px rgba(0,0,0,0.1)"
        }),

        # Contenedor de inputs
        html.Div([
            html.Div([
                html.Label("Inicio", style={"fontWeight": "bold", "color": "#333"}),
                dcc.Dropdown(
                    id="start-node",
                    options=[{"label": n, "value": n} for n in NODES],
                    value=NODES[0],
                    clearable=False,
                    style={"width": "100%"}
                ),
            ], style={"flex": "1", "minWidth": "200px", "marginRight": "15px"}),

            html.Div([
                html.Label("Fin", style={"fontWeight": "bold", "color": "#333"}),
                dcc.Dropdown(
                    id="end-node",
                    options=[{"label": n, "value": n} for n in NODES],
                    value=NODES[-1],
                    clearable=False,
                    style={"width": "100%"}
                ),
            ], style={"flex": "1", "minWidth": "200px", "marginRight": "15px"}),

            html.Div([
                html.Label("Nodos deshabilitados", style={"fontWeight": "bold", "color": "#333"}),
                dcc.Dropdown(
                    id="disabled-nodes",
                    options=[{"label": n, "value": n} for n in NODES],
                    value=[],
                    multi=True,
                    placeholder="Selecciona nodos a deshabilitar",
                    style={"width": "100%"}
                ),
            ], style={"flex": "2", "minWidth": "300px"}),
        ], style={
            "display": "flex",
            "flexWrap": "wrap",
            "gap": "15px",
            "padding": "20px",
            "backgroundColor": "white",
            "borderRadius": "8px",
            "boxShadow": "0 2px 8px rgba(0,0,0,0.05)",
            "marginTop": "15px"
        }),

        # Botones y mensaje de ruta
        html.Div([
            html.Button(
                "🔄 Recalcular ruta",
                id="recalc",
                n_clicks=0,
                style={
                    "backgroundColor": "#004A80",
                    "color": "white",
                    "border": "none",
                    "padding": "10px 20px",
                    "borderRadius": "6px",
                    "cursor": "pointer",
                    "fontSize": "16px",
                    "fontWeight": "bold",
                    "transition": "background-color 0.3s ease",
                    "boxShadow": "0 2px 5px rgba(0,0,0,0.1)",
                    "marginRight": "15px"
                },
                className="btn-recalc"
            ),
            html.Button(
                "ℹ️ Detalles de ruta",
                id="show-details-btn",
                n_clicks=0,
                style={
                    "backgroundColor": "#6c757d",
                    "color": "white",
                    "border": "none",
                    "padding": "10px 20px",
                    "borderRadius": "6px",
                    "cursor": "pointer",
                    "fontSize": "16px",
                    "fontWeight": "bold",
                    "transition": "background-color 0.3s ease",
                    "boxShadow": "0 2px 5px rgba(0,0,0,0.1)",
                    "marginRight": "15px",
                    "display": "inline-block"  # Se muestra solo cuando hay ruta
                },
                className="btn-details"
            ),
            html.Span(
                id="status",
                style={
                    "fontSize": "16px",
                    "fontWeight": "bold",
                    "color": "#004A80",
                    "minHeight": "30px",
                    "display": "inline-block",
                    "lineHeight": "30px"
                }
            )
        ], style={
            "display": "flex",
            "alignItems": "center",
            "marginTop": "15px",
            "padding": "15px",
            "backgroundColor": "white",
            "borderRadius": "8px",
            "boxShadow": "0 2px 8px rgba(0,0,0,0.05)"
        }),

        # Modal (Popup) para detalles
        html.Div(
            id="details-modal",
            children=[
                html.Div(
                    children=[
                        html.Div(
                            children=[
                                html.H3("📊 Detalles de la ruta", style={
                                    "margin": "0",
                                    "color": "#004A80",
                                    "fontFamily": "Segoe UI"
                                }),
                                html.Button(
                                    "×",
                                    id="close-modal",
                                    style={
                                        "backgroundColor": "transparent",
                                        "border": "none",
                                        "fontSize": "24px",
                                        "cursor": "pointer",
                                        "color": "#666"
                                    }
                                )
                            ],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "alignItems": "center",
                                "padding": "15px 20px",
                                "backgroundColor": "#f5f5f5",
                                "borderBottom": "1px solid #ddd"
                            }
                        ),
                        html.Div(
                            id="modal-content",
                            style={
                                "padding": "20px",
                                "backgroundColor": "white",
                                "fontFamily": "Segoe UI"
                            }
                        ),
                        html.Div(
                            children=[
                                html.Button(
                                    "Cerrar",
                                    id="modal-close-btn",
                                    style={
                                        "backgroundColor": "#004A80",
                                        "color": "white",
                                        "border": "none",
                                        "padding": "8px 20px",
                                        "borderRadius": "6px",
                                        "cursor": "pointer",
                                        "fontSize": "14px",
                                        "fontWeight": "bold",
                                        "marginLeft": "auto"
                                    }
                                )
                            ],
                            style={
                                "padding": "15px 20px",
                                "display": "flex",
                                "justifyContent": "flex-end",
                                "backgroundColor": "f5f5f5",
                                "borderTop": "1px solid #ddd"
                            }
                        )
                    ],
                    style={
                        "width": "500px",
                        "maxWidth": "90%",
                        "backgroundColor": "white",
                        "border": "1px solid #ddd",
                        "borderRadius": "8px",
                        "boxShadow": "0 4px 12px rgba(0,0,0,0.15)",
                        "position": "fixed",
                        "top": "50%",
                        "left": "50%",
                        "transform": "translate(-50%, -50%)",
                        "zIndex": "1000",
                          # Oculto por defecto
                    }
                ),
                html.Div(
                    id="modal-backdrop",
                    style={
                        "position": "fixed",
                        "top": "0",
                        "left": "0",
                        "width": "100%",
                        "height": "100%",
                        "backgroundColor": "rgba(0,0,0,0.5)",
                        "zIndex": "999",
                        "display": "none"
                    }
                )
            ],
            style={"position": "relative"}
        ),

        # Mapa
        html.Div(
            id="map-container",
            style={
                "height": "600px",
                "width": "100%",
                "marginTop": "15px",
                "border": "1px solid #ddd",
                "borderRadius": "8px",
                "overflow": "hidden",
                "boxShadow": "0 4px 12px rgba(0,0,0,0.08)"
            }
        ),

        # Instrucciones
        html.Div([
            html.P(
                "📌 Selecciona estaciones de inicio y fin. Puedes deshabilitar estaciones para simular cierres o mantenimiento.",
                style={
                    "marginTop": "20px",
                    "fontSize": "14px",
                    "color": "#666",
                    "textAlign": "center",
                    "padding": "15px",
                    "backgroundColor": "#f9f9f9",
                    "borderRadius": "8px",
                    "borderTop": "1px solid #ddd"
                }
            )
        ])
    ], style={
        "maxWidth": "1200px",
        "margin": "0 auto",
        "padding": "20px",
        "fontFamily": "Segoe UI, Arial, sans-serif",
        "backgroundColor": "#fafafa"
    })