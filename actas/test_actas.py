import unittest
from actas import borrador

BASE = "WEBVTT\n\n1\n00:00:01.000 --> 00:00:02.000\n"


class Pruebas(unittest.TestCase):
    def test_origen(self):
        salida = borrador(BASE + "Ana: Tarea: Validar\npermisos.")
        self.assertIn("## Tareas\n\n- 00:00:01.000 · `Ana` · `Validar permisos.`", salida)

    def test_no_inventa(self):
        salida = borrador(BASE + "Tal vez lo haga mañana.")
        self.assertNotIn("mañana", salida)
        self.assertIn("manual — 1", salida)

    def test_cabecera(self):
        with self.assertRaises(ValueError):
            borrador("archivo incorrecto")

    def test_marcado(self):
        self.assertNotIn("<img", borrador(BASE + "Acuerdo: <img src=x>"))

    def test_windows(self):
        self.assertIn("Sin identificar", borrador((BASE + "Pendiente: Fecha").replace("\n", "\r\n")))
