
import pygame
import os

from config import (
    ANCHO, ALTO, HUD, PIE,
    BLANCO, CELESTE, VIOLETA,
    AMARILLO, ROJO, VERDE, FONDO
)


FUENTE_TITULO = None
FUENTE_NORMAL = None
FUENTE_PEQUENA = None


def inicializar_fuentes():
    global FUENTE_TITULO, FUENTE_NORMAL, FUENTE_PEQUENA

    FUENTE_TITULO = pygame.font.SysFont("consolas", 42, bold=True)
    FUENTE_NORMAL = pygame.font.SysFont("consolas", 22)
    FUENTE_PEQUENA = pygame.font.SysFont("consolas", 16)


def texto(pantalla, contenido, x, y, fuente=None, color=BLANCO, centro=True):
    if fuente is None:
        fuente = FUENTE_NORMAL

    imagen = fuente.render(str(contenido), True, color)
    rect = imagen.get_rect()

    if centro:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    pantalla.blit(imagen, rect)


def dibujar_fondo(pantalla, imagen, desplazamiento=0):
    if imagen:
        alto = imagen.get_height()
        desplazamiento = int(desplazamiento) % alto

        pantalla.blit(imagen, (0, desplazamiento))
        pantalla.blit(imagen, (0, desplazamiento - alto))
    else:
        pantalla.fill(FONDO)


def panel(pantalla, rect, color=CELESTE):
    pygame.draw.rect(
        pantalla,
        (8, 15, 38),
        rect,
        border_radius=12
    )

    pygame.draw.rect(
        pantalla,
        color,
        rect,
        width=2,
        border_radius=12
    )


class Boton:
    def __init__(self, x, y, ancho, alto, etiqueta, accion):
        self.rect = pygame.Rect(x, y, ancho, alto)
        self.etiqueta = etiqueta
        self.accion = accion
        self.activo = False

    def dibujar(self, pantalla):
        color = CELESTE if self.activo else VIOLETA

        pygame.draw.rect(
            pantalla,
            (10, 20, 45),
            self.rect,
            border_radius=10
        )

        pygame.draw.rect(
            pantalla,
            color,
            self.rect,
            width=3,
            border_radius=10
        )

        texto(
            pantalla,
            self.etiqueta,
            self.rect.centerx,
            self.rect.centery,
            FUENTE_NORMAL,
            BLANCO
        )

    def actualizar(self, posicion):
        self.activo = self.rect.collidepoint(posicion)

    def manejar_evento(self, evento):
        if (
            evento.type == pygame.MOUSEBUTTONDOWN
            and evento.button == 1
            and self.rect.collidepoint(evento.pos)
        ):
            return self.accion

        return None


def dibujar_hud(pantalla, nombre, puntos, vidas, oleada):
    pygame.draw.rect(
        pantalla,
        (8, 13, 35),
        (0, 0, ANCHO, HUD)
    )

    pygame.draw.line(
        pantalla,
        CELESTE,
        (0, HUD),
        (ANCHO, HUD),
        2
    )

    texto(
        pantalla,
        f"JUGADOR: {nombre}",
        15,
        12,
        FUENTE_PEQUENA,
        BLANCO,
        False
    )

    texto(
        pantalla,
        f"PUNTOS: {puntos}",
        15,
        39,
        FUENTE_PEQUENA,
        AMARILLO,
        False
    )

    texto(
        pantalla,
        f"OLEADA: {oleada}",
        330,
        12,
        FUENTE_PEQUENA,
        CELESTE,
        False
    )

    texto(
        pantalla,
        f"VIDAS: {vidas}",
        330,
        39,
        FUENTE_PEQUENA,
        ROJO,
        False
    )


def dibujar_pie(pantalla):
    pygame.draw.rect(
        pantalla,
        (8, 13, 35),
        (0, ALTO - PIE, ANCHO, PIE)
    )

    pygame.draw.line(
        pantalla,
        VIOLETA,
        (0, ALTO - PIE),
        (ANCHO, ALTO - PIE),
        2
    )

    texto(
        pantalla,
        "STELLAR ASSAULT",
        ANCHO // 2,
        ALTO - PIE // 2,
        FUENTE_PEQUENA,
        CELESTE
    )


def dibujar_menu(pantalla, botones):
    texto(
        pantalla,
        "STELLAR",
        ANCHO // 2,
        145,
        FUENTE_TITULO,
        CELESTE
    )

    texto(
        pantalla,
        "ASSAULT",
        ANCHO // 2,
        195,
        FUENTE_TITULO,
        VIOLETA
    )

    texto(
        pantalla,
        "SUPERVIVENCIA GALACTICA",
        ANCHO // 2,
        245,
        FUENTE_PEQUENA,
        BLANCO
    )

    for boton in botones:
        boton.dibujar(pantalla)


def dibujar_ranking(pantalla, registros):
    caja = pygame.Rect(35, 105, ANCHO - 70, 510)
    panel(pantalla, caja)

    texto(
        pantalla,
        "TOP 10 GALACTICO",
        ANCHO // 2,
        140,
        FUENTE_TITULO,
        AMARILLO
    )

    texto(
        pantalla,
        "POS.   JUGADOR       PUNTOS   OLEADA",
        ANCHO // 2,
        195,
        FUENTE_PEQUENA,
        CELESTE
    )

    for i, registro in enumerate(registros[:10]):
        y = 235 + i * 32

        nombre = registro["nombre"][:12]
        puntos = registro["puntos"]
        oleada = registro["oleada"]

        linea = (
            f"{i + 1:02d}   {nombre:<12} "
            f"{puntos:>6}   {oleada:>3}"
        )

        texto(
            pantalla,
            linea,
            ANCHO // 2,
            y,
            FUENTE_PEQUENA,
            BLANCO
        )


def dibujar_instrucciones(pantalla):
    caja = pygame.Rect(35, 130, ANCHO - 70, 440)
    panel(pantalla, caja)

    texto(
        pantalla,
        "INSTRUCCIONES",
        ANCHO // 2,
        170,
        FUENTE_TITULO,
        CELESTE
    )

    instrucciones = [
        "MOVER: A / D o FLECHAS",
        "DISPARAR: ESPACIO",
        "PAUSAR: P o ESC",
        "DESTRUYE LOS ENEMIGOS",
        "ESQUIVA LOS METEORITOS",
        "SUPERA LAS CINCO OLEADAS",
        "SOBREVIVE A LAS OLEADAS INFINITAS",
        "",
        "TIENES TRES VIDAS"
    ]

    for i, linea in enumerate(instrucciones):
        texto(
            pantalla,
            linea,
            ANCHO // 2,
            235 + i * 34,
            FUENTE_PEQUENA,
            BLANCO
        )


def dibujar_mensaje(pantalla, titulo, subtitulo="", color=CELESTE):
    caja = pygame.Rect(45, 270, ANCHO - 90, 180)
    panel(pantalla, caja, color)

    texto(
        pantalla,
        titulo,
        ANCHO // 2,
        325,
        FUENTE_TITULO,
        color
    )

    if subtitulo:
        texto(
            pantalla,
            subtitulo,
            ANCHO // 2,
            385,
            FUENTE_PEQUENA,
            BLANCO
        )
