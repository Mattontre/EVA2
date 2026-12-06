"""runserver con las mismas cabeceras de seguridad también en /static/.

El servidor de desarrollo sirve los archivos estáticos con un manejador
propio que se salta el middleware, por eso ZAP veía el CSS sin
"X-Content-Type-Options". Este comando reemplaza ese manejador por uno
que añade las cabeceras. Solo afecta a `manage.py runserver`; en
producción los estáticos los sirve el servidor web (Nginx, WhiteNoise...).

Requiere que 'inventario' vaya ANTES de 'django.contrib.staticfiles'
en INSTALLED_APPS.
"""

from django.contrib.staticfiles.handlers import StaticFilesHandler
from django.contrib.staticfiles.management.commands.runserver import (
    Command as StaticRunserverCommand,
)

from inventario.middleware import aplicar_cabeceras_seguridad


class ManejadorEstaticosSeguro(StaticFilesHandler):
    def get_response(self, request):
        response = super().get_response(request)
        return aplicar_cabeceras_seguridad(response, request.path)


class Command(StaticRunserverCommand):
    def get_handler(self, *args, **options):
        handler = super().get_handler(*args, **options)
        if isinstance(handler, StaticFilesHandler):
            return ManejadorEstaticosSeguro(handler.application)
        return handler
