import unittest

from fastapi.testclient import TestClient

from app.main import app


class AppTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_homepage_serves_html(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.headers["content-type"])
        self.assertIn("PowerFit Gym", response.text)
        self.assertIn("Reserva tu clase", response.text)
        self.assertIn("Nombres", response.text)
        self.assertIn("Correo electrónico", response.text)
        self.assertIn("Número de teléfono", response.text)
        self.assertIn("Edad", response.text)
        self.assertNotIn("Iniciar sesión", response.text)
        self.assertNotIn("Crear cuenta", response.text)
        self.assertNotIn("auth-modal", response.text)

    def test_api_lists_classes_without_image_field(self):
        response = self.client.get("/api/clases")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Spinning", response.text)
        self.assertNotIn("imagen", response.text)


if __name__ == "__main__":
    unittest.main()
