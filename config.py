
# CONFIGURACIÓN GENERAL DEL JUEGO

ANCHO = 960
ALTO = 540
FPS = 60

# COLORES
NEGRO = (10, 10, 25)
BLANCO = (255, 255, 255)
AZUL = (40, 150, 255)
ROJO = (255, 60, 60)
VERDE = (50, 220, 100)
AMARILLO = (255, 220, 50)
MORADO = (170, 70, 255)

# CONFIGURACIÓN DE LA NAVE
VELOCIDAD_NAVE = 350
VIDAS_INICIALES = 3
INVULNERABILIDAD_MS = 1500

# DISPAROS DEL JUGADOR
VELOCIDAD_DISPARO = 570
INTERVALO_DISPARO = 220

# DISPAROS ENEMIGOS
VELOCIDAD_DISPARO_ENEMIGO = 260

# PUNTUACIÓN
PUNTOS_METEORITO = 10
PUNTOS_ENEMIGO = 20
PUNTOS_ENEMIGO_RESISTENTE = 40

BONO_NIVEL = 100
BONO_VIDA_FINAL = 50

# CONFIGURACIÓN DE LOS CINCO NIVELES
NIVELES = [
    {
        "nombre": "INICIACION",
        "objetivo": 10,
        "intervalo_meteorito": 850,
        "velocidad_meteorito": 1.0,
        "intervalo_enemigo": 0,
        "velocidad_enemigo": 100,
        "resistencia_enemigo": 1,
        "enemigos_disparan": False
    },
    {
        "nombre": "ALERTA",
        "objetivo": 15,
        "intervalo_meteorito": 650,
        "velocidad_meteorito": 1.3,
        "intervalo_enemigo": 0,
        "velocidad_enemigo": 120,
        "resistencia_enemigo": 1,
        "enemigos_disparan": False
    },
    {
        "nombre": "INVASION",
        "objetivo": 20,
        "intervalo_meteorito": 600,
        "velocidad_meteorito": 1.4,
        "intervalo_enemigo": 2200,
        "velocidad_enemigo": 120,
        "resistencia_enemigo": 1,
        "enemigos_disparan": True
    },
    {
        "nombre": "RESISTENCIA",
        "objetivo": 25,
        "intervalo_meteorito": 500,
        "velocidad_meteorito": 1.6,
        "intervalo_enemigo": 1800,
        "velocidad_enemigo": 145,
        "resistencia_enemigo": 2,
        "enemigos_disparan": True
    },
    {
        "nombre": "BATALLA FINAL",
        "objetivo": 30,
        "intervalo_meteorito": 400,
        "velocidad_meteorito": 1.8,
        "intervalo_enemigo": 1400,
        "velocidad_enemigo": 175,
        "resistencia_enemigo": 2,
        "enemigos_disparan": True
    }
]
