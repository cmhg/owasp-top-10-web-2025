"""Ejecutar desde esta carpeta con python -m unittest -v."""

import hmac
import secrets
import sqlite3
import ssl
import unittest
from contextlib import closing
from unittest.mock import Mock

import libreria as tienda


class PruebasLibreria(unittest.TestCase):
    def test_A01_pedido_privado(self):
        self.assertTrue(tienda.puede_leer_pedido("ana", "ana"))
        self.assertFalse(tienda.puede_leer_pedido("luis", "ana"))
        self.assertFalse(tienda.puede_leer_pedido(None, "ana"))

    def test_A02_depuracion_desactivada(self):
        tienda.validar_produccion({"debug": False})
        for config in ({"debug": True}, {}, {"debug": "false"}):
            with self.subTest(config=config), self.assertRaises(ValueError):
                tienda.validar_produccion(config)

    def test_A03_versiones_revisadas(self):
        base = {"libro-pdf": "1.0", "tipos": "2.0"}
        self.assertEqual(tienda.cambios_pendientes(base, base.copy()), set())
        propuesta = {**base, "libro-pdf": "1.1"}
        self.assertEqual(tienda.cambios_pendientes(base, propuesta), {"libro-pdf"})
        self.assertEqual(tienda.cambios_pendientes(base, {"iconos": "1.0"}),
                         {"iconos", "tipos", "libro-pdf"})

    def test_A04_identidad_del_servidor(self):
        contexto = tienda.contexto_envios()
        self.assertTrue(contexto.check_hostname)
        self.assertEqual(contexto.verify_mode, ssl.CERT_REQUIRED)
        self.assertGreaterEqual(contexto.minimum_version, ssl.TLSVersion.TLSv1_2)

    def test_A05_apostrofo_en_autor(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.execute("CREATE TABLE libros (titulo TEXT, autor TEXT)")
            db.executemany("INSERT INTO libros VALUES (?, ?)",
                           [("La isla", "O'Brien"), ("El faro", "Ríos")])
            self.assertEqual(tienda.buscar_por_autor(db, "O'Brien"), ["La isla"])
            self.assertEqual(tienda.buscar_por_autor(db, "Sin coincidencias"), [])

    def test_A06_limite_acumulado(self):
        self.assertTrue(tienda.admite_reembolso(3000, 0, 2000))
        self.assertFalse(tienda.admite_reembolso(3000, 2000, 2000))
        self.assertTrue(tienda.admite_reembolso(3000, 2000, 1000))
        self.assertFalse(tienda.admite_reembolso(3000, 3000, 1))
        self.assertFalse(tienda.admite_reembolso(3000, 0, -1))

    def test_A07_cierre_de_sesion(self):
        sesiones = {"mesa": "ana", "movil": "ana"}
        tienda.cerrar_sesion(sesiones, "mesa")
        self.assertNotIn("mesa", sesiones)
        self.assertEqual(sesiones["movil"], "ana")

    def test_A08_integridad_del_aviso(self):
        clave = secrets.token_bytes(32)
        mensaje = b"pedido=42&centimos=3000"
        etiqueta = hmac.digest(clave, mensaje, "sha256")
        self.assertTrue(tienda.aviso_autentico(clave, mensaje, etiqueta))
        self.assertFalse(tienda.aviso_autentico(clave, b"pedido=42&centimos=3100", etiqueta))
        self.assertFalse(tienda.aviso_autentico(clave, mensaje, b""))

    def test_A09_alta_con_alerta(self):
        registro, avisos = [], []
        tienda.registrar_alta_admin("operador7", "cuenta42", registro.append, avisos.append)
        self.assertEqual(len(registro), 1)
        self.assertEqual(avisos, registro)
        self.assertEqual(set(registro[0]), {"accion", "actor", "cuenta", "fecha"})
        self.assertEqual(registro[0]["accion"], "alta_admin")
        self.assertEqual(registro[0]["actor"], "operador7")
        self.assertEqual(registro[0]["cuenta"], "cuenta42")

    def test_A10_pago_sin_respuesta(self):
        consulta = Mock(side_effect=TimeoutError)
        self.assertEqual(tienda.estado_pago(consulta), "pendiente")
        consulta.assert_called_once_with()
        self.assertEqual(tienda.estado_pago(lambda: "desconocido"), "pendiente")
        self.assertEqual(tienda.estado_pago(lambda: "confirmado"), "confirmado")
        self.assertEqual(tienda.estado_pago(lambda: "rechazado"), "rechazado")


if __name__ == "__main__":
    unittest.main()
