
from pathlib import Path
import random
import pygame

from config import (
    ANCHO,
    ALTO,
    VELOCIDAD_NAVE,
    VELOCIDAD_DISPARO,
    VELOCIDAD_DISPARO_ENEMIGO
)

BASE = Path(__file__).resolve().parent
CARPETA_IMAGENES = BASE / "assets" / "imagenes"


def cargar_imagen(nombre):
    ruta = CARPETA_IMAGENES / nombre
    return pygame.image.load(str(ruta)).convert_alpha()


class Nave(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = cargar_imagen("nave.png")
        self.image = pygame.transform.scale(self.image, (60, 60))

        self.rect = self.image.get_rect()
        self.rect.centerx = ANCHO // 2
        self.rect.bottom = ALTO - 20

        self.pos_x = float(self.rect.x)

    def update(self, dt):
        teclas = pygame.key.get_pressed()

        movimiento = 0

        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            movimiento -= 1

        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            movimiento += 1

        self.pos_x += movimiento * VELOCIDAD_NAVE * dt

        self.rect.x = int(self.pos_x)

        if self.rect.left < 0:
            self.rect.left = 0
            self.pos_x = float(self.rect.x)

        if self.rect.right > ANCHO:
            self.rect.right = ANCHO
            self.pos_x = float(self.rect.x)


class Disparo(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((6, 20), pygame.SRCALPHA)
        pygame.draw.rect(
            self.image,
            (80, 220, 255),
            (0, 0, 6, 20),
            border_radius=3
        )

        self.rect = self.image.get_rect(center=(x, y))
        self.pos_y = float(self.rect.y)

    def update(self, dt):
        self.pos_y -= VELOCIDAD_DISPARO * dt
        self.rect.y = int(self.pos_y)

        if self.rect.bottom < 0:
            self.kill()


class Meteorito(pygame.sprite.Sprite):
    def __init__(self, velocidad):
        super().__init__()

        imagen = cargar_imagen("meteorito.png")
        self.image = pygame.transform.scale(imagen, (55, 55))

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, ANCHO - self.rect.width)
        self.rect.y = -self.rect.height

        self.pos_y = float(self.rect.y)
        self.velocidad = velocidad
        self.angulo = random.randint(0, 360)

    def update(self, dt):
        self.pos_y += self.velocidad * dt
        self.rect.y = int(self.pos_y)

        self.angulo += 90 * dt

        imagen = cargar_imagen("meteorito.png")
        imagen = pygame.transform.scale(imagen, (55, 55))

        centro = self.rect.center
        self.image = pygame.transform.rotate(imagen, self.angulo)
        self.rect = self.image.get_rect(center=centro)

        if self.rect.top > ALTO:
            self.kill()


class Enemigo(pygame.sprite.Sprite):
    def __init__(self, velocidad, resistencia=1, dispara=False):
        super().__init__()

        self.resistencia = resistencia
        self.dispara = dispara
        self.velocidad = velocidad

        nombre = (
            "enemigo_resistente.png"
            if resistencia > 1
            else "enemigo.png"
        )

        self.image = cargar_imagen(nombre)
        self.image = pygame.transform.scale(self.image, (60, 60))

        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, ANCHO - self.rect.width)
        self.rect.bottom = 0

        self.pos_y = float(self.rect.y)

        self.ultimo_disparo = pygame.time.get_ticks()
        self.intervalo_disparo = random.randint(1300, 2200)

    def update(self, dt):
        self.pos_y += self.velocidad * dt
        self.rect.y = int(self.pos_y)

        if self.rect.top > ALTO:
            self.kill()


class DisparoEnemigo(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((7, 18), pygame.SRCALPHA)

        pygame.draw.rect(
            self.image,
            (255, 70, 70),
            (0, 0, 7, 18),
            border_radius=3
        )

        self.rect = self.image.get_rect(center=(x, y))
        self.pos_y = float(self.rect.y)

    def update(self, dt):
        self.pos_y += VELOCIDAD_DISPARO_ENEMIGO * dt
        self.rect.y = int(self.pos_y)

        if self.rect.top > ALTO:
            self.kill()


class Explosion(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.frames = []
        self.indice = 0
        self.tiempo = 0

        for radio in (10, 18, 26, 34, 42):
            imagen = pygame.Surface((90, 90), pygame.SRCALPHA)

            pygame.draw.circle(
                imagen,
                (255, 180, 40, 220),
                (45, 45),
                radio
            )

            pygame.draw.circle(
                imagen,
                (255, 70, 30, 180),
                (45, 45),
                max(2, radio // 2)
            )

            self.frames.append(imagen)

        self.image = self.frames[0]
        self.rect = self.image.get_rect(center=(x, y))

    def update(self, dt):
        self.tiempo += dt

        if self.tiempo >= 0.06:
            self.tiempo = 0
            self.indice += 1

            if self.indice >= len(self.frames):
                self.kill()
            else:
                centro = self.rect.center
                self.image = self.frames[self.indice]
                self.rect = self.image.get_rect(center=centro)
