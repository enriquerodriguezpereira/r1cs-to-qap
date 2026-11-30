"""
Transformación R1CS -> QAP para cualquier R1CS, usando field.py y poly.py.

PENDIENTE: este archivo es solo el esqueleto.
"""


def check_r1cs(L, R, O, a, p: int) -> bool:
    """Comprueba La ∘ Ra = Oa en GF(p)."""
    raise NotImplementedError


def r1cs_to_qap(L, R, O, p: int):
    """Interpola cada columna de L, R, O en x = 1, ..., n. Devuelve (U, V, W)."""
    raise NotImplementedError


def vanishing_poly(n: int, p: int):
    """t(x) = (x - 1)(x - 2)···(x - n)."""
    raise NotImplementedError


def compute_h(U, V, W, a, p: int):
    """Devuelve (h, resto) de dividir term1·term2 - term3 entre t(x)."""
    raise NotImplementedError


def verify(U, V, W, a, p: int) -> bool:
    """True si y solo si term1·term2 = term3 + h·t con resto 0."""
    raise NotImplementedError
