
# CONFIGURACIÓN GENERAL DE STELLAR ASSAULT

ANCHO = 540
ALTO = 720
FPS = 60

HUD = 92
PIE = 36

# COLORES
BLANCO = (240, 245, 255)
CELESTE = (0, 220, 255)
VIOLETA = (170, 80, 255)
AMARILLO = (255, 220, 80)
ROJO = (255, 70, 90)
VERDE = (80, 255, 160)
FONDO = (5, 8, 25)

# JUGADOR
VIDAS_INICIALES = 3
VELOCIDAD_NAVE = 355
DISPARO_MS = 210
INVULNERABLE_MS = 1400

# LÍMITES DE RENDIMIENTO
MAX_ENEMIGOS = 12
MAX_PROYECTILES_ENEMIGOS = 30
MAX_PARTICULAS = 65

# CLASIFICACIÓN
TOP = 10

# CONFIGURACIÓN DE LOS CINCO NIVELES INICIALES
NIVELES = {
    1: {
        "meta": 10,
        "intervalo_meteorito": 1500,
        "intervalo_enemigo": 2200,
        "velocidad_meteorito": 150,
        "velocidad_enemigo": 85,
        "resistencia": 1,
    },
    2: {
        "meta": 15,
        "intervalo_meteorito": 1350,
        "intervalo_enemigo": 1900,
        "velocidad_meteorito": 170,
        "velocidad_enemigo": 100,
        "resistencia": 1,
    },
    3: {
        "meta": 20,
        "intervalo_meteorito": 1200,
        "intervalo_enemigo": 1650,
        "velocidad_meteorito": 190,
        "velocidad_enemigo": 115,
        "resistencia": 2,
    },
    4: {
        "meta": 25,
        "intervalo_meteorito": 1050,
        "intervalo_enemigo": 1400,
        "velocidad_meteorito": 210,
        "velocidad_enemigo": 130,
        "resistencia": 2,
    },
    5: {
        "meta": 30,
        "intervalo_meteorito": 900,
        "intervalo_enemigo": 1200,
        "velocidad_meteorito": 230,
        "velocidad_enemigo": 145,
        "resistencia": 3,
    },
}


def configuracion_oleada(oleada):
    """Devuelve la configuración de una oleada."""

    if oleada <= 5:
        return NIVELES[max(1, oleada)].copy()

    extra = oleada - 5

    return {
        "meta": min(45, 30 + extra * 2),
        "intervalo_meteorito": max(350, 900 - extra * 45),
        "intervalo_enemigo": max(920, 1200 - extra * 25),
        "velocidad_meteorito": 230 + min(extra * 8, 100),
        "velocidad_enemigo": 145 + min(extra * 5, 80),
        "resistencia": min(5, 3 + extra // 3),
    }
