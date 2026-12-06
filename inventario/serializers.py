from rest_framework import serializers
from .models import Producto


class ProductoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Producto

        fields = [
            "id",
            "codigo",
            "nombre",
            "codigo_barras",
            "grupo",
            "subgrupo",
            "ficha_tecnica",
            "unidad_medida",
            "cantidad",
            "precio",
        ]

        read_only_fields = ["id"]

    def validate_codigo(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "El código del producto es obligatorio."
            )

        queryset = Producto.objects.filter(codigo__iexact=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "Ya existe un producto con este código."
            )

        return value

    def validate_nombre(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "El nombre del producto es obligatorio."
            )

        return value

    def validate_cantidad(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "La cantidad no puede ser negativa."
            )

        return value

    def validate_precio(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "El precio no puede ser negativo."
            )

        return value