from django.apps import AppConfig


class InventarioConfig(AppConfig):
    name = 'inventario'

    def ready(self):
        _añadir_cabeceras_a_estaticos()


def _añadir_cabeceras_a_estaticos():
    """Cabeceras de seguridad también en /static/ con `runserver`.

    El servidor de desarrollo sirve los estáticos con un manejador propio que
    se salta el middleware (por eso ZAP veía el CSS sin X-Content-Type-Options
    y con la versión en "Server"). Aquí se envuelve ese manejador. En
    producción los estáticos los sirve el servidor web y esto no se usa.
    """
    from django.contrib.staticfiles.handlers import StaticFilesHandlerMixin

    from .middleware import aplicar_cabeceras_seguridad

    if getattr(StaticFilesHandlerMixin, "_cabeceras_inventario", False):
        return

    get_response_original = StaticFilesHandlerMixin.get_response

    def get_response(self, request):
        response = get_response_original(self, request)
        return aplicar_cabeceras_seguridad(response, request.path)

    StaticFilesHandlerMixin.get_response = get_response
    StaticFilesHandlerMixin._cabeceras_inventario = True
