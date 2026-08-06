"""Primera version sencilla de mimatmul: multiplicacion de matrices con ciclos for."""

import numpy as np


def _convertir_a_arreglo(matriz):
    """Convierte la entrada a un arreglo de NumPy si es necesario."""
    if isinstance(matriz, np.ndarray):
        return matriz
    return np.array(matriz)


def mimatmul(A, B):
    """Multiplica dos matrices usando ciclos for explicitos.

    Acepta listas de listas o arreglos de NumPy. No usa @, np.matmul,
    np.dot ni np.einsum. Lanza ValueError si las dimensiones no son
    compatibles.
    """
    A = _convertir_a_arreglo(A)
    B = _convertir_a_arreglo(B)

    if A.ndim != 2 or B.ndim != 2:
        raise ValueError(
            "Ambas matrices deben ser bidimensionales "
            f"(se recibieron arreglos de {A.ndim} y {B.ndim} dimensiones)."
        )

    filas_A, columnas_A = A.shape
    filas_B, columnas_B = B.shape

    if columnas_A != filas_B:
        raise ValueError(
            f"Dimensiones incompatibles: A es {filas_A}x{columnas_A} "
            f"y B es {filas_B}x{columnas_B}. "
            "El numero de columnas de A debe coincidir con el numero "
            "de filas de B."
        )

    resultado = np.zeros((filas_A, columnas_B))

    for i in range(filas_A):
        for j in range(columnas_B):
            acumulador = 0.0
            for k in range(columnas_A):
                acumulador += A[i, k] * B[k, j]
            resultado[i, j] = acumulador

    return resultado
