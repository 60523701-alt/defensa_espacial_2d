
import asyncio
import math
import os
import pygame

from config import (
    ANCHO, ALTO, FPS, HUD, PIE,
    CELESTE, VIOLETA, AMARILLO, ROJO, BLANCO,
    VIDAS_INICIALES, DISPARO_MS,
    MAX_ENEMIGOS, MAX_PROYECTILES_ENEMIGOS,
    NIVELES, configuracion_oleada
)

from entidades import Nave, Bala, Meteorito, Enemigo, Explosion
from ranking import cargar_ranking, validar_nombre, registrar_puntaje
from interfaz import (
    Boton, inicializar_fuentes, dibujar_fondo,
    dibujar_menu, dibujar_hud, dibujar_pie,
    dibujar_ranking, dibujar_instrucciones,
    dibujar_mensaje, texto, panel,
    FUENTE_TITULO, FUENTE_NORMAL, FUENTE_PEQUENA
)


CARPETA_IMAGENES = os.path.join("assets", "imagenes")
CARPETA_SONIDOS = os.path.join("assets", "sonidos")


def cargar_fondo():
    ruta = os.path.join(CARPETA_IMAGENES, "fondo.png")
    imagen = pygame.image.load(ruta).convert()
    return pygame.transform.scale(imagen, (ANCHO, ALTO))


def cargar_sonido(nombre):
    ruta = os.path.join(CARPETA_SONIDOS, nombre)

    try:
        return pygame.mixer.Sound(ruta)
    except (pygame.error, FileNotFoundError):
        return None


def reproducir(sonido):
    if sonido:
        sonido.play()


def crear_botones_menu():
    x = ANCHO // 2 - 125

    return [
        Boton(x, 330, 250, 52, "JUGAR", "jugar"),
        Boton(x, 400, 250, 52, "RANKING", "ranking"),
        Boton(x, 470, 250, 52, "INSTRUCCIONES", "instrucciones"),
        Boton(x, 540, 250, 52, "SALIR", "salir")
    ]


def crear_botones_volver():
    return [
        Boton(
            ANCHO // 2 - 100,
            570,
            200,
            48,
            "VOLVER",
            "menu"
        )
    ]


def crear_partida():
    nave = Nave()
    nave.vidas = VIDAS_INICIALES

    grupo_nave = pygame.sprite.GroupSingle(nave)
    balas = pygame.sprite.Group()
    balas_enemigas = pygame.sprite.Group()
    meteoritos = pygame.sprite.Group()
    enemigos = pygame.sprite.Group()
    explosiones = pygame.sprite.Group()

    return (
        nave,
        grupo_nave,
        balas,
        balas_enemigas,
        meteoritos,
        enemigos,
        explosiones
    )


async def main():
    pygame.init()

    try:
        pygame.mixer.init()
    except pygame.error:
        pass

    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption(
        "STELLAR ASSAULT - Supervivencia Galactica"
    )

    reloj = pygame.time.Clock()
    inicializar_fuentes()

    fondo = cargar_fondo()

    sonido_disparo = cargar_sonido("disparo.wav")
    sonido_impacto = cargar_sonido("impacto.wav")
    sonido_victoria = cargar_sonido("victoria.wav")
    sonido_derrota = cargar_sonido("derrota.wav")

    estado = "MENU"
    botones = crear_botones_menu()

    nombre = ""
    puntos = 0
    oleada = 1
    eliminados = 0

    (
        nave,
        grupo_nave,
        balas,
        balas_enemigas,
        meteoritos,
        enemigos,
        explosiones
    ) = crear_partida()

    ultimo_disparo = 0
    ultimo_meteorito = 0
    ultimo_enemigo = 0

    tiempo_fondo = 0
    tiempo_entre_oleadas = 0
    partida_registrada = False

    ejecutando = True

    while ejecutando:

        dt = min(reloj.tick(FPS) / 1000, 0.05)
        ahora = pygame.time.get_ticks()

        tiempo_fondo += 35 * dt

        posicion_mouse = pygame.mouse.get_pos()

        for boton in botones:
            boton.actualizar(posicion_mouse)

        # EVENTOS
        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                ejecutando = False

            if evento.type == pygame.KEYDOWN:

                if estado == "MENU":

                    if evento.key == pygame.K_RETURN:
                        estado = "NOMBRE"

                elif estado == "NOMBRE":

                    if evento.key == pygame.K_BACKSPACE:
                        nombre = nombre[:-1]

                    elif evento.key == pygame.K_RETURN:

                        if validar_nombre(nombre):
                            nombre = nombre.strip()
                            puntos = 0
                            oleada = 1
                            eliminados = 0
                            partida_registrada = False

                            (
                                nave,
                                grupo_nave,
                                balas,
                                balas_enemigas,
                                meteoritos,
                                enemigos,
                                explosiones
                            ) = crear_partida()

                            ultimo_disparo = 0
                            ultimo_meteorito = ahora
                            ultimo_enemigo = ahora

                            estado = "JUGANDO"

                    elif evento.unicode.isalnum() or evento.unicode == " ":

                        if len(nombre) < 15:
                            nombre += evento.unicode

                elif estado == "JUGANDO":

                    if evento.key in (pygame.K_p, pygame.K_ESCAPE):
                        estado = "PAUSA"

                elif estado == "PAUSA":

                    if evento.key in (pygame.K_p, pygame.K_ESCAPE):
                        estado = "JUGANDO"

                elif estado == "DERROTA":

                    if evento.key == pygame.K_RETURN:
                        estado = "MENU"
                        botones = crear_botones_menu()

            # BOTONES
            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:

                for boton in botones:

                    accion = boton.manejar_evento(evento)

                    if accion == "jugar":
                        nombre = ""
                        estado = "NOMBRE"
                        botones = []

                    elif accion == "ranking":
                        estado = "RANKING"
                        botones = crear_botones_volver()

                    elif accion == "instrucciones":
                        estado = "INSTRUCCIONES"
                        botones = crear_botones_volver()

                    elif accion == "salir":
                        ejecutando = False

                    elif accion == "menu":
                        estado = "MENU"
                        botones = crear_botones_menu()

                    elif accion == "reanudar":
                        estado = "JUGANDO"

        # ACTUALIZAR JUEGO
        if estado == "JUGANDO":

            teclas = pygame.key.get_pressed()
            nave.update(teclas, dt)

            configuracion = configuracion_oleada(oleada)

            # DISPAROS DEL JUGADOR
            if teclas[pygame.K_SPACE]:

                if ahora - ultimo_disparo >= DISPARO_MS:

                    bala = Bala(
                        nave.rect.centerx,
                        nave.rect.top,
                        -600
                    )

                    balas.add(bala)
                    ultimo_disparo = ahora
                    reproducir(sonido_disparo)

            # APARICION DE METEORITOS
            if (
                ahora - ultimo_meteorito
                >= configuracion["intervalo_meteorito"]
            ):

                meteorito = Meteorito(
                    configuracion["velocidad_meteorito"]
                )

                meteoritos.add(meteorito)
                ultimo_meteorito = ahora

            # APARICION DE ENEMIGOS
            if (
                ahora - ultimo_enemigo
                >= configuracion["intervalo_enemigo"]
                and len(enemigos) < MAX_ENEMIGOS
                and eliminados < configuracion["meta"]
            ):

                x = pygame.time.get_ticks() % (ANCHO - 100) + 50

                enemigo = Enemigo(
                    x,
                    configuracion["velocidad_enemigo"],
                    configuracion["resistencia"]
                )

                enemigos.add(enemigo)
                ultimo_enemigo = ahora

            # MOVIMIENTO DE OBJETOS
            balas.update(dt)
            meteoritos.update(dt)

            for enemigo in list(enemigos):

                vecinos = list(enemigos)

                enemigo.update(dt, nave, vecinos)

                if enemigo.alive() and enemigo.debe_disparar(dt):

                    dx = nave.rect.centerx - enemigo.rect.centerx
                    dy = nave.rect.centery - enemigo.rect.centery

                    distancia = max(1, math.hypot(dx, dy))
                    rapidez = 260

                    bala = Bala(
                        enemigo.rect.centerx,
                        enemigo.rect.bottom,
                        velocidad=(dy / distancia) * rapidez,
                        enemiga=True
                    )

                    bala.vx = (dx / distancia) * rapidez

                    if len(balas_enemigas) < MAX_PROYECTILES_ENEMIGOS:
                        balas_enemigas.add(bala)

            # MOVIMIENTO DE DISPAROS ENEMIGOS
            for bala in list(balas_enemigas):

                bala.rect.x += int(getattr(bala, "vx", 0) * dt)
                bala.update(dt)

            # EXPLOSIONES
            explosiones.update(dt)

            # IMPACTOS DE LOS DISPAROS DEL JUGADOR CONTRA ENEMIGOS
            impactos = pygame.sprite.groupcollide(
                enemigos,
                balas,
                False,
                True
            )

            for enemigo, proyectiles in impactos.items():

                for proyectil in proyectiles:

                    destruido = enemigo.recibir_danio()

                    if destruido:

                        puntos += 100
                        eliminados += 1

                        explosion = Explosion(
                            enemigo.rect.centerx,
                            enemigo.rect.centery
                        )

                        explosiones.add(explosion)
                        reproducir(sonido_impacto)

            # IMPACTOS DE BALAS CONTRA METEORITOS
            impactos_meteoritos = pygame.sprite.groupcollide(
                meteoritos,
                balas,
                True,
                True
            )

            for meteorito in impactos_meteoritos:

                puntos += 25

                explosion = Explosion(
                    meteorito.rect.centerx,
                    meteorito.rect.centery
                )

                explosiones.add(explosion)
                reproducir(sonido_impacto)

            # IMPACTOS DE METEORITOS CONTRA LA NAVE
            choques_meteoritos = pygame.sprite.spritecollide(
                nave,
                meteoritos,
                True
            )

            for meteorito in choques_meteoritos:

                if nave.recibir_danio():

                    explosiones.add(
                        Explosion(
                            nave.rect.centerx,
                            nave.rect.centery
                        )
                    )

                    reproducir(sonido_impacto)

            # IMPACTOS DE ENEMIGOS CONTRA LA NAVE
            choques_enemigos = pygame.sprite.spritecollide(
                nave,
                enemigos,
                True
            )

            for enemigo in choques_enemigos:

                if nave.recibir_danio():

                    explosiones.add(
                        Explosion(
                            nave.rect.centerx,
                            nave.rect.centery
                        )
                    )

                    reproducir(sonido_impacto)

            # IMPACTOS DE DISPAROS ENEMIGOS
            choques_balas = pygame.sprite.spritecollide(
                nave,
                balas_enemigas,
                True
            )

            for bala in choques_balas:

                if nave.recibir_danio():

                    explosiones.add(
                        Explosion(
                            nave.rect.centerx,
                            nave.rect.centery
                        )
                    )

                    reproducir(sonido_impacto)

            # CAMBIO DE OLEADA
            if (
                eliminados >= configuracion["meta"]
                and len(enemigos) == 0
            ):

                estado = "ENTRE_OLEADAS"
                tiempo_entre_oleadas = ahora
                reproducir(sonido_victoria)

                balas.empty()
                balas_enemigas.empty()
                meteoritos.empty()

            # DERROTA
            if nave.vidas <= 0:

                estado = "DERROTA"
                reproducir(sonido_derrota)

                if not partida_registrada:

                    registrar_puntaje(nombre, puntos, oleada)
                    partida_registrada = True

                botones = [
                    Boton(
                        ANCHO // 2 - 110,
                        490,
                        220,
                        50,
                        "VOLVER AL MENU",
                        "menu"
                    )
                ]

        # SIGUIENTE OLEADA
        elif estado == "ENTRE_OLEADAS":

            if ahora - tiempo_entre_oleadas >= 2200:

                oleada += 1
                eliminados = 0
                ultimo_enemigo = ahora
                ultimo_meteorito = ahora
                estado = "JUGANDO"

        # DIBUJAR FONDO
        dibujar_fondo(pantalla, fondo, tiempo_fondo)

        # DIBUJAR ESTADOS
        if estado == "MENU":

            dibujar_menu(pantalla, botones)
            dibujar_pie(pantalla)

        elif estado == "NOMBRE":

            caja = pygame.Rect(40, 240, ANCHO - 80, 230)
            panel(pantalla, caja)

            texto(
                pantalla,
                "IDENTIFICACION",
                ANCHO // 2,
                285,
                FUENTE_TITULO,
                CELESTE
            )

            texto(
                pantalla,
                "ESCRIBE TU ALIAS:",
                ANCHO // 2,
                350,
                FUENTE_NORMAL,
                BLANCO
            )

            texto(
                pantalla,
                nombre + "_",
                ANCHO // 2,
                410,
                FUENTE_TITULO,
                AMARILLO
            )

            texto(
                pantalla,
                "3 A 15 CARACTERES - ENTER PARA CONTINUAR",
                ANCHO // 2,
                455,
                FUENTE_PEQUENA,
                BLANCO
            )

            dibujar_pie(pantalla)

        elif estado == "RANKING":

            dibujar_ranking(pantalla, cargar_ranking())

            for boton in botones:
                boton.dibujar(pantalla)

        elif estado == "INSTRUCCIONES":

            dibujar_instrucciones(pantalla)

            for boton in botones:
                boton.dibujar(pantalla)

        elif estado == "JUGANDO":

            dibujar_hud(
                pantalla,
                nombre,
                puntos,
                nave.vidas,
                oleada
            )

            for meteorito in meteoritos:
                pantalla.blit(meteorito.image, meteorito.rect)

            for enemigo in enemigos:
                pantalla.blit(enemigo.image, enemigo.rect)

            for bala in balas:
                pantalla.blit(bala.image, bala.rect)

            for bala in balas_enemigas:
                pantalla.blit(bala.image, bala.rect)

            for explosion in explosiones:
                pantalla.blit(explosion.image, explosion.rect)

            nave.dibujar(pantalla)
            dibujar_pie(pantalla)

        elif estado == "ENTRE_OLEADAS":

            dibujar_mensaje(
                pantalla,
                "OLEADA COMPLETADA",
                f"PREPARATE PARA LA OLEADA {oleada + 1}",
                AMARILLO
            )

            dibujar_pie(pantalla)

        elif estado == "PAUSA":

            dibujar_hud(
                pantalla,
                nombre,
                puntos,
                nave.vidas,
                oleada
            )

            dibujar_mensaje(
                pantalla,
                "JUEGO EN PAUSA",
                "P o ESC PARA CONTINUAR",
                VIOLETA
            )

            dibujar_pie(pantalla)

        elif estado == "DERROTA":

            dibujar_mensaje(
                pantalla,
                "GAME OVER",
                f"{nombre} - PUNTOS: {puntos}",
                ROJO
            )

            texto(
                pantalla,
                f"OLEADA ALCANZADA: {oleada}",
                ANCHO // 2,
                465,
                FUENTE_NORMAL,
                AMARILLO
            )

            for boton in botones:
                boton.dibujar(pantalla)

            dibujar_pie(pantalla)

        pygame.display.flip()

        await asyncio.sleep(0)

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())
