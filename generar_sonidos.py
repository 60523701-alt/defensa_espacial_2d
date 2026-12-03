
import os
import wave
import struct
import math
import random

CARPETA = os.path.join("assets", "sonidos")
os.makedirs(CARPETA, exist_ok=True)

FRECUENCIA = 44100


def crear_sonido(nombre, duracion, tipo):
    muestras = int(FRECUENCIA * duracion)
    datos = []

    for i in range(muestras):
        t = i / FRECUENCIA
        progreso = i / muestras

        if tipo == "disparo":
            frecuencia = 900 - 600 * progreso
            volumen = 0.35 * (1 - progreso)
            valor = math.sin(2 * math.pi * frecuencia * t)

        elif tipo == "impacto":
            frecuencia = 180 - 120 * progreso
            volumen = 0.55 * (1 - progreso)
            valor = random.uniform(-1, 1) * 0.7
            valor += math.sin(2 * math.pi * frecuencia * t) * 0.3

        elif tipo == "victoria":
            frecuencia = 440 if progreso < 0.33 else (
                554 if progreso < 0.66 else 659
            )
            volumen = 0.30
            valor = math.sin(2 * math.pi * frecuencia * t)

        elif tipo == "derrota":
            frecuencia = 400 - 280 * progreso
            volumen = 0.35 * (1 - progreso * 0.5)
            valor = math.sin(2 * math.pi * frecuencia * t)

        else:
            frecuencia = 440
            volumen = 0.2
            valor = math.sin(2 * math.pi * frecuencia * t)

        muestra = int(
            max(-1, min(1, valor * volumen)) * 32767
        )
        datos.append(struct.pack("<h", muestra))

    ruta = os.path.join(CARPETA, nombre)

    with wave.open(ruta, "wb") as archivo:
        archivo.setnchannels(1)
        archivo.setsampwidth(2)
        archivo.setframerate(FRECUENCIA)
        archivo.writeframes(b"".join(datos))

    print(f"Sonido creado: {ruta}")


if __name__ == "__main__":
    random.seed(42)

    crear_sonido("disparo.wav", 0.18, "disparo")
    crear_sonido("impacto.wav", 0.30, "impacto")
    crear_sonido("victoria.wav", 1.20, "victoria")
    crear_sonido("derrota.wav", 1.40, "derrota")

    print("\n¡Todos los sonidos fueron generados!")
