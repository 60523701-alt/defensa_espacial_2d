
from pathlib import Path
import pygame

# Inicializar Pygame
pygame.init()

# Crear carpeta de imágenes
CARPETA = Path("assets") / "imagenes"
CARPETA.mkdir(parents=True, exist_ok=True)


def guardar_imagen(nombre, superficie):
    ruta = CARPETA / nombre
    pygame.image.save(superficie, ruta)
    print(f"Imagen creada: {ruta}")


# 1. NAVE DEL JUGADOR
nave = pygame.Surface((60, 60), pygame.SRCALPHA)

pygame.draw.polygon(
    nave,
    (40, 150, 255),
    [(30, 0), (55, 50), (30, 40), (5, 50)]
)

pygame.draw.polygon(
    nave,
    (180, 230, 255),
    [(30, 8), (38, 38), (30, 32), (22, 38)]
)

pygame.draw.polygon(
    nave,
    (255, 180, 40),
    [(22, 45), (30, 60), (38, 45)]
)

guardar_imagen("nave.png", nave)


# 2. METEORITO
meteorito = pygame.Surface((60, 60), pygame.SRCALPHA)

pygame.draw.circle(
    meteorito,
    (130, 120, 110),
    (30, 30),
    26
)

pygame.draw.circle(
    meteorito,
    (90, 80, 75),
    (18, 20),
    7
)

pygame.draw.circle(
    meteorito,
    (170, 155, 140),
    (40, 38),
    6
)

pygame.draw.circle(
    meteorito,
    (100, 90, 85),
    (38, 15),
    4
)

guardar_imagen("meteorito.png", meteorito)


# 3. ENEMIGO
enemigo = pygame.Surface((60, 60), pygame.SRCALPHA)

pygame.draw.polygon(
    enemigo,
    (230, 50, 60),
    [(30, 55), (5, 12), (30, 25), (55, 12)]
)

pygame.draw.polygon(
    enemigo,
    (255, 150, 150),
    [(30, 48), (18, 20), (30, 28), (42, 20)]
)

guardar_imagen("enemigo.png", enemigo)


# 4. ENEMIGO RESISTENTE
enemigo_resistente = pygame.Surface((70, 70), pygame.SRCALPHA)

pygame.draw.polygon(
    enemigo_resistente,
    (150, 60, 230),
    [(35, 65), (3, 15), (35, 28), (67, 15)]
)

pygame.draw.polygon(
    enemigo_resistente,
    (220, 170, 255),
    [(35, 55), (20, 23), (35, 32), (50, 23)]
)

pygame.draw.circle(
    enemigo_resistente,
    (255, 220, 80),
    (35, 35),
    6
)

guardar_imagen("enemigo_resistente.png", enemigo_resistente)


# Finalizar Pygame
pygame.quit()

print("\n¡Todos los recursos gráficos fueron creados correctamente!")
