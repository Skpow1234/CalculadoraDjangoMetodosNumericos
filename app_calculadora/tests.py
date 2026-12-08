from django.test import Client, TestCase
from django.urls import reverse


class InicioTests(TestCase):
    def test_home(self):
        response = Client().get(reverse('inicio:inicio'))
        self.assertEqual(response.status_code, 200)
