# --------- 0) Datos: lat/lon por nodo ----------
node_geo = {
    #COORDENADAS:
    #LINEA A
    "Niquía": {"lat": 6.3379084, "lon": -75.5483854},
    "Bello": {"lat": 6.3298958, "lon": -75.5550336},
    "Madera": {"lat": 6.3166814, "lon": -75.5567429},
    "Acevedo": {"lat": 6.300027, "lon": -75.5598249},
    "Tricentenario": {"lat": 6.2912268, "lon": -75.5661965},
    "Caribe": {"lat": 6.2784397, "lon": -75.5703448},
    "Universidad": {"lat": 6.2696188, "lon": -75.5667851},
    "Hospital": {"lat": 6.2640544, "lon": -75.5640157},
    "Prado": {"lat": 6.2568902, "lon": -75.5666475},
    "Parque Berrío": {"lat": 6.2502964, "lon": -75.5686846},
    "San Antonio": {"lat": 6.2471492, "lon": -75.5699598},
    "Alpujarra": {"lat": 6.2429364, "lon": -75.5714948},
    "Exposiciones": {"lat": 6.238405, "lon": -75.5734917},
    "Industriales": {"lat": 6.2303137, "lon": -75.5759387},
    "Poblado": {"lat": 6.2111058, "lon": -75.5808121},
    "Aguacatala": {"lat": 6.1946871, "lon": -75.584064},
    "Ayurá": {"lat": 6.186531, "lon": -75.588013},
    "Envigado": {"lat": 6.1741679, "lon": -75.6002974},
    "Itagüí": {"lat": 6.1629102, "lon": -75.6093844},
    "Sabaneta": {"lat": 6.1570464, "lon": -75.6190705},
    "La Estrella": {"lat": 6.151863, "lon": -75.6270096},

    #LINEA B
    #--SAN ANTONIO
    "Cisneros": {"lat": 6.2494125, "lon": -75.5769907},
    "Suramericana": {"lat": 6.2533868, "lon": -75.5849214},     
    "Estadio": {"lat": 6.253649, "lon": -75.5901677},     
    "Floresta": {"lat": 6.2591286, "lon": -75.5993714},     
    "Santa Lucía": {"lat": 6.2571197, "lon": -75.6060663},     
    "San Javier": {"lat": 6.2573104, "lon": -75.6154841},

    #LINEA T
    #--SAN ANTONIO
    "San José": {"lat": 6.24732, "lon": -75.56539},
    "Pabellón del Agua EPM": {"lat": 6.24557, "lon": -75.56199},
    "Bicentenario": {"lat": 6.24395, "lon": -75.55878},
    "Buenos Aires": {"lat": 6.2418962, "lon": -75.5559128},
    "Miraflores": {"lat": 6.24139, "lon": -75.54889},
    "Loyola": {"lat": 6.2391949, "lon": -75.5468343},
    "Alejandro Echavarría": {"lat": 6.23549, "lon": -75.54175},
    "Oriente": {"lat": 6.23323, "lon": -75.54014},

    #LINEA K
    #--ACEVEDO
    "Andalucía": {"lat": 6.29639, "lon": -75.55194},
    "Popular": {"lat": 6.29528, "lon": -75.54806},
    "Santo Domingo Savio": {"lat": 6.2932057, "lon": -75.5432449},
    "Arví": {"lat": 6.2784236, "lon": -75.5033786},

    #LINEA P
    #--ACEVEDO
    "SENA": {"lat": 6.30167, "lon": -75.56722},
    "Doce de Octubre": {"lat": 6.30417, "lon": -75.57583},
    "El Progreso": {"lat": 6.30583, "lon": -75.58222},

    #LINEA M
    #--MILAFLORES
    "El Pinal": {"lat": 6.24528, "lon": -75.54417},
    "Trece de Noviembre": {"lat": 6.24750, "lon": -75.54111},
 
    #LINEA H
    #--ORIENTE
    "Las Torres": {"lat": 6.23667, "lon": -75.53639},
    "Villa Sierra": {"lat": 6.23500, "lon": -75.52889},

    #LINEA J
    #--SAN JAVIER
    "Juan XXIII": {"lat": 6.26556, "lon": -75.61361},
    "Vallejuelos": {"lat": 6.27528, "lon": -75.61389},
    "La Aurora": {"lat": 6.28111, "lon": -75.61417},


    #LINEA 0
    "La Palma": {"lat": 6.2314738, "lon": -75.6029982},
    "Villa de Aburrá": {"lat": 6.2323597, "lon": -75.6033899},
    "Santa Gema": {"lat": 6.2394824, "lon": -75.6044957},
    "Laureles": {"lat": 6.2465992, "lon": -75.6024632},
    "Los Pinos": {"lat": 6.2544293, "lon": -75.5999069},
    #---FLORESTA
    "Calasanz": {"lat": 6.2648233, "lon": -75.5969248},
    "Los Colores": {"lat": 6.270546, "lon": -75.5957546},
    "Facultad de Minas": {"lat": 6.2733732, "lon": -75.5881184},
    "Ciudadela Universitaria": {"lat": 6.2733732, "lon": -75.5881184},
    "Pilarica": {"lat": 6.273713, "lon": -75.5829661},
    "Córdoba": {"lat": 6.273797, "lon": -75.5789301},
    "Universal": {"lat": 6.277296, "lon": -75.573086},
    #--CARIBE

    #LINEA 1 
    "Universidad de Medellín": {"lat": 6.2307007, "lon": -75.6118256},
    "Los Alpes": {"lat": 6.2310624, "lon": -75.6076859},
    #--LA PALMA
    "Parque Belén": {"lat": 6.2313815, "lon": -75.599322},
    "Rosales": {"lat": 6.2315684, "lon": -75.5935145},
    "Fátima": {"lat": 6.2316898, "lon": -75.5912029},
    "Nutibara": {"lat": 6.2315132, "lon": -75.5856874},
    #--INDUSTRIALES
    "Plaza Mayor": {"lat": 6.2457326, "lon": -75.5765417},
    #--CISNEROS
    "Minorista": {"lat": 6.2556413, "lon": -75.5747237},
    "Chagualo": {"lat": 6.2602408, "lon": -75.5720903},
    "Ruta N  U. de A.": {"lat":6.2630496, "lon": -75.569944},
    #--HOSPITAL
    "Palos Verdes":{"lat":6.2620463, "lon":-75.5561694},
    "Gardel":{"lat":6.2676943, "lon":-75.5551028},
    "Manrique":{"lat": 6.2731587, "lon":-75.5542653},
    "Las Esmeraldas": {"lat": 6.2782823, "lon": -75.5533919},
    "Berlín": {"lat": 6.2830195, "lon": -75.5531694},
    "Parque de Aranjuez": {"lat": 6.2851686, "lon": -75.5567768},

    #LINEA 2 
    #--UNIVERSIDAD DE MEDELLIN
    #--LOS ALPES
    #--LA PALMA
    #--ROSALES
    #--FATIMA
    #--NUTIBARA
    #--INDUSTRIALES
    "Barrio Colombia":{"lat":6.2285624, "lon":-75.5714147},
    "Perpetuo Socorro":{"lat":6.233722, "lon":-75.5705217},
    "Barrio Colón":{"lat":6.2409388, "lon":-75.5701685},
    #--SAN JOSE
    "La Playa":{"lat":6.2497228, "lon":-75.5647386},
    "Catedral":{"lat":6.253003, "lon":-75.562520},
    #--PALOS VERDES
    #--GARDEL
    #--MANRIQUE
    #--LAS ESMERALDAS
    #--BERLIN
    #--ARANJUEZ  
}

# --------- 1) Definir colores por línea ----------
LINE_COLORS = {
    "A": "#00BFFF",        # Azul claro
    "B": "#FF8C00",        # Naranja
    "H": "#FF00FF",        # Fucsia
    "J": "#D4A017",        # Amarillo mostaza
    "K": "#8B4513",        # Café marrón
    "L": "#DAA520",        # Dorado/ocre (Arví)
    "M": "#8A2BE2",        # Morado
    "P": "#8B0000",        # Rojo oscuro
    "T": "#3B5E00",        # Verde oliva (Tranvía)
    "0": "#D240FF",        # Gris (Línea 0 - Metroplús La 80)
    "1": "#09A709",        # Verde claro (Línea 1)
    "2": "#007A74",        # Verde aguamarina (Línea 2)
}

# --------- 2) Definir conexiones por línea ----------
line_edges = []

# Línea A
line_a = ["Niquía", "Bello", "Madera", "Acevedo", "Tricentenario", "Caribe", "Universidad",
          "Hospital", "Prado", "Parque Berrío", "San Antonio", "Alpujarra", "Exposiciones",
          "Industriales", "Poblado", "Aguacatala", "Ayurá", "Envigado", "Itagüí", "Sabaneta", "La Estrella"]
for i in range(len(line_a) - 1):
    line_edges.append((line_a[i], line_a[i+1], "A"))

# Línea B
line_b = ["San Antonio", "Cisneros", "Suramericana", "Estadio", "Floresta", "Santa Lucía", "San Javier"]
for i in range(len(line_b) - 1):
    line_edges.append((line_b[i], line_b[i+1], "B"))

# Tranvía T
line_t = ["San Antonio", "San José", "Pabellón del Agua EPM", "Bicentenario",
          "Buenos Aires", "Miraflores", "Loyola", "Alejandro Echavarría", "Oriente"]
for i in range(len(line_t) - 1):
    line_edges.append((line_t[i], line_t[i+1], "T"))

# Línea K (hasta Santo Domingo Savio)
line_k = ["Acevedo", "Andalucía", "Popular", "Santo Domingo Savio"]
for i in range(len(line_k) - 1):
    line_edges.append((line_k[i], line_k[i+1], "K"))

# Línea L (Santo Domingo Savio → Arví)
line_edges.append(("Santo Domingo Savio", "Arví", "L"))

# Línea P
line_p = ["Acevedo", "SENA", "Doce de Octubre", "El Progreso"]
for i in range(len(line_p) - 1):
    line_edges.append((line_p[i], line_p[i+1], "P"))

# Línea M
line_m = ["Miraflores", "El Pinal", "Trece de Noviembre"]
for i in range(len(line_m) - 1):
    line_edges.append((line_m[i], line_m[i+1], "M"))

# Línea H
line_h = ["Oriente", "Las Torres", "Villa Sierra"]
for i in range(len(line_h) - 1):
    line_edges.append((line_h[i], line_h[i+1], "H"))

# Línea J
line_j = ["San Javier", "Juan XXIII", "Vallejuelos", "La Aurora"]
for i in range(len(line_j) - 1):
    line_edges.append((line_j[i], line_j[i+1], "J"))

# Línea 0 (Metroplús La 80)
line_0 = ["La Palma", "Santa Gema", "Laureles", "Los Pinos", "Floresta", "Calasanz", "Los Colores",
          "Facultad de Minas", "Ciudadela Universitaria", "Pilarica", "Córdoba", "Universal", "Caribe"]
for i in range(len(line_0) - 1):
    line_edges.append((line_0[i], line_0[i+1], "0"))

# Línea 1
line_1 = [
    "Universidad de Medellín", "Los Alpes", "La Palma", "Parque Belén", "Rosales", "Fátima", "Nutibara",
    "Industriales", "Plaza Mayor", "Cisneros", "Minorista", "Chagualo", "Ruta N  U. de A.", "Hospital",
    "Palos Verdes", "Gardel", "Manrique", "Las Esmeraldas", "Berlín", "Parque de Aranjuez"
]
for i in range(len(line_1) - 1):
    line_edges.append((line_1[i], line_1[i+1], "1"))

# Línea 2
line_2 = [
    "Universidad de Medellín", "Los Alpes", "La Palma", "Parque Belén", "Rosales", "Fátima", "Nutibara",
    "Industriales", "Barrio Colombia", "Perpetuo Socorro", "Barrio Colón", "San José", "La Playa",
    "Catedral", "Palos Verdes", "Gardel", "Manrique", "Las Esmeraldas", "Berlín", "Parque de Aranjuez"
]
for i in range(len(line_2) - 1):
    line_edges.append((line_2[i], line_2[i+1], "2"))

#Transbordo  
# --------- 3) Mapeo de estación a línea ----------
STATION_TO_LINE = {
    # LÍNEA A
    "Niquía": "A",
    "Bello": "A",
    "Madera": "A",
    "Acevedo": "A",
    "Tricentenario": "A",
    "Caribe": "A",
    "Universidad": "A",
    "Hospital": "A",
    "Prado": "A",
    "Parque Berrío": "A",
    "San Antonio": "A",
    "Alpujarra": "A",
    "Exposiciones": "A",
    "Industriales": "A",
    "Poblado": "A",
    "Aguacatala": "A",
    "Ayurá": "A",
    "Envigado": "A",
    "Itagüí": "A",
    "Sabaneta": "A",
    "La Estrella": "A",

    # LÍNEA B
    "Cisneros": "B",
    "Suramericana": "B",
    "Estadio": "B",
    "Floresta": "B",
    "Santa Lucía": "B",
    "San Javier": "B",

    # TRANVÍA T
    "San José": "T",
    "Pabellón del Agua EPM": "T",
    "Bicentenario": "T",
    "Buenos Aires": "T",
    "Miraflores": "T",
    "Loyola": "T",
    "Alejandro Echavarría": "T",
    "Oriente": "T",

    # LÍNEA K (Metrocable)
    "Andalucía": "K",
    "Popular": "K",
    "Santo Domingo Savio": "K",

    # LÍNEA L (Arví)
    "Arví": "L",

    # LÍNEA P
    "SENA": "P",
    "Doce de Octubre": "P",
    "El Progreso": "P",

    # LÍNEA M
    "El Pinal": "M",
    "Trece de Noviembre": "M",

    # LÍNEA H
    "Las Torres": "H",
    "Villa Sierra": "H",

    # LÍNEA J
    "Juan XXIII": "J",
    "Vallejuelos": "J",
    "La Aurora": "J",

    # LÍNEA 0 (Metroplús La 80)
    "La Palma": "0",
    "Villa de Aburrá": "0",
    "Santa Gema": "0",
    "Laureles": "0",
    "Los Pinos": "0",
    "Calasanz": "0",
    "Los Colores": "0",
    "Facultad de Minas": "0",
    "Ciudadela Universitaria": "0",
    "Pilarica": "0",
    "Córdoba": "0",
    "Universal": "0",

    # LÍNEAS 1 Y 2 (Metroplús)
    "Universidad de Medellín": "1",
    "Los Alpes": "1",
    "Parque Belén": "1",
    "Rosales": "1",
    "Fátima": "1",
    "Nutibara": "1",
    "Plaza Mayor": "1",
    "Minorista": "1",
    "Chagualo": "1",
    "Ruta N  U. de A.": "1",
    "Hospital (Metroplús)": "1",
    "Palos Verdes": "1",
    "Gardel": "1",
    "Manrique": "1",
    "Las Esmeraldas": "1",
    "Berlín": "1",
    "Parque de Aranjuez": "1",
    "Barrio Colombia": "2",
    "Perpetuo Socorro": "2",
    "Barrio Colón": "2",
    "La Playa": "2",
    "Catedral": "2",
}  