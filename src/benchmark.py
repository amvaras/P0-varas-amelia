"""Benchmark de mimatmul vs NumPy (A @ B).

Mide tiempos con time.perf_counter() sobre matrices float64 cuadradas de
varios tamanos, hace una ejecucion de calentamiento por metodo y guarda
todas las mediciones reales en data/benchmark_results.csv.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import csv
import time

import matplotlib.pyplot as plt
import numpy as np

from src.mimatmul import mimatmul


RUTA_RESULTADOS = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "data",
    "benchmark_results.csv",
)

RUTA_FIGURA = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "figures",
    "benchmark.png",
)

TAMANOS = [25, 50, 75, 100]
REPETICIONES = 3


def medir_tiempo(funcion, A, B):
    """Ejecuta funcion(A, B) y devuelve el tiempo en segundos."""
    inicio = time.perf_counter()
    funcion(A, B)
    fin = time.perf_counter()
    return fin - inicio


def generar_matrices(tamano):
    """Genera dos matrices float64 de tamano x tamano."""
    rng = np.random.default_rng(tamano)
    return (
        rng.standard_normal((tamano, tamano)),
        rng.standard_normal((tamano, tamano)),
    )


def metodos():
    """Devuelve los metodos a comparar."""
    return {
        "mimatmul": mimatmul,
        "numpy": lambda A, B: A @ B,
    }


def ejecutar_benchmark():
    """Mide los tiempos para cada tamano, metodo y repeticion."""
    filas = []
    for tamano in TAMANOS:
        A, B = generar_matrices(tamano)
        for nombre, funcion in metodos().items():
            medir_tiempo(funcion, A, B)  # calentamiento
            for repeticion in range(1, REPETICIONES + 1):
                tiempo = medir_tiempo(funcion, A, B)
                filas.append(
                    {
                        "metodo": nombre,
                        "tamano": tamano,
                        "repeticion": repeticion,
                        "tiempo": tiempo,
                    }
                )
    return filas


def guardar_csv(filas, ruta_archivo):
    """Escribe las mediciones en un archivo CSV."""
    with open(ruta_archivo, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.DictWriter(
            archivo,
            fieldnames=["metodo", "tamano", "repeticion", "tiempo"],
        )
        escritor.writeheader()
        escritor.writerows(filas)


def resumir(filas):
    """Imprime un resumen con el tiempo minimo por metodo y tamano."""
    minimos = {}
    for fila in filas:
        clave = (fila["metodo"], fila["tamano"])
        if clave not in minimos or fila["tiempo"] < minimos[clave]:
            minimos[clave] = fila["tiempo"]

    print("Resumen (tiempo minimo en segundos):")
    print(f"{'tamano':<8}{'mimatmul':>12}{'numpy':>12}")
    for tamano in TAMANOS:
        print(
            f"{tamano:<8}"
            f"{minimos[('mimatmul', tamano)]:>12.6f}"
            f"{minimos[('numpy', tamano)]:>12.6f}"
        )
    return minimos


def graficar(filas, minimos, ruta_figura):
    """Genera el grafico benchmark.png con los tiempos minimos por metodo."""
    plt.figure(figsize=(8, 5))
    for nombre in metodos():
        tiempos = [minimos[(nombre, tamano)] for tamano in TAMANOS]
        plt.plot(TAMANOS, tiempos, marker="o", label=nombre)

    plt.xlabel("Tamano de la matriz")
    plt.ylabel("Tiempo de ejecucion (segundos)")
    plt.title("Tiempo de multiplicacion de matrices: mimatmul vs NumPy")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(ruta_figura)
    plt.close()
    print(f"Grafico guardado en: {ruta_figura}")


def main():
    """Punto de entrada del programa."""
    print("Ejecutando benchmark de mimatmul vs NumPy...")
    filas = ejecutar_benchmark()
    guardar_csv(filas, RUTA_RESULTADOS)
    print(f"Mediciones guardadas en: {RUTA_RESULTADOS}")
    minimos = resumir(filas)
    graficar(filas, minimos, RUTA_FIGURA)


if __name__ == "__main__":
    main()
