"""Cabeceras de seguridad HTTP adicionales para el sistema de inventario.

Corrige hallazgos de OWASP ZAP:
- Cabecera Content Security Policy (CSP) no configurada
- Falta encabezado X-Content-Type-Options
- El servidor filtra información de versión (campo "Server")
- Reexaminar las directivas de control de caché
"""

from django.utils.cache import add_never_cache_headers
from django.utils.deprecation import MiddlewareMixin

# Las plantillas de la aplicación no usan scripts ni estilos "inline",
# por lo que la política puede ser estricta.
CSP_APLICACION = "; ".join([
    "default-src 'self'",
    "script-src 'self'",
    "style-src 'self'",
    "img-src 'self' data:",
    "font-src 'self'",
    "connect-src 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'none'",
])

# El panel /admin/ de Django usa algunos bloques <style> inline
# (por ejemplo change_list.html), por eso solo ahí se permite 'unsafe-inline'
# en estilos. Los scripts siguen restringidos a 'self'.
CSP_ADMIN = CSP_APLICACION.replace(
    "style-src 'self'", "style-src 'self' 'unsafe-inline'"
)

PERMISSIONS_POLICY = (
    "camera=(), microphone=(), geolocation=(), payment=(), usb=()"
)

NOMBRE_SERVIDOR = "webserver"


def aplicar_cabeceras_seguridad(response, path):
    """Añade las cabeceras de seguridad a una respuesta HTTP."""
    es_estatico = path.startswith("/static/")

    response["X-Content-Type-Options"] = "nosniff"
    # Sustituye "WSGIServer/0.2 CPython/x.y.z" por un valor genérico.
    response["Server"] = NOMBRE_SERVIDOR

    if "Content-Security-Policy" not in response:
        response["Content-Security-Policy"] = (
            CSP_ADMIN if path.startswith("/admin/") else CSP_APLICACION
        )

    if "Permissions-Policy" not in response:
        response["Permissions-Policy"] = PERMISSIONS_POLICY

    # Las páginas dinámicas muestran datos privados: no deben quedar
    # en caché del navegador ni de proxies (ni verse con "Atrás" tras
    # cerrar sesión). Los archivos estáticos sí pueden cachearse.
    if not es_estatico and "Cache-Control" not in response:
        add_never_cache_headers(response)

    return response


class CabecerasSeguridadMiddleware(MiddlewareMixin):
    def process_response(self, request, response):
        return aplicar_cabeceras_seguridad(response, request.path)
