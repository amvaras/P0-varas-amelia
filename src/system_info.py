"""Obtiene informacion basica del computador y la guarda en data/system_info.json."""

import json
import os
import platform
import sys

import numpy
import psutil


def guardar_info(info, ruta_archivo):
    """Escribe el diccionario de informacion en un archivo JSON."""
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(info, archivo, indent=4)


def obtener_info():
    """Recopila la informacion del sistema. Si un dato no esta disponible,
    se guarda como "No disponible"."""
    try:
        sistema_operativo = platform.system()
    except Exception:
        sistema_operativo = "No disponible"

    try:
        arquitectura = platform.machine()
    except Exception:
        arquitectura = "No disponible"

    try:
        version_python = platform.python_version()
    except Exception:
        version_python = "No disponible"

    try:
        version_numpy = numpy.__version__
    except Exception:
        version_numpy = "No disponible"

    try:
        procesador = platform.processor()
    except Exception:
        procesador = "No disponible"

    try:
        nucleos_fisicos = psutil.cpu_count(logical=False)
    except Exception:
        nucleos_fisicos = "No disponible"

    try:
        procesadores_logicos = psutil.cpu_count(logical=True)
    except Exception:
        procesadores_logicos = "No disponible"

    try:
        ram_total = psutil.virtual_memory().total
    except Exception:
        ram_total = "No disponible"

    return {
        "sistema_operativo": sistema_operativo,
        "arquitectura": arquitectura,
        "version_python": version_python,
        "version_numpy": version_numpy,
        "procesador": procesador,
        "nucleos_fisicos": nucleos_fisicos,
        "procesadores_logicos": procesadores_logicos,
        "ram_total": ram_total,
    }


def main():
    """Punto de entrada del programa."""
    info = obtener_info()
    ruta_archivo = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "data",
        "system_info.json",
    )
    guardar_info(info, ruta_archivo)
    print(f"Informacion del sistema guardada en: {ruta_archivo}")


if __name__ == "__main__":
    sys.exit(main())
