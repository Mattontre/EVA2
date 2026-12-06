from rest_framework import viewsets
from rest_framework.permissions import (
    BasePermission,
    IsAuthenticated,
    SAFE_METHODS,
)
from rest_framework.exceptions import MethodNotAllowed

from .models import Producto
from .serializers import ProductoSerializer


class EsAdministradorInventario(BasePermission):
    """
    Permite consultar a usuarios autenticados.
    Permite crear y modificar a administradores.
    """

    def has_permission(self, request, view):

        if not request.user or not request.user.is_authenticated:
            return False

        # Permitir consultas GET, HEAD y OPTIONS.
        if request.method in SAFE_METHODS:
            return True

        # Permitir modificaciones solamente a administradores.
        return (
            request.user.is_superuser
            or request.user.groups.filter(
                name="AdministradoresInventario"
            ).exists()
        )


class ProductoViewSet(viewsets.ModelViewSet):

    queryset = Producto.objects.all().order_by("nombre")

    serializer_class = ProductoSerializer

    permission_classes = [
        IsAuthenticated,
        EsAdministradorInventario,
    ]

    # Rechazar siempre la eliminación de productos.
    def destroy(self, request, *args, **kwargs):

        raise MethodNotAllowed(
            "DELETE",
            detail="La eliminación de productos no está permitida."
        )