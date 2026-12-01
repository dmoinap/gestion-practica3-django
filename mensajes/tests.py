from unittest import skipUnless

from django.conf import settings
from rest_framework import status
from rest_framework.test import APITestCase

from empresa.models import Empresa
from mensajes.models import Mensaje


URL_MENSAJES = "/api/mensajes/"


@skipUnless(settings.EDICION == "BASICA", "Solo aplica a la edición BASICA")
class MensajesApiBasicaTests(APITestCase):
    """En la edición BASICA la API de mensajes no está disponible."""

    def test_listar_mensajes_devuelve_404(self):
        respuesta = self.client.get(URL_MENSAJES)
        self.assertEqual(respuesta.status_code, status.HTTP_404_NOT_FOUND)


@skipUnless(settings.EDICION == "PREMIUM", "Solo aplica a la edición PREMIUM")
class MensajesApiPremiumTests(APITestCase):
    """En la edición PREMIUM la API de mensajes está habilitada."""

    def setUp(self):
        self.empresa = Empresa.objects.create(
            nombre="Empresa de Prueba",
            run="76543210-K",
            direccion="Av. Siempre Viva 742",
        )

    def test_listar_mensajes_devuelve_200(self):
        respuesta = self.client.get(URL_MENSAJES)
        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)

    def test_crear_mensaje_valido_devuelve_201(self):
        datos = {
            "nombre": "Ana",
            "apellido": "Pérez",
            "correo": "ana.perez@example.com",
            "telefono": "+56912345678",
            "mensaje": "Hola, quisiera más información.",
            "empresa_id": self.empresa.id,
        }

        respuesta = self.client.post(URL_MENSAJES, datos, format="json")

        self.assertEqual(respuesta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Mensaje.objects.count(), 1)
        self.assertEqual(respuesta.data["empresa"]["id"], self.empresa.id)
