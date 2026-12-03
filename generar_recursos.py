
import os
import math
import random
import pygame

# Inicializar Pygame
pygame.init()

CARPETA = os.path.join("assets", "imagenes")
os.makedirs(CARPETA, exist_ok=True)

def guardar(nombre, superficie):
    ruta = os.path.join(CARPETA, nombre)
    pygame.image.save(superficie, ruta)
    print(f"Imagen creada: {ruta}")


def crear_nave():
    imagen = pygame.Surface((90, 100), pygame.SRCALPHA)

    # Alas
    pygame.draw.polygon(
        imagen, (0, 110, 220),
        [(45, 5), (5, 82), (45, 65), (85, 82)]
    )

    # Cuerpo
    pygame.draw.polygon(
        imagen, (0, 220, 255),
        [(45, 5), (27, 70), (45, 88), (63, 70)]
    )

    # Cabina
    pygame.draw.ellipse(
        imagen, (220, 250, 255),
        (36, 25, 18, 32)
    )

    # Motores
    pygame.draw.polygon(
        imagen, (255, 120, 30),
        [(32, 75), (38, 75), (35, 98)]
    )
    pygame.draw.polygon(
        imagen, (255, 120, 30),
        [(52, 75), (58, 75), (55, 98)]
    )

    guardar("nave.png", imagen)


def crear_enemigo(nombre, color, fuerte=False):
    imagen = pygame.Surface((85, 75), pygame.SRCALPHA)

    pygame.draw.polygon(
        imagen, color,
        [(42, 5), (80, 35), (65, 65),
         (42, 55), (20, 65), (5, 35)]
    )

    pygame.draw.polygon(
        imagen, (30, 15, 45),
        [(42, 15), (58, 38), (42, 48), (27, 38)]
    )

    pygame.draw.circle(imagen, (255, 40, 90), (28, 37), 5)
    pygame.draw.circle(imagen, (255, 40, 90), (56, 37), 5)

    if fuerte:
        pygame.draw.circle(
            imagen, (255, 220, 70), (42, 36), 29, 3
        )

    guardar(nombre, imagen)


def crear_meteorito():
    imagen = pygame.Surface((75, 75), pygame.SRCALPHA)

    puntos = [
        (37, 2), (62, 12), (73, 37),
        (60, 63), (35, 72), (10, 60),
        (2, 32), (18, 10)
    ]

    pygame.draw.polygon(imagen, (115, 105, 115), puntos)
    pygame.draw.polygon(imagen, (65, 60, 75), puntos, 4)

    pygame.draw.circle(imagen, (75, 65, 70), (27, 29), 9)
    pygame.draw.circle(imagen, (75, 65, 70), (49, 48), 7)

    guardar("meteorito.png", imagen)


def crear_fondo():
    ancho, alto = 540, 720
    imagen = pygame.Surface((ancho, alto))

    imagen.fill((5, 8, 25))
    random.seed(42)

    # Estrellas
    for _ in range(180):
        x = random.randint(0, ancho - 1)
        y = random.randint(0, alto - 1)
        brillo = random.randint(100, 255)
        radio = random.choice([1, 1, 2])

        pygame.draw.circle(
            imagen,
            (brillo, brillo, 255),
            (x, y),
            radio
        )

    # Nebulosas
    capa = pygame.Surface((ancho, alto), pygame.SRCALPHA)

    for _ in range(8):
        x = random.randint(0, ancho)
        y = random.randint(0, alto)
        radio = random.randint(45, 100)

        color = random.choice([
            (0, 100, 255, 12),
            (150, 0, 255, 12),
            (0, 220, 255, 10)
        ])

        pygame.draw.circle(capa, color, (x, y), radio)

    imagen.blit(capa, (0, 0))

    guardar("fondo.png", imagen)


if __name__ == "__main__":
    crear_nave()
    crear_enemigo("enemigo.png", (170, 50, 255))
    crear_enemigo(
        "enemigo_fuerte.png",
        (220, 40, 90),
        fuerte=True
    )
    crear_meteorito()
    crear_fondo()

    pygame.quit()
    print("\n¡Todos los recursos gráficos fueron generados!")
