import unittest

from app import app


class TestApp(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_saludo_personalizado(self):
        respuesta = self.client.get("/hello?name=TEST")

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(
            respuesta.get_data(as_text=True),
            "Hello, TEST!"
        )

    def test_saludo_predeterminado(self):
        respuesta = self.client.get("/hello")

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(
            respuesta.get_data(as_text=True),
            "Hello, World!"
        )


if __name__ == "__main__":
    unittest.main()
