# 🚇 MetroProject - Ruta más Corta en el Metro de Medellín

Una aplicación web interactiva que calcula la ruta más corta entre dos estaciones del Metro de Medellín, con visualización en mapa, cálculo de tiempos, costos y trasbordos.

## 🎯 Características

- **Búsqueda de rutas optimizadas**: Algoritmo de Dijkstra para encontrar el camino más corto.
- **Mapa interactivo**: Visualización con Folium y Leaflet.js.
- **Información detallada**: Distancia, tiempo estimado, costo y número de trasbordos.
- **Estaciones deshabilitables**: Simula cierres o mantenimiento en el sistema.
- **Interfaz responsiva**: Diseño moderno y amigable con Dash y Bootstrap.
- **Compatible con Python 3.14**: Parche incluido para compatibilidad con versiones modernas.

## 📋 Requisitos Previos

- **Python 3.11+** (probado con 3.14)
- **pip** (gestor de paquetes de Python)
- **Git** (para versión control y deploy)

## 🚀 Instalación Local

### 1. Clonar el repositorio

```bash
git clone https://github.com/<tu-usuario>/MetroProject.git
cd MetroProject
```

### 2. Crear entorno virtual

```bash
# Windows (PowerShell)
py -3 -m venv venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process -Force
.\venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python app.py
```

Abre tu navegador en: **http://127.0.0.1:8080/**

## 🛑 Detener la aplicación

Presiona **Ctrl + C** en la terminal donde corre el servidor.

## 📁 Estructura del Proyecto

```
MetroProject/
├── app.py                    # Aplicación principal Dash
├── requirements.txt          # Dependencias Python
├── runtime.txt              # Versión de Python para deploy
├── Procfile                 # Configuración para Heroku/Render
├── .gitignore               # Archivos a excluir de git
├── README.md                # Este archivo
├── LICENSE                  # Licencia MIT
│
├── data/
│   └── nodes_data.py        # Datos de estaciones del Metro
│
├── logic/
│   └── graph_operations.py  # Algoritmos de rutas (Dijkstra, etc.)
│
├── map/
│   └── map_generator.py     # Generador de mapas con Folium
│
├── ui/
│   └── layout.py            # Layout e interfaz con Dash
│
├── img/
│   └── LogoMetroMedellin.svg # Logo del proyecto
│
└── venv/                    # Entorno virtual (NO subir a Git)
```

## 🔧 Uso de la Aplicación

1. **Selecciona una estación de inicio**: Dropdown "Inicio"
2. **Selecciona una estación de fin**: Dropdown "Fin"
3. **(Opcional) Deshabilita estaciones**: Simula cierres
4. **Haz clic en "Recalcular ruta"**: El mapa se actualiza con la mejor ruta
5. **Haz clic en "Detalles de ruta"**: Ver distancia, tiempo, costo y trasbordos

### 💡 Ejemplo

- **Inicio**: Universidad
- **Fin**: Centro Comercial Mayorca
- **Trasbordos**: Hasta 1 trasbordo gratis; los adicionales cuestan $1.200 COP

## 🐛 Solución de Problemas

### La imagen del logo no aparece

Asegúrate de que exista `img/LogoMetroMedellin.svg` y de que el servidor esté corriendo con `assets_folder` configurado (ya está en `app.py`).

### Error "Unable to create process" con pip

Recrear el entorno virtual:
```bash
Remove-Item -Recurse -Force venv
py -3 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### AttributeError: module 'pkgutil' has no attribute 'find_loader'

Este proyecto incluye un parche de compatibilidad en `app.py` (primeras líneas). Si sigue fallando, asegúrate de usar Python 3.11+ o actualiza Dash:
```bash
python -m pip install --upgrade dash werkzeug
```

## 📦 Dependencias Principales

- **dash** (3.2.0+): Framework web interactivo
- **networkx** (3.2.1): Cálculo de grafos y rutas
- **folium** (0.15.1): Mapas interactivos
- **gunicorn**: Servidor WSGI para producción
- **flask**: Backend HTTP (incluido en Dash)

## 🌍 Despliegue en la Web

### Opción 1: Render.com (Recomendado)

1. Regístrate en https://render.com
2. Conecta tu repositorio de GitHub
3. Crea un "Web Service" y configura:
   - **Build command**: `pip install -r requirements.txt`
   - **Start command**: `gunicorn -w 4 -b 0.0.0.0:$PORT app:server`
   - **Environment**: Python 3.11
4. Deploy y obtén una URL pública con HTTPS automático

### Opción 2: Railway.app o Fly.io

Sigue pasos similares: conecta GitHub, configura start command con gunicorn, deploy.

### Opción 3: Docker (Cualquier servidor)

```bash
# Construir imagen
docker build -t metroproject .

# Ejecutar localmente
docker run -p 8080:8080 metroproject

# Subir a Docker Hub o desplegar a AWS ECS, Google Cloud Run, etc.
```

## 🔐 Seguridad

- **Debug desactivado en producción**: `app.run(debug=False)` en deploy
- **Variables de entorno**: Usa `.env` para secrets (no subir a Git)
- **HTTPS forzado**: Render y Railway lo incluyen automáticamente
- **Dependencias actualizadas**: Habilita Dependabot en GitHub Settings

## 📄 Licencia

Este proyecto está bajo licencia **MIT**. Ver [`LICENSE`](./LICENSE) para detalles.

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Para contribuir:

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m "Añade nueva funcionalidad"`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📚 Referencias Útiles

- [Documentación de Dash](https://dash.plotly.com/)
- [NetworkX - Graph Algorithms](https://networkx.org/)
- [Folium - Maps](https://folium.readthedocs.io/)
- [Gunicorn WSGI Server](https://gunicorn.org/)
- [Render Deployment Guide](https://render.com/docs)

---

**Última actualización**: 11 de Noviembre, 2025  
**Versión**: 1.0.0  
**Estado**: Production-ready ✅
