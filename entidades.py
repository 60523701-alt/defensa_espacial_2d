
import math
import os
import random
import pygame

from config import (
    ANCHO, ALTO, HUD, PIE,
    VELOCIDAD_NAVE, INVULNERABLE_MS
)


CARPETA_IMAGENES = os.path.join("assets", "imagenes")


def cargar_imagen(nombre, tamano):
    ruta = os.path.join(CARPETA_IMAGENES, nombre)
    imagen = pygame.image.load(ruta).convert_alpha()
    return pygame.transform.smoothscale(imagen, tamano)


class Nave(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = cargar_imagen("nave.png", (58, 65))
        self.rect = self.image.get_rect(
            midbottom=(ANCHO // 2, ALTO - PIE - 12)
        )

        self.vidas = 3
        self.velocidad = VELOCIDAD_NAVE
        self.ultima_colision = 0
        self.invulnerable = False

    def update(self, teclas, dt):
        direccion = 0

        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            direccion -= 1

        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            direccion += 1

        self.rect.x += int(direccion * self.velocidad * dt)

        self.rect.left = max(8, self.rect.left)
        self.rect.right = min(ANCHO - 8, self.rect.right)

    def recibir_danio(self):
        ahora = pygame.time.get_ticks()

        if ahora - self.ultima_colision < INVULNERABLE_MS:
            return False

        self.ultima_colision = ahora
        self.vidas -= 1
        return True

    def dibujar(self, pantalla):
        ahora = pygame.time.get_ticks()

        if (
            ahora - self.ultima_colision < INVULNERABLE_MS
            and (ahora // 100) % 2 == 0
        ):
            return

        pantalla.blit(self.image, self.rect)


class Bala(pygame.sprite.Sprite):
    def __init__(self, x, y, velocidad=-600, enemiga=False):
        super().__init__()

        self.image = pygame.Surface((6, 18), pygame.SRCALPHA)

        color = (255, 80, 100) if enemiga else (0, 240, 255)

        pygame.draw.rect(
            self.image,
            color,
            (0, 0, 6, 18),
            border_radius=3
        )

        self.rect = self.image.get_rect(center=(x, y))
        self.velocidad = velocidad

    def update(self, dt):
        self.rect.y += int(self.velocidad * dt)

        if self.rect.bottom < HUD or self.rect.top > ALTO - PIE:
            self.kill()


class Meteorito(pygame.sprite.Sprite):
    def __init__(self, velocidad=180):
        super().__init__()

        self.image = cargar_imagen("meteorito.png", (55, 55))

        x = random.randint(30, ANCHO - 30)
        self.rect = self.image.get_rect(midtop=(x, HUD))

        self.velocidad = velocidad
        self.angulo = 0
        self.rotacion = random.choice([-100, 100])

    def update(self, dt):
        self.rect.y += int(self.velocidad * dt)
        self.angulo += self.rotacion * dt

        if self.rect.top > ALTO - PIE:
            self.kill()


class Enemigo(pygame.sprite.Sprite):
    def __init__(self, x, velocidad=100, resistencia=1):
        super().__init__()

        self.fuerte = resistencia > 1

        nombre = (
            "enemigo_fuerte.png"
            if self.fuerte else "enemigo.png"
        )

        tamano = (65, 58) if self.fuerte else (55, 48)

        self.image = cargar_imagen(nombre, tamano)
        self.rect = self.image.get_rect(midtop=(x, HUD + 10))

        self.velocidad = velocidad
        self.resistencia = resistencia
        self.tiempo = random.uniform(0, 6.28)
        self.velocidad_disparo = random.uniform(1.8, 3.0)
        self.reloj_disparo = 0

    def update(self, dt, objetivo, vecinos):
        self.tiempo += dt

        # Perseguir horizontalmente al jugador
        diferencia = objetivo.rect.centerx - self.rect.centerx

        if abs(diferencia) > 8:
            direccion = 1 if diferencia > 0 else -1
            self.rect.x += int(
                direccion * self.velocidad * 0.45 * dt
            )

        # Separarse de otros enemigos
        for otro in vecinos:
            if otro is self or not otro.alive():
                continue

            distancia = self.rect.centerx - otro.rect.centerx

            if abs(distancia) < 48:
                signo = 1 if distancia >= 0 else -1
                self.rect.x += int(
                    signo * self.velocidad * 0.25 * dt
                )

        # Movimiento evasivo
        desplazamiento = math.sin(self.tiempo * 2) * 30
        self.rect.x += int(desplazamiento * dt)

        self.rect.left = max(5, self.rect.left)
        self.rect.right = min(ANCHO - 5, self.rect.right)

        # Avance vertical
        self.rect.y += int(self.velocidad * dt)

        if self.rect.top > ALTO - PIE:
            self.kill()

    def recibir_danio(self):
        if not self.alive():
            return False

        self.resistencia -= 1

        if self.resistencia <= 0:
            self.kill()
            return True

        return False

    def debe_disparar(self, dt):
        self.reloj_disparo += dt

        if self.reloj_disparo >= self.velocidad_disparo:
            self.reloj_disparo = 0
            return True

        return False

class Explosion(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.Surface((64, 64), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(x, y))

        self.tiempo = 0
        self.duracion = 0.35

        pygame.draw.circle(
            self.image,
            (255, 180, 50, 220),
            (32, 32),
            28,
            4
        )

        pygame.draw.circle(
            self.image,
            (255, 80, 40, 180),
            (32, 32),
            17,
            3
        )

    def update(self, dt):
        self.tiempo += dt

        if self.tiempo >= self.duracion:
            self.kill()
