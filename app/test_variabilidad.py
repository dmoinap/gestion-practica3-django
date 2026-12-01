from django.conf import settings
from django.test import SimpleTestCase
from django.urls import resolve, Resolver404


class VariabilidadTests(SimpleTestCase):

    def test_edicion_valida(self):
        self.assertIn(settings.EDICION, ["BASICA", "PREMIUM"])

    def test_funcionalidad_comun(self):
        self.assertEqual(resolve("/").url_name, "inicio")

    def test_configuracion_graphql(self):
        self.assertEqual(
            settings.HABILITAR_GRAPHQL,
            settings.EDICION == "PREMIUM"
        )

    def test_configuracion_mensajes(self):
        self.assertEqual(
            settings.HABILITAR_MENSAJES,
            settings.EDICION == "PREMIUM"
        )

    def test_ruta_graphql(self):
        if settings.EDICION == "PREMIUM":
            self.assertIsNotNone(resolve("/graphql/"))
        else:
            with self.assertRaises(Resolver404):
                resolve("/graphql/")

    def test_ruta_mensajes(self):
        rutas = get_resolver().url_patterns
        disponible = any(
            str(r.pattern) == "api/mensajes/"
            for r in rutas
        )
        self.assertEqual(
            disponible, settings.EDICION == "PREMIUM"
        )


from django.urls import get_resolver
