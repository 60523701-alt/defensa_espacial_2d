
import os
import tempfile
import unittest
from unittest.mock import patch

from config import configuracion_oleada
from ranking import validar_nombre, registrar_puntaje, cargar_ranking


class TestLogicaStellarAssault(unittest.TestCase):

    def test_progresion_oleadas(self):
        nivel_seis = configuracion_oleada(6)
        nivel_noventa_y_nueve = configuracion_oleada(99)

        self.assertGreater(nivel_seis["meta"], 30)
        self.assertEqual(nivel_noventa_y_nueve["meta"], 45)
        self.assertLessEqual(
            nivel_noventa_y_nueve["resistencia"], 5
        )

    def test_validacion_nombres(self):
        self.assertTrue(validar_nombre("Jugador123"))
        self.assertTrue(validar_nombre("Piloto Uno"))

        self.assertFalse(validar_nombre("AB"))
        self.assertFalse(validar_nombre("Nombre demasiado largo"))
        self.assertFalse(validar_nombre("Jugador@123"))

    def test_ranking_top_10(self):
        with tempfile.TemporaryDirectory() as carpeta:
            archivo = os.path.join(carpeta, "ranking.json")

            with patch("ranking.ARCHIVO_RANKING", archivo):

                for i in range(12):
                    registrar_puntaje(
                        f"Piloto{i:02d}",
                        (i + 1) * 100,
                        i + 1
                    )

                ranking = cargar_ranking()

                self.assertEqual(len(ranking), 10)
                self.assertEqual(ranking[0]["puntos"], 1200)
                self.assertEqual(ranking[-1]["puntos"], 300)


if __name__ == "__main__":
    unittest.main()
