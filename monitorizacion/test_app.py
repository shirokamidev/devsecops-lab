import unittest

from unittest.mock import patch

from app import app


class TestMonitorizacion(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_saludo(self):
        respuesta = self.client.get(
            "/hello?name=TEST"
        )

        self.assertEqual(
            respuesta.status_code,
            200
        )

        self.assertEqual(
            respuesta.get_data(as_text=True),
            "Hello, TEST!"
        )

        self.assertEqual(
            respuesta.mimetype,
            "text/plain"
        )

    def test_estado(self):
        respuesta = self.client.get("/health")

        self.assertEqual(
            respuesta.get_json(),
            {"status": "UP"}
        )

    def test_metricas(self):
        self.client.get("/hello?name=TEST")

        respuesta = self.client.get("/metrics")

        contenido = respuesta.get_data(
            as_text=True
        )

        self.assertEqual(
            respuesta.status_code,
            200
        )

        self.assertIn(
            "http_requests_total",
            contenido
        )

        self.assertIn(
            "request_processing_seconds",
            contenido
        )

    @patch("app.LOGSTASH_URL", "")
    def test_respuesta_no_encontrada(self):
        respuesta = self.client.get(
            "/ruta-inexistente"
        )

        self.assertEqual(
            respuesta.status_code,
            404
        )


if __name__ == "__main__":
    unittest.main()
