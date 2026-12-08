from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from .models import MovimientoBodega, Producto, RegistroAuditoria


def crear_producto(**extra):
    datos = {
        "codigo": "P-001",
        "nombre": "Casco",
        "grupo": "EPP",
        "unidad_medida": "unidad",
        "cantidad": 10,
        "precio": 5000,
    }
    datos.update(extra)
    return Producto.objects.create(**datos)


class CabecerasSeguridadTests(TestCase):
    def test_login_tiene_cabeceras_de_seguridad(self):
        r = self.client.get(reverse("login"))
        self.assertEqual(r.status_code, 200)
        self.assertIn("default-src 'self'", r["Content-Security-Policy"])
        self.assertIn("frame-ancestors 'none'", r["Content-Security-Policy"])
        self.assertNotIn("unsafe-inline", r["Content-Security-Policy"])
        self.assertEqual(r["X-Content-Type-Options"], "nosniff")
        self.assertEqual(r["Server"], "webserver")
        self.assertIn("no-store", r["Cache-Control"])

    def test_cookie_csrf_es_httponly(self):
        r = self.client.get(reverse("login"))
        self.assertTrue(r.cookies["csrftoken"]["httponly"])

    def test_admin_permite_estilos_inline_pero_no_scripts(self):
        r = self.client.get("/admin/login/")
        csp = r["Content-Security-Policy"]
        self.assertIn("style-src 'self' 'unsafe-inline'", csp)
        self.assertIn("script-src 'self';", csp)


class PermisosYEliminacionTests(TestCase):
    def setUp(self):
        grupo = Group.objects.create(name="AdministradoresInventario")
        self.admin = User.objects.create_user("jefe", password="x-Secreta-123")
        self.admin.groups.add(grupo)
        self.lector = User.objects.create_user("lector", password="x-Secreta-123")
        self.producto = crear_producto()

    def test_usuario_sin_grupo_no_puede_eliminar(self):
        self.client.force_login(self.lector)
        url = reverse("eliminar_producto", args=[self.producto.id])
        r = self.client.post(url)
        self.assertEqual(r.status_code, 302)
        self.assertTrue(Producto.objects.filter(id=self.producto.id).exists())

    def test_admin_elimina_producto_sin_movimientos(self):
        self.client.force_login(self.admin)
        url = reverse("eliminar_producto", args=[self.producto.id])
        r = self.client.post(url)
        self.assertRedirects(r, reverse("lista_productos"))
        self.assertFalse(Producto.objects.filter(id=self.producto.id).exists())

    def test_eliminar_producto_con_movimientos_no_da_error_500(self):
        MovimientoBodega.objects.create(
            producto=self.producto, usuario=self.admin,
            tipo="ENTRADA", cantidad=1,
        )
        self.client.force_login(self.admin)
        url = reverse("eliminar_producto", args=[self.producto.id])
        r = self.client.post(url, follow=True)
        self.assertEqual(r.status_code, 200)
        self.assertTrue(Producto.objects.filter(id=self.producto.id).exists())
        self.assertContains(r, "movimientos de bodega asociados")
        # La auditoría de la eliminación fallida se revierte.
        self.assertFalse(
            RegistroAuditoria.objects.filter(accion="ELIMINAR").exists()
        )

    def test_salida_mayor_al_stock_es_rechazada(self):
        self.client.force_login(self.admin)
        r = self.client.post(reverse("crear_movimiento"), {
            "producto": self.producto.id, "tipo": "SALIDA",
            "cantidad": 999, "observacion": "",
        })
        self.assertEqual(r.status_code, 200)
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.cantidad, 10)

    def test_lista_movimientos_muestra_movimientos_registrados(self):
        MovimientoBodega.objects.create(
            producto=self.producto,
            usuario=self.admin,
            tipo="ENTRADA",
            cantidad=3,
            observacion="Reposición",
        )
        self.client.force_login(self.admin)

        response = self.client.get(reverse("lista_movimientos"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "inventario/lista_movimientos.html",
        )
        self.assertContains(response, "Movimientos de bodega")
        self.assertContains(response, "Casco")
        self.assertContains(response, "Reposición")


class EstaticosTests(TestCase):
    def test_manejador_de_estaticos_agrega_cabeceras(self):
        from django.contrib.staticfiles.handlers import StaticFilesHandler
        from django.test import RequestFactory
        from django.core.handlers.wsgi import WSGIHandler

        manejador = StaticFilesHandler(WSGIHandler())
        request = RequestFactory().get("/static/inventario/estilos.css")
        response = manejador.get_response(request)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response["Server"], "webserver")
