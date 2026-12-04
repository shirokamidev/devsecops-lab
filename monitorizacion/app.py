import json
import logging
import os
import time

from urllib.request import Request, urlopen

from flask import Flask, Response, g, request

from prometheus_client import (
    CONTENT_TYPE_LATEST,
    Counter,
    Summary,
    generate_latest
)


app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s"
)

logger = logging.getLogger("monitorizacion")

LOGSTASH_URL = os.getenv("LOGSTASH_URL", "")

REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total de solicitudes HTTP",
    ["method", "endpoint", "status"]
)

REQUEST_TIME = Summary(
    "request_processing_seconds",
    "Tiempo de procesamiento de solicitudes HTTP"
)


@app.before_request
def iniciar_medicion():
    g.inicio = time.perf_counter()


@app.after_request
def registrar_solicitud(respuesta):
    if request.path == "/metrics":
        return respuesta

    duracion = time.perf_counter() - g.inicio

    endpoint = (
        request.url_rule.rule
        if request.url_rule
        else "not_found"
    )

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=endpoint,
        status=str(respuesta.status_code)
    ).inc()

    REQUEST_TIME.observe(duracion)

    registro = {
        "service": "flask-app",
        "event": "http_request",
        "method": request.method,
        "endpoint": endpoint,
        "status": respuesta.status_code,
        "duration_ms": round(duracion * 1000, 3)
    }

    contenido = json.dumps(registro)

    logger.info(contenido)

    if LOGSTASH_URL:
        try:
            solicitud = Request(
                LOGSTASH_URL,
                data=contenido.encode("utf-8"),
                headers={
                    "Content-Type": "application/json"
                },
                method="POST"
            )

            with urlopen(solicitud, timeout=2):
                pass

        except OSError:
            logger.warning(
                "Logstash no disponible temporalmente"
            )

    return respuesta


@app.route("/")
def inicio():
    return "DevSecOps Lab - Monitorizacion"


@app.route("/hello")
def hello():
    nombre = request.args.get("name", "World")

    return Response(
        f"Hello, {nombre}!",
        mimetype="text/plain"
    )


@app.route("/health")
def health():
    return {"status": "UP"}


@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        content_type=CONTENT_TYPE_LATEST
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
