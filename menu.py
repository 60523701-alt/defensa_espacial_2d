
import pygame
import random
import math

from config import ANCHO, ALTO


class Boton:
    def __init__(self, x, y, ancho, alto, texto):
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.texto = texto
        self.hover = False
        self.fuente = pygame.font.SysFont("Arial", 25, bold=True)

    def dibujar(self, pantalla):
        color = (0, 190, 255) if self.hover else (15, 45, 75)
        borde = (100, 240, 255)

        superficie = pygame.Surface(
            (self.rect.width + 20, self.rect.height + 20),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            superficie,
            (0, 150, 255, 35),
            (0, 0, self.rect.width + 20, self.rect.height + 20),
            border_radius=15
        )

        pantalla.blit(
            superficie,
            (self.rect.x - 10, self.rect.y - 10)
        )

        pygame.draw.rect(
            pantalla,
            color,
            self.rect,
            border_radius=10
        )

        pygame.draw.rect(
            pantalla,
            borde,
            self.rect,
            width=2,
            border_radius=10
        )

        texto = self.fuente.render(
            self.texto,
            True,
            (255, 255, 255)
        )

        pantalla.blit(
            texto,
            texto.get_rect(center=self.rect.center)
        )

    def actualizar(self, posicion):
        self.hover = self.rect.collidepoint(posicion)


class MenuPrincipal:
    def __init__(self):
        self.fuente_titulo = pygame.font.SysFont(
            "Arial",
            58,
            bold=True
        )

        self.fuente_subtitulo = pygame.font.SysFont(
            "Arial",
            20
        )

        self.boton_jugar = Boton(
            ANCHO // 2 - 130,
            285,
            260,
            60,
            "INICIAR PARTIDA"
        )

        self.boton_salir = Boton(
            ANCHO // 2 - 130,
            370,
            260,
            60,
            "SALIR DEL JUEGO"
        )

        self.estrellas = [
            [
                random.randint(0, ANCHO),
                random.randint(0, ALTO),
                random.randint(1, 3)
            ]
            for _ in range(110)
        ]

        self.tiempo = 0

    def actualizar(self, dt):
        self.tiempo += dt

        for estrella in self.estrellas:
            estrella[1] += estrella[2] * 25 * dt

            if estrella[1] > ALTO:
                estrella[0] = random.randint(0, ANCHO)
                estrella[1] = 0

    def dibujar_fondo(self, pantalla):
        pantalla.fill((3, 6, 22))

        for estrella in self.estrellas:
            brillo = random.randint(130, 255)

            pygame.draw.circle(
                pantalla,
                (brillo, brillo, 255),
                (int(estrella[0]), int(estrella[1])),
                estrella[2]
            )

        # Núcleo luminoso del fondo
        centro = (ANCHO // 2, 130)

        for radio in range(170, 20, -15):
            intensidad = max(5, 35 - radio // 6)

            pygame.draw.circle(
                pantalla,
                (0, intensidad, intensidad + 25),
                centro,
                radio,
                width=2
            )

    def dibujar_titulo(self, pantalla):
        desplazamiento = math.sin(self.tiempo * 2) * 4

        titulo = self.fuente_titulo.render(
            "DEFENSA ESPACIAL",
            True,
            (40, 210, 255)
        )

        rect = titulo.get_rect(
            center=(ANCHO // 2, int(125 + desplazamiento))
        )

        # Efecto de brillo
        brillo = self.fuente_titulo.render(
            "DEFENSA ESPACIAL",
            True,
            (0, 100, 180)
        )

        pantalla.blit(brillo, rect.move(3, 3))
        pantalla.blit(titulo, rect)

        subtitulo = self.fuente_subtitulo.render(
            "PROTEGE LA GALAXIA  |  SOBREVIVE A LA INVASION",
            True,
            (160, 220, 255)
        )

        pantalla.blit(
            subtitulo,
            subtitulo.get_rect(
                center=(ANCHO // 2, 195)
            )
        )

    def dibujar(self, pantalla, dt):
        self.actualizar(dt)
        self.dibujar_fondo(pantalla)
        self.dibujar_titulo(pantalla)

        posicion = pygame.mouse.get_pos()

        self.boton_jugar.actualizar(posicion)
        self.boton_salir.actualizar(posicion)

        self.boton_jugar.dibujar(pantalla)
        self.boton_salir.dibujar(pantalla)

        pie = self.fuente_subtitulo.render(
            "SISTEMA DE DEFENSA GALACTICA",
            True,
            (90, 140, 180)
        )

        pantalla.blit(
            pie,
            pie.get_rect(
                center=(ANCHO // 2, ALTO - 35)
            )
        )

    def procesar_evento(self, evento):
        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:

                if self.boton_jugar.rect.collidepoint(evento.pos):
                    return "JUGAR"

                if self.boton_salir.rect.collidepoint(evento.pos):
                    return "SALIR"

        return None
