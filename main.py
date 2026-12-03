
import asyncio
import random
import pygame

from config import *
from entidades import (
    Nave,
    Disparo,
    Meteorito,
    Enemigo,
    DisparoEnemigo,
    Explosion
)
from menu import MenuPrincipal


pygame.init()

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("DEFENSA ESPACIAL 2D")

reloj = pygame.time.Clock()

fuente = pygame.font.SysFont("Arial", 24, bold=True)
fuente_grande = pygame.font.SysFont("Arial", 52, bold=True)
fuente_pequena = pygame.font.SysFont("Arial", 18)

# MENÚ PRINCIPAL
menu = MenuPrincipal()

# GRUPOS DE SPRITES
todos = pygame.sprite.Group()
nave_grupo = pygame.sprite.Group()
disparos = pygame.sprite.Group()
meteoritos = pygame.sprite.Group()
enemigos = pygame.sprite.Group()
disparos_enemigos = pygame.sprite.Group()
explosiones = pygame.sprite.Group()

# VARIABLES DEL JUEGO
nave = None
puntuacion = 0
vidas = VIDAS_INICIALES
nivel_actual = 0
eliminados_nivel = 0

estado = "MENU"

ultimo_meteorito = 0
ultimo_enemigo = 0
ultimo_disparo = 0

invulnerable_hasta = 0

estrellas = [
    [random.randint(0, ANCHO), random.randint(0, ALTO)]
    for _ in range(80)
]


def crear_nave():
    global nave

    nave = Nave()

    todos.add(nave)
    nave_grupo.add(nave)


def limpiar_grupos():
    todos.empty()
    nave_grupo.empty()
    disparos.empty()
    meteoritos.empty()
    enemigos.empty()
    disparos_enemigos.empty()
    explosiones.empty()


def iniciar_nivel(indice):
    global nivel_actual
    global eliminados_nivel
    global ultimo_meteorito
    global ultimo_enemigo
    global invulnerable_hasta

    limpiar_grupos()

    nivel_actual = indice
    eliminados_nivel = 0

    ultimo_meteorito = pygame.time.get_ticks()
    ultimo_enemigo = pygame.time.get_ticks()

    invulnerable_hasta = pygame.time.get_ticks() + 800

    crear_nave()


def mostrar_texto(texto, fuente_usada, color, x, y, centrado=True):
    imagen = fuente_usada.render(texto, True, color)
    rect = imagen.get_rect()

    if centrado:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    pantalla.blit(imagen, rect)


def dibujar_estrellas(dt):
    for estrella in estrellas:
        estrella[1] += 70 * dt

        if estrella[1] > ALTO:
            estrella[1] = 0
            estrella[0] = random.randint(0, ANCHO)

        pygame.draw.circle(
            pantalla,
            BLANCO,
            (int(estrella[0]), int(estrella[1])),
            1
        )


def dibujar_interfaz():
    nivel = NIVELES[nivel_actual]

    mostrar_texto(
        f"PUNTOS: {puntuacion}",
        fuente,
        BLANCO,
        20,
        15,
        False
    )

    mostrar_texto(
        f"VIDAS: {vidas}",
        fuente,
        (255, 100, 100),
        ANCHO - 130,
        15,
        False
    )

    mostrar_texto(
        f"NIVEL {nivel_actual + 1}: {nivel['nombre']}",
        fuente,
        AMARILLO,
        ANCHO // 2,
        25
    )

    mostrar_texto(
        f"OBJETIVO: {eliminados_nivel}/{nivel['objetivo']}",
        fuente_pequena,
        BLANCO,
        ANCHO // 2,
        55
    )


def crear_explosion(x, y):
    explosion = Explosion(x, y)

    todos.add(explosion)
    explosiones.add(explosion)


def perder_vida():
    global vidas
    global invulnerable_hasta
    global estado

    tiempo = pygame.time.get_ticks()

    if tiempo < invulnerable_hasta:
        return

    vidas -= 1
    invulnerable_hasta = tiempo + INVULNERABILIDAD_MS

    crear_explosion(nave.rect.centerx, nave.rect.centery)

    if vidas <= 0:
        estado = "DERROTA"


def disparar_jugador():
    global ultimo_disparo

    tiempo = pygame.time.get_ticks()

    if tiempo - ultimo_disparo < INTERVALO_DISPARO:
        return

    if nave is None:
        return

    disparo = Disparo(
        nave.rect.centerx,
        nave.rect.top
    )

    todos.add(disparo)
    disparos.add(disparo)

    ultimo_disparo = tiempo


def actualizar_juego(dt):
    global puntuacion
    global eliminados_nivel
    global ultimo_meteorito
    global ultimo_enemigo
    global estado

    tiempo = pygame.time.get_ticks()
    nivel = NIVELES[nivel_actual]

    todos.update(dt)

    # CREAR METEORITOS
    if tiempo - ultimo_meteorito >= nivel["intervalo_meteorito"]:

        velocidad = random.randint(130, 190)
        velocidad *= nivel["velocidad_meteorito"]

        meteorito = Meteorito(velocidad)

        todos.add(meteorito)
        meteoritos.add(meteorito)

        ultimo_meteorito = tiempo

    # CREAR ENEMIGOS
    if nivel["intervalo_enemigo"] > 0:

        if tiempo - ultimo_enemigo >= nivel["intervalo_enemigo"]:

            enemigo = Enemigo(
                nivel["velocidad_enemigo"],
                nivel["resistencia_enemigo"],
                nivel["enemigos_disparan"]
            )

            todos.add(enemigo)
            enemigos.add(enemigo)

            ultimo_enemigo = tiempo

    # DISPAROS ENEMIGOS
    if nivel["enemigos_disparan"]:

        for enemigo in list(enemigos):

            if tiempo - enemigo.ultimo_disparo >= enemigo.intervalo_disparo:

                disparo = DisparoEnemigo(
                    enemigo.rect.centerx,
                    enemigo.rect.bottom
                )

                todos.add(disparo)
                disparos_enemigos.add(disparo)

                enemigo.ultimo_disparo = tiempo

    # DISPAROS CONTRA METEORITOS
    impactos = pygame.sprite.groupcollide(
        meteoritos,
        disparos,
        True,
        True
    )

    for meteorito, proyectiles in impactos.items():

        puntuacion += PUNTOS_METEORITO
        eliminados_nivel += 1

        crear_explosion(
            meteorito.rect.centerx,
            meteorito.rect.centery
        )

    # DISPAROS CONTRA ENEMIGOS
    impactos_enemigos = pygame.sprite.groupcollide(
        enemigos,
        disparos,
        False,
        True
    )

    for enemigo, proyectiles in impactos_enemigos.items():

        enemigo.resistencia -= len(proyectiles)

        if enemigo.resistencia <= 0:

            puntuacion += (
                PUNTOS_ENEMIGO_RESISTENTE
                if nivel["resistencia_enemigo"] > 1
                else PUNTOS_ENEMIGO
            )

            eliminados_nivel += 1

            crear_explosion(
                enemigo.rect.centerx,
                enemigo.rect.centery
            )

            enemigo.kill()

    # METEORITOS CONTRA LA NAVE
    if tiempo >= invulnerable_hasta:

        impactos_nave = pygame.sprite.spritecollide(
            nave,
            meteoritos,
            True
        )

        if impactos_nave:
            perder_vida()

    # ENEMIGOS CONTRA LA NAVE
    if tiempo >= invulnerable_hasta:

        impactos_nave = pygame.sprite.spritecollide(
            nave,
            enemigos,
            True
        )

        if impactos_nave:
            perder_vida()

    # DISPAROS ENEMIGOS CONTRA LA NAVE
    if tiempo >= invulnerable_hasta:

        impactos_nave = pygame.sprite.spritecollide(
            nave,
            disparos_enemigos,
            True
        )

        if impactos_nave:
            perder_vida()

    # COMPROBAR OBJETIVO DEL NIVEL
    if eliminados_nivel >= nivel["objetivo"]:

        puntuacion += BONO_NIVEL

        if nivel_actual == len(NIVELES) - 1:
            estado = "VICTORIA"
        else:
            estado = "NIVEL_COMPLETADO"


def dibujar_juego(dt):
    pantalla.fill(NEGRO)

    dibujar_estrellas(dt)

    tiempo = pygame.time.get_ticks()

    # PARPADEO DE LA NAVE
    if tiempo >= invulnerable_hasta:
        todos.draw(pantalla)
    else:
        if (tiempo // 100) % 2 == 0:
            nave_grupo.draw(pantalla)

        for grupo in (
            disparos,
            meteoritos,
            enemigos,
            disparos_enemigos,
            explosiones
        ):
            grupo.draw(pantalla)

    dibujar_interfaz()


def pantalla_nivel_completado():
    pantalla.fill(NEGRO)

    mostrar_texto(
        "¡NIVEL COMPLETADO!",
        fuente_grande,
        VERDE,
        ANCHO // 2,
        ALTO // 2 - 50
    )

    mostrar_texto(
        "Presiona ESPACIO para continuar",
        fuente,
        BLANCO,
        ANCHO // 2,
        ALTO // 2 + 20
    )

    mostrar_texto(
        f"Puntuacion: {puntuacion}",
        fuente,
        AMARILLO,
        ANCHO // 2,
        ALTO // 2 + 65
    )


def pantalla_final(titulo, color):
    pantalla.fill(NEGRO)

    mostrar_texto(
        titulo,
        fuente_grande,
        color,
        ANCHO // 2,
        ALTO // 2 - 60
    )

    mostrar_texto(
        f"Puntuacion final: {puntuacion}",
        fuente,
        BLANCO,
        ANCHO // 2,
        ALTO // 2
    )

    mostrar_texto(
        "Presiona R para reiniciar",
        fuente,
        AMARILLO,
        ANCHO // 2,
        ALTO // 2 + 60
    )


def reiniciar_juego():
    global puntuacion
    global vidas
    global estado

    puntuacion = 0
    vidas = VIDAS_INICIALES
    estado = "JUGANDO"

    iniciar_nivel(0)


async def main():
    global estado

    ejecutando = True

    while ejecutando:

        dt = reloj.tick(FPS) / 1000

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                ejecutando = False

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_ESCAPE:
                    ejecutando = False

                if estado == "MENU":

                    if evento.key == pygame.K_RETURN:
                        iniciar_nivel(0)
                        estado = "JUGANDO"

                elif estado == "JUGANDO":

                    if evento.key == pygame.K_SPACE:
                        disparar_jugador()

                elif estado == "NIVEL_COMPLETADO":

                    if evento.key == pygame.K_SPACE:
                        iniciar_nivel(nivel_actual + 1)
                        estado = "JUGANDO"

                elif estado in ("VICTORIA", "DERROTA"):

                    if evento.key == pygame.K_r:
                        reiniciar_juego()

            # EVENTOS DEL MENÚ
            if estado == "MENU":

                resultado = menu.procesar_evento(evento)

                if resultado == "JUGAR":
                    iniciar_nivel(0)
                    estado = "JUGANDO"

                elif resultado == "SALIR":
                    ejecutando = False

        # DIBUJAR SEGÚN EL ESTADO
        if estado == "MENU":

            menu.dibujar(pantalla, dt)

        elif estado == "JUGANDO":

            teclas = pygame.key.get_pressed()

            if teclas[pygame.K_SPACE]:
                disparar_jugador()

            actualizar_juego(dt)
            dibujar_juego(dt)

        elif estado == "NIVEL_COMPLETADO":

            pantalla_nivel_completado()

        elif estado == "VICTORIA":

            pantalla_final("¡VICTORIA!", VERDE)

        elif estado == "DERROTA":

            pantalla_final("GAME OVER", ROJO)

        pygame.display.flip()

        await asyncio.sleep(0)

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
