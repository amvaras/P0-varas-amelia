"""Pruebas basicas para mimatmul."""

import numpy as np
import pytest

from src.mimatmul import mimatmul


def test_caso_conocido():
    """Un caso con resultado conocido a mano."""
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]

    resultado = mimatmul(A, B)

    assert np.allclose(resultado, [[19, 22], [43, 50]])


def test_matrices_cuadradas():
    """Multiplicacion de matrices cuadradas (2x2 y 3x3)."""
    A = [[2, 0], [0, 2]]
    B = [[3, 1], [4, 1]]

    resultado = mimatmul(A, B)

    assert np.allclose(resultado, [[6, 2], [8, 2]])


def test_matrices_cuadradas_3x3():
    """Multiplicacion de matrices cuadradas de 3x3."""
    A = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    B = [[5, 6, 7], [8, 9, 10], [11, 12, 13]]

    resultado = mimatmul(A, B)

    assert np.allclose(resultado, B)


def test_matrices_rectangulares():
    """Multiplicacion de matrices rectangulares (2x3 por 3x4)."""
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8, 9, 10], [11, 12, 13, 14], [15, 16, 17, 18]]

    resultado = mimatmul(A, B)

    assert np.allclose(resultado, [[74, 80, 86, 92], [173, 188, 203, 218]])


def test_mimatmul_coincide_con_numpy():
    """La multiplicacion de matrices pequenas debe coincidir con NumPy."""
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]

    resultado = mimatmul(A, B)
    esperado = np.array(A) @ np.array(B)

    assert np.allclose(resultado, esperado)


def test_mimatmul_coincide_con_numpy_aleatorias():
    """Matrices aleatorias (cuadradas y rectangulares) deben coincidir con NumPy."""
    rng = np.random.default_rng(0)

    for forma in [(3, 3, 3), (2, 4, 3), (5, 2, 6)]:
        filas_A, comun, columnas_B = forma
        A = rng.integers(-10, 10, size=(filas_A, comun))
        B = rng.integers(-10, 10, size=(comun, columnas_B))

        resultado = mimatmul(A, B)
        esperado = A @ B

        assert np.allclose(resultado, esperado)


def test_dimensiones_incompatibles():
    """Debe lanzar ValueError cuando las dimensiones no son compatibles."""
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[1, 2], [3, 4]]

    with pytest.raises(ValueError, match="incompatibles"):
        mimatmul(A, B)


def test_matrices_no_bidimensionales():
    """Debe lanzar ValueError si alguna entrada no es bidimensional."""
    A = [1, 2, 3]
    B = [[1, 2], [3, 4]]

    with pytest.raises(ValueError, match="bidimensional"):
        mimatmul(A, B)
