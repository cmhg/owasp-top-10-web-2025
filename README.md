# OWASP Top 10:2025 · Una librería, diez riesgos web

**Carlos Hernández** · Seguridad de aplicaciones · Python

**¿Cómo puede una librería devolver 40 € por un pedido de 30 €?** Basta con que apruebe dos devoluciones de 20 € y compruebe cada una por separado. Las dos parecen válidas. El error está en la regla que falta.

Para explicar el [OWASP Top 10 de aplicaciones web de 2025](https://owasp.org/Top10/2025/es/), elegí una librería ficticia. En cada caso planteo una situación cotidiana, propongo un control y muestro cómo comprobarlo con una prueba pequeña en Python.

[Ver los controles](libreria.py) · [Ver las diez pruebas](test_libreria.py) · [Ejecutarlas en local](#pruebas-locales)

[Ver los diez diagramas](diagramas/README.md)

## Mapa de la librería

Cada categoría enlaza a su ficha de OWASP en español. Las dos últimas columnas llevan al código de este proyecto.

| ID | Riesgo web | Ejemplo | Prueba |
| --- | --- | --- | --- |
| A01 | [Pérdida de control de acceso](https://owasp.org/Top10/2025/es/A01_2025-Broken_Access_Control/) | [Pedidos privados](libreria.py#L10) | [A01](test_libreria.py#L15) |
| A02 | [Configuración de seguridad incorrecta](https://owasp.org/Top10/2025/es/A02_2025-Security_Misconfiguration/) | [Modo de depuración](libreria.py#L15) | [A02](test_libreria.py#L20) |
| A03 | [Fallos en la cadena de suministro de software](https://owasp.org/Top10/2025/es/A03_2025-Software_Supply_Chain_Failures/) | [Actualización de la biblioteca de PDF](libreria.py#L21) | [A03](test_libreria.py#L26) |
| A04 | [Fallos criptográficos](https://owasp.org/Top10/2025/es/A04_2025-Cryptographic_Failures/) | [Datos de envío](libreria.py#L27) | [A04](test_libreria.py#L34) |
| A05 | [Inyección](https://owasp.org/Top10/2025/es/A05_2025-Injection/) | [Buscador de autores](libreria.py#L35) | [A05](test_libreria.py#L40) |
| A06 | [Diseño inseguro](https://owasp.org/Top10/2025/es/A06_2025-Insecure_Design/) | [Reembolsos parciales](libreria.py#L41) | [A06](test_libreria.py#L48) |
| A07 | [Fallos de autenticación](https://owasp.org/Top10/2025/es/A07_2025-Authentication_Failures/) | [Cierre de sesión](libreria.py#L46) | [A07](test_libreria.py#L55) |
| A08 | [Fallos de integridad del software o de los datos](https://owasp.org/Top10/2025/es/A08_2025-Software_or_Data_Integrity_Failures/) | [Aviso de pago](libreria.py#L51) | [A08](test_libreria.py#L61) |
| A09 | [Fallos en el registro y las alertas de seguridad](https://owasp.org/Top10/2025/es/A09_2025-Security_Logging_and_Alerting_Failures/) | [Nuevos administradores](libreria.py#L57) | [A09](test_libreria.py#L69) |
| A10 | [Gestión incorrecta de condiciones excepcionales](https://owasp.org/Top10/2025/es/A10_2025-Mishandling_of_Exceptional_Conditions/) | [Pago sin respuesta](libreria.py#L69) | [A10](test_libreria.py#L79) |

## A01 · ¿De quién es el pedido?

Ana y Luis han iniciado sesión. Si la tienda solo comprueba que la persona tiene una cuenta, Luis podría ver la dirección de entrega de Ana.

![A01 · Luis pide ver el pedido de Ana. Solo se comprueba si hay sesión activa. Luis ve la dirección de entrega de Ana. Comprobar que el pedido pertenece al usuario de la sesión.](diagramas/A01-acceso.svg)

**Control.** Antes de mostrar un pedido, el servidor compara la identidad de la sesión con el propietario del pedido guardado.

**Prueba.** Ana puede ver su pedido. Luis y un visitante sin sesión reciben una denegación.

## A02 · Un error que cuenta demasiado

Durante el desarrollo, una pantalla de depuración ayuda a encontrar fallos. En producción, esa misma pantalla podría mostrar rutas internas y detalles del servidor a los clientes.

![A02 · Un cliente encuentra un error en la tienda. La depuración sigue activa en producción. El cliente ve rutas internas del servidor. Exigir que la depuración esté desactivada antes de publicar.](diagramas/A02-configuracion.svg)

**Control.** Bloquear la publicación si la depuración no está desactivada de forma explícita.

**Prueba.** Se acepta el valor booleano `False`. Se rechazan `True`, la ausencia de la opción y el texto `"false"`, que el programa podría interpretar de otra forma.

## A03 · ¿Qué versión genera las facturas?

Una nueva compilación incorpora la versión 1.1 de la biblioteca ficticia que genera las facturas. El equipo había revisado la 1.0.

![A03 · El módulo de PDF pasa de 1.0 a 1.1. El cambio se publica sin revisión. Un fallo nuevo podría alterar las facturas. Comparar versiones y revisar cada cambio antes de publicarlo.](diagramas/A03-dependencias.svg)

**Control.** Comparar el inventario de dependencias con el aprobado y pedir revisión si cambia. En un proyecto real también revisaría la procedencia y los avisos de seguridad.

**Prueba.** Un inventario idéntico pasa sin avisos. El cambio de versión identifica la biblioteca pendiente de revisión.

## A04 · La dirección de envío viaja a otra empresa

La tienda envía el nombre y la dirección del comprador al transportista. Si acepta cualquier certificado, puede entregar esos datos al destinatario equivocado incluso usando una conexión cifrada.

![A04 · La tienda prepara los datos de envío. La tienda acepta cualquier certificado. Los datos llegan a un servidor equivocado. Validar el certificado y el nombre del servidor del transportista.](diagramas/A04-cifrado.svg)

**Control.** Usar HTTPS con validación del certificado y del nombre del servidor.

**Prueba.** El cliente exige un certificado válido, comprueba el nombre y requiere TLS 1.2 o posterior. Se inspecciona la configuración local, sin enviar datos.

## A05 · Un apellido con apóstrofo

Una lectora busca a `O'Brien`. Si el buscador construye la consulta SQL pegando texto, el apóstrofo puede romper la búsqueda. El problema de fondo es que los datos pueden cambiar la estructura de la consulta.

![A05 · Una lectora busca a O’Brien. El buscador mezcla texto y código SQL. La entrada puede alterar la consulta. Enviar el apellido como parámetro de la consulta SQL.](diagramas/A05-inyeccion.svg)

**Control.** Pasar el apellido como parámetro. En SQLite se escribe así.

```python
db.execute("SELECT titulo FROM libros WHERE autor = ? ORDER BY titulo", (autor,))
```

**Prueba.** En el catálogo ficticio, buscar a `O'Brien` devuelve solo *La isla*. Una búsqueda sin coincidencias devuelve una lista vacía.

## A06 · El pedido de 30 € que podía costar 40 €

La librería admite reembolsos parciales. Si compara cada solicitud con el precio original, puede devolver más dinero del que cobró.

![A06 · Un cliente paga 30 € por un pedido. Se evalúa cada devolución por separado. La tienda devuelve 20 € + 20 € = 40 €. Si ya se devolvieron 20 €, solo quedan 10 €. Rechazar otros 20 €.](diagramas/A06-reembolsos.svg)

**Control.** Calcular el saldo disponible descontando lo que ya se devolvió. En producción, la comprobación y el registro deben ser atómicos para que dos solicitudes simultáneas no consuman el mismo saldo.

| Cobrado | Ya devuelto | Nueva solicitud | Decisión |
| ---: | ---: | ---: | --- |
| 30 € | 0 € | 20 € | Aceptar |
| 30 € | 20 € | 20 € | Rechazar |
| 30 € | 20 € | 10 € | Aceptar |

**Prueba.** La función trabaja en céntimos y comprueba el límite acumulado. También rechaza importes negativos y solicitudes que superen el saldo por un céntimo.

## A07 · Cerrar sesión en un ordenador compartido

Ana termina su compra en un ordenador compartido. La página vuelve al inicio, pero el servidor sigue aceptando la sesión anterior.

![A07 · Ana sale de su cuenta en un equipo compartido. El servidor mantiene la sesión activa. Otra persona puede usar la cuenta de Ana. Invalidar la sesión en el servidor cuando Ana salga de su cuenta.](diagramas/A07-sesion.svg)

**Control.** Invalidar esa sesión en el servidor al cerrar sesión.

**Prueba.** La sesión del ordenador desaparece del registro y la del móvil sigue activa. En A01 se comprobaba qué pedido podía leer Ana. Aquí se comprueba si su sesión sigue siendo válida.

## A08 · ¿Es auténtico el aviso de pago?

La tienda recibe un aviso que confirma el pago de un pedido. Si confía en el contenido sin verificarlo, puede dar por pagado un importe incorrecto.

![A08 · El proveedor confirma un pago de 30 €. Se acepta un aviso alterado sin verificar. La tienda registra 31 € en vez de 30 €. Verificar la etiqueta HMAC. Si el importe cambió, descartar el aviso.](diagramas/A08-integridad.svg)

**Control.** En este ejemplo, el emisor y el receptor comparten una clave de prueba. El receptor verifica una etiqueta de autenticación del mensaje (HMAC) antes de usar los datos.

**Prueba.** La etiqueta del aviso de 30 € es válida para el mensaje original. Al cambiar el importe a 31 €, la misma etiqueta deja de ser válida. En un sistema real también habría que controlar los avisos duplicados.

## A09 · Un nuevo administrador y ningún aviso

Una cuenta recibe permisos de administrador. Si la tienda no registra quién los concedió ni avisa al equipo, investigar ese cambio será difícil.

![A09 · Una cuenta recibe el rol de administrador. No hay registro ni alerta del cambio. El equipo desconoce quién dio el permiso. Registrar quién concedió el acceso y avisar al equipo de seguridad.](diagramas/A09-alertas.svg)

**Control.** La librería decide registrar cada alta con fecha, responsable y cuenta afectada, y enviar un aviso al equipo de seguridad.

**Prueba.** Una sola alta genera un registro y un aviso coincidentes. La prueba comprueba los campos permitidos para evitar que se incluyan contraseñas o datos de sesión.

## A10 · El pago tarda demasiado

La pasarela deja de responder justo cuando la tienda consulta el resultado. Si la tienda supone que el pago falló, podría pedir al cliente que pague dos veces.

![A10 · Se agota el tiempo de espera del pago. La tienda da por fallido el pago. Un nuevo intento puede duplicar el cobro. Dejar el pago pendiente y consultar su estado antes de reintentar.](diagramas/A10-pago.svg)

**Control.** Marcar el pago como pendiente y verificar el estado de la operación original antes de decidir si corresponde otro cobro.

**Prueba.** Una consulta simulada que agota el tiempo se realiza una sola vez y devuelve `pendiente`. También se distinguen los estados `confirmado` y `rechazado`.

## Pruebas locales

Con Python 3.10 o posterior, descarga el repositorio y ejecuta este comando desde la carpeta que contiene los dos archivos Python.

```sh
python -m unittest -v
```

Para probar únicamente el caso de los reembolsos puedes ejecutar `python -m unittest -v test_libreria.PruebasLibreria.test_A06_limite_acumulado`.

**Resultado esperado.** Diez pruebas superadas y el mensaje `OK`. Solo se usa la biblioteca estándar de Python. Los datos son ficticios, la base de datos reside en memoria y las pruebas funcionan sin red.

Cada ejercicio ilustra un control concreto. Superar las pruebas no certifica la seguridad de una aplicación completa.

## Fuentes

La clasificación y el orden proceden del [OWASP Top 10:2025](https://owasp.org/Top10/2025/es/) del OWASP Top 10 Team, bajo licencia [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Esta guía independiente adapta la terminología al caso de la librería con ejemplos y pruebas propios. Puedes comprobar la edición vigente en la [página del proyecto OWASP](https://owasp.org/projects/top-ten).
