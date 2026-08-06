"""Pruebas basicas para mimatmul."""

import numpy as np

from src.mimatmul import mimatmul


def test_mimatmul_coincide_con_numpy():
    """La multiplicacion de matrices pequenas debe coincidir con NumPy."""
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]

    resultado = mimatmul(A, B)
    esperado = np.array(A) @ np.array(B)

    assert np.allclose(resultado, esperado)
