import json
import os
import time

from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


ZAP_URL = "http://zap:8090"
TARGET_URL = "http://jenkins:5000/hello?name=TEST"

REPORT_DIR = Path("reportes-seguridad")
API_KEY = os.environ["ZAP_API_KEY"]


def consultar_api(ruta, **parametros):
    consulta = urlencode(parametros)

    url = f"{ZAP_URL}/JSON/{ruta}/"

    if consulta:
        url = f"{url}?{consulta}"

    solicitud = Request(
        url,
        headers={"X-ZAP-API-Key": API_KEY}
    )

    with urlopen(solicitud, timeout=30) as respuesta:
        resultado = json.loads(respuesta.read())

    if "code" in resultado:
        raise RuntimeError(
            resultado.get("message", resultado["code"])
        )

    return resultado


def esperar_escaneo(tipo, identificador, tiempo_maximo):
    limite = time.monotonic() + tiempo_maximo

    while time.monotonic() < limite:
        resultado = consultar_api(
            f"{tipo}/view/status",
            scanId=identificador
        )

        progreso = int(resultado["status"])
        print(f"{tipo}: {progreso}%", flush=True)

        if progreso >= 100:
            return

        time.sleep(5)

    raise TimeoutError(
        f"Tiempo máximo excedido para {tipo}"
    )


def generar_reportes():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    alertas = consultar_api(
        "core/view/alerts",
        baseurl=TARGET_URL.split("/hello")[0],
        start=0,
        count=500
    )

    archivo_json = REPORT_DIR / "zap-report.json"

    archivo_json.write_text(
        json.dumps(alertas, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )

    solicitud = Request(
        f"{ZAP_URL}/OTHER/core/other/htmlreport/",
        headers={"X-ZAP-API-Key": API_KEY}
    )

    with urlopen(solicitud, timeout=60) as respuesta:
        archivo_html = REPORT_DIR / "zap-report.html"
        archivo_html.write_bytes(respuesta.read())

    print("Reportes OWASP ZAP generados correctamente")

    for alerta in alertas.get("alerts", []):
        print(
            alerta.get("risk", "Sin clasificación"),
            "-",
            alerta.get("alert", "Sin nombre")
        )


def ejecutar_escaneo():
    consultar_api(
        "core/action/newSession",
        name="",
        overwrite="true"
    )

    consultar_api(
        "core/action/accessUrl",
        url=TARGET_URL,
        followRedirects="true"
    )

    spider = consultar_api(
        "spider/action/scan",
        url=TARGET_URL,
        recurse="true"
    )

    esperar_escaneo(
        "spider",
        spider["scan"],
        300
    )

    escaneo = consultar_api(
        "ascan/action/scan",
        url=TARGET_URL,
        recurse="true",
        inScopeOnly="false"
    )

    esperar_escaneo(
        "ascan",
        escaneo["scan"],
        900
    )

    limite = time.monotonic() + 300

    while time.monotonic() < limite:
        pendientes = consultar_api(
            "pscan/view/recordsToScan"
        )

        if int(pendientes["recordsToScan"]) == 0:
            break

        time.sleep(5)
    else:
        raise TimeoutError(
            "El análisis pasivo no terminó"
        )

    generar_reportes()


if __name__ == "__main__":
    ejecutar_escaneo()
