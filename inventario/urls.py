
from django.urls import path
from rest_framework.routers import DefaultRouter

from . import views
from .api_views import ProductoViewSet


router = DefaultRouter()

router.register(
    r"api/productos",
    ProductoViewSet,
    basename="api-productos",
)


urlpatterns = [
    path("", views.lista_productos, name="lista_productos"),

    path("crear/", views.crear_producto, name="crear_producto"),

    path(
        "editar/<int:producto_id>/",
        views.editar_producto,
        name="editar_producto",
    ),

    path(
        "eliminar/<int:producto_id>/",
        views.eliminar_producto,
        name="eliminar_producto",
    ),

    path(
        "movimientos/",
        views.lista_movimientos,
        name="lista_movimientos",
    ),

    path(
        "movimientos/crear/",
        views.crear_movimiento,
        name="crear_movimiento",
    ),
]

urlpatterns += router.urls