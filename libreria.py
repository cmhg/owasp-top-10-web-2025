"""Diez controles didácticos para una librería ficticia. Sin servicios externos."""

import hmac
import sqlite3
import ssl
from collections.abc import Callable
from datetime import datetime, timezone


def puede_leer_pedido(usuario: str | None, propietario: str) -> bool:
    """A01. Ambos identificadores proceden del servidor."""
    return bool(usuario) and usuario == propietario


def validar_produccion(configuracion: dict) -> None:
    """A02. Rechazar el despliegue si falta una decisión explícita."""
    if configuracion.get("debug") is not False:
        raise ValueError("Desactiva la depuración antes de publicar")


def cambios_pendientes(aprobadas: dict[str, str], propuestas: dict[str, str]) -> set[str]:
    """A03. Comparar dos inventarios de versiones, incluidas las bajas."""
    nombres = aprobadas.keys() | propuestas.keys()
    return {n for n in nombres if aprobadas.get(n) != propuestas.get(n)}


def contexto_envios() -> ssl.SSLContext:
    """A04. Preparar el cliente TLS que usaría el servicio de envíos."""
    contexto = ssl.create_default_context()
    if contexto.minimum_version < ssl.TLSVersion.TLSv1_2:
        contexto.minimum_version = ssl.TLSVersion.TLSv1_2
    return contexto


def buscar_por_autor(db: sqlite3.Connection, autor: str) -> list[str]:
    """A05. El motor recibe por separado la consulta y el nombre."""
    filas = db.execute("SELECT titulo FROM libros WHERE autor = ? ORDER BY titulo", (autor,))
    return [titulo for (titulo,) in filas]


def admite_reembolso(cobrado: int, devuelto: int, solicitado: int) -> bool:
    """A06. Importes en céntimos. La escritura concurrente queda fuera del ejemplo."""
    return 0 <= devuelto <= cobrado and 0 < solicitado <= cobrado - devuelto


def cerrar_sesion(sesiones: dict[str, str], identificador: str) -> None:
    """A07. Invalidar la sesión en el registro del servidor."""
    sesiones.pop(identificador, None)


def aviso_autentico(clave: bytes, mensaje: bytes, etiqueta: bytes) -> bool:
    """A08. Verificar el mensaje original antes de interpretar su contenido."""
    esperada = hmac.digest(clave, mensaje, "sha256")
    return hmac.compare_digest(esperada, etiqueta)


def registrar_alta_admin(actor: str, cuenta: str, registrar: Callable, alertar: Callable) -> None:
    """A09. La política de la librería exige un aviso por cada alta de administrador."""
    evento = {
        "accion": "alta_admin",
        "actor": actor,
        "cuenta": cuenta,
        "fecha": datetime.now(timezone.utc).isoformat(),
    }
    registrar(evento)
    alertar(evento)


def estado_pago(consultar: Callable[[], str]) -> str:
    """A10. Una respuesta incierta requiere conciliación antes de actuar."""
    try:
        estado = consultar()
    except TimeoutError:
        return "pendiente"
    return estado if estado in ("confirmado", "rechazado") else "pendiente"
