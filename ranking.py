
import json
import os
import re
import tempfile
from datetime import datetime

from config import TOP

ARCHIVO_RANKING = "ranking.json"


def validar_nombre(nombre):
    """Comprueba que el alias tenga entre 3 y 15 caracteres válidos."""

    if not isinstance(nombre, str):
        return False

    nombre = nombre.strip()

    if not 3 <= len(nombre) <= 15:
        return False

    return all(
        caracter.isalnum() or caracter == " "
        for caracter in nombre
    )


def cargar_ranking():
    """Lee la clasificación guardada."""

    if not os.path.exists(ARCHIVO_RANKING):
        return []

    try:
        with open(ARCHIVO_RANKING, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if not isinstance(datos, list):
            return []

        ranking = []

        for registro in datos:
            if not isinstance(registro, dict):
                continue

            if not isinstance(registro.get("nombre"), str):
                continue

            if not isinstance(registro.get("puntos"), int):
                continue

            if not isinstance(registro.get("oleada"), int):
                continue

            if not isinstance(registro.get("fecha"), str):
                continue

            ranking.append(registro)

        return ordenar_ranking(ranking)[:TOP]

    except (OSError, json.JSONDecodeError):
        return []


def ordenar_ranking(ranking):
    """Ordena por puntos, oleada y fecha."""

    return sorted(
        ranking,
        key=lambda registro: (
            -registro["puntos"],
            -registro["oleada"],
            registro["fecha"]
        )
    )


def guardar_ranking(ranking):
    """Guarda el ranking mediante un archivo temporal."""

    carpeta = os.path.dirname(os.path.abspath(ARCHIVO_RANKING))

    temporal = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            suffix=".tmp",
            dir=carpeta,
            delete=False
        ) as archivo:
            temporal = archivo.name
            json.dump(
                ranking[:TOP],
                archivo,
                ensure_ascii=False,
                indent=4
            )

        os.replace(temporal, ARCHIVO_RANKING)

    finally:
        if temporal and os.path.exists(temporal):
            os.remove(temporal)


def registrar_puntaje(nombre, puntos, oleada):
    """Registra una puntuación y conserva únicamente el TOP 10."""

    nombre = nombre.strip() if isinstance(nombre, str) else ""

    if not validar_nombre(nombre):
        return False

    if (
        not isinstance(puntos, int)
        or isinstance(puntos, bool)
        or puntos < 0
    ):
        return False

    if (
        not isinstance(oleada, int)
        or isinstance(oleada, bool)
        or oleada < 1
    ):
        return False

    ranking = cargar_ranking()

    nuevo_registro = {
        "nombre": nombre,
        "puntos": puntos,
        "oleada": oleada,
        "fecha": datetime.now().isoformat(timespec="seconds")
    }

    ranking.append(nuevo_registro)
    ranking = ordenar_ranking(ranking)[:TOP]

    guardar_ranking(ranking)

    return nuevo_registro in ranking
