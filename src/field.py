"""
Aritmética en GF(p) escrita desde cero, sin librerías.

PENDIENTE: este archivo es solo el esqueleto.
"""


class FieldElement:
    """Elemento de GF(p), p primo. Representante canónico en {0, ..., p-1}."""

    def __init__(self, value: int, p: int):
        """Guarda p y value reducido módulo p (también para negativos)."""
        raise NotImplementedError

    def __add__(self, other):
        raise NotImplementedError

    def __sub__(self, other):
        raise NotImplementedError

    def __neg__(self):
        raise NotImplementedError

    def __mul__(self, other):
        raise NotImplementedError

    def inverse(self):
        """Inverso multiplicativo por el algoritmo de Euclides extendido."""
        raise NotImplementedError

    def __truediv__(self, other):
        raise NotImplementedError

    def __pow__(self, n: int):
        """Exponenciación rápida (square-and-multiply)."""
        raise NotImplementedError

    def __eq__(self, other):
        raise NotImplementedError
