"""
Polinomios sobre GF(p) e interpolación de Lagrange, escritos desde cero.

PENDIENTE: este archivo es solo el esqueleto.
"""


class Poly:
    """Polinomio sobre GF(p). Coeficientes ordenados de menor a mayor grado."""

    def __init__(self, coeffs, p: int):
        raise NotImplementedError

    def degree(self) -> int:
        raise NotImplementedError

    def __add__(self, other):
        raise NotImplementedError

    def __sub__(self, other):
        raise NotImplementedError

    def __mul__(self, other):
        raise NotImplementedError

    def __call__(self, x):
        """Evaluación por el método de Horner."""
        raise NotImplementedError

    def __divmod__(self, other):
        """División euclídea: devuelve (cociente, resto)."""
        raise NotImplementedError


def lagrange_interpolate(xs, ys, p: int) -> Poly:
    """Único polinomio de grado < len(xs) que pasa por los puntos (xs[i], ys[i])."""
    raise NotImplementedError
