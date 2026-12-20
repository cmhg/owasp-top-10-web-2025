# OWASP Top 10:2025 · Cadenas de riesgo en una librería web

**Carlos Hernández** · [Guía, controles y pruebas](../README.md) · [Clasificación de OWASP](https://owasp.org/Top10/2025/es/)

Cada diagrama sigue una secuencia de izquierda a derecha. La franja verde muestra dónde intervenir. Algunas cadenas empiezan con una acción legítima o un fallo técnico y otras representan un posible abuso.

## A01 · Control de acceso

![A01 · Luis pide ver el pedido de Ana. Solo se comprueba si hay sesión activa. Luis ve la dirección de entrega de Ana. Comprobar que el pedido pertenece al usuario de la sesión.](A01-acceso.svg)

## A02 · Configuración de seguridad

![A02 · Un cliente encuentra un error en la tienda. La depuración sigue activa en producción. El cliente ve rutas internas del servidor. Exigir que la depuración esté desactivada antes de publicar.](A02-configuracion.svg)

## A03 · Cadena de suministro de software

![A03 · El módulo de PDF pasa de 1.0 a 1.1. El cambio se publica sin revisión. Un fallo nuevo podría alterar las facturas. Comparar versiones y revisar cada cambio antes de publicarlo.](A03-dependencias.svg)

## A04 · Protección de datos en tránsito

![A04 · La tienda prepara los datos de envío. La tienda acepta cualquier certificado. Los datos llegan a un servidor equivocado. Validar el certificado y el nombre del servidor del transportista.](A04-cifrado.svg)

## A05 · Inyección SQL

![A05 · Una lectora busca a O’Brien. El buscador mezcla texto y código SQL. La entrada puede alterar la consulta. Enviar el apellido como parámetro de la consulta SQL.](A05-inyeccion.svg)

## A06 · Diseño de los reembolsos

![A06 · Un cliente paga 30 € por un pedido. Se evalúa cada devolución por separado. La tienda devuelve 20 € + 20 € = 40 €. Si ya se devolvieron 20 €, solo quedan 10 €. Rechazar otros 20 €.](A06-reembolsos.svg)

## A07 · Autenticación y sesiones

![A07 · Ana sale de su cuenta en un equipo compartido. El servidor mantiene la sesión activa. Otra persona puede usar la cuenta de Ana. Invalidar la sesión en el servidor cuando Ana salga de su cuenta.](A07-sesion.svg)

## A08 · Integridad del aviso de pago

![A08 · El proveedor confirma un pago de 30 €. Se acepta un aviso alterado sin verificar. La tienda registra 31 € en vez de 30 €. Verificar la etiqueta HMAC. Si el importe cambió, descartar el aviso.](A08-integridad.svg)

## A09 · Registro y alertas de seguridad

![A09 · Una cuenta recibe el rol de administrador. No hay registro ni alerta del cambio. El equipo desconoce quién dio el permiso. Registrar quién concedió el acceso y avisar al equipo de seguridad.](A09-alertas.svg)

## A10 · Manejo de excepciones

![A10 · Se agota el tiempo de espera del pago. La tienda da por fallido el pago. Un nuevo intento puede duplicar el cobro. Dejar el pago pendiente y consultar su estado antes de reintentar.](A10-pago.svg)
