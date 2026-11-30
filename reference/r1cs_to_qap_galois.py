"""
Implementación de referencia: de R1CS a QAP sobre GF(79), usando numpy + galois.

Ejemplo completo del capítulo "R1CS to Quadratic Arithmetic Program over a
Finite Field in Python" (RareSkills ZK Book, módulo 2).

Esta versión usa librerías. El objetivo del repositorio es reescribirla
desde cero en src/ (cuerpo finito, polinomios e interpolación propios).

Circuito aritmético de partida:  z = x^4 - 5y^2x^2
"""

import numpy as np
import galois
from functools import reduce

p = 79

# ----------------------------------------------------------------------
# 1. Del circuito al R1CS
#
#   v1 = x * x
#   v2 = v1 * v1            // x^4
#   v3 = -5y * y
#   -v2 + z = v3 * v1       // -5y^2x^2
#
# Cada restricción tiene la forma
#   (comb. lineal) x (comb. lineal) = (comb. lineal),
# con UNA sola multiplicación. z = v3*v1 + v2 tiene una multiplicación y
# una suma; las sumas son "gratis" dentro de una combinación lineal, así que
# v2 pasa al lado de la salida: v3*v1 = z - v2. Así no hace falta una
# restricción extra.
# ----------------------------------------------------------------------

# Witness: w = [1, out, entradas..., intermedias...] = [1, z, x, y, v1, v2, v3]
# Cada fila es una restricción y cada columna una entrada de w.
L = np.array([
    [0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, -5, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1],
])

R = np.array([
    [0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 0, 0, 1, 0, 0],
])

O = np.array([
    [0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1],
    [0, 1, 0, 0, 0, -1, 0],
])

# Comprobación con enteros: Lw ∘ Rw = Ow
x = 4
y = -2
v1 = x * x
v2 = v1 * v1          # x^4
v3 = -5 * y * y
z = v3 * v1 + v2      # x^4 - 5y^2x^2

a = np.array([1, z, x, y, v1, v2, v3])
assert all(np.equal(np.matmul(L, a) * np.matmul(R, a), np.matmul(O, a))), "R1CS no se cumple"

# ----------------------------------------------------------------------
# 2. Paso a GF(79)
#
# galois no acepta negativos: se reduce cada entrada módulo p
# (-5 ≡ 74 mod 79). En numpy, % con módulo positivo ya devuelve el
# representante en {0, ..., p-1}.
# ----------------------------------------------------------------------
GF = galois.GF(p)

L_galois = GF(L % p)
R_galois = GF(R % p)
O_galois = GF(O % p)

x = GF(4)
y = GF(-2 % p)
v1 = x * x
v2 = v1 * v1                # x^4
v3 = GF(-5 % p) * y * y
out = v3 * v1 + v2          # x^4 - 5y^2x^2

witness = GF(np.array([1, out, x, y, v1, v2, v3]))
assert all(np.equal(np.matmul(L_galois, witness) * np.matmul(R_galois, witness),
                    np.matmul(O_galois, witness))), "R1CS no se cumple en GF(p)"

# ----------------------------------------------------------------------
# 3. Interpolación por columnas
#
# Hay 4 restricciones, así que se interpola en x = 1, 2, 3, 4.
# Para cada columna j (4 valores) se busca el único polinomio de grado <= 3
# que pasa por esos 4 puntos. Ej.: la columna de v1 en L es [0, 1, 0, 0],
# luego su polinomio vale 1 en x = 2 y 0 en x = 1, 3, 4.
# ----------------------------------------------------------------------
n = L.shape[0]
xs = GF(np.arange(1, n + 1))

def interpolate_column(col):
    return galois.lagrange_poly(xs, col)

# apply_along_axis con axis=0 recorre las columnas.
U_polys = np.apply_along_axis(interpolate_column, 0, L_galois)
V_polys = np.apply_along_axis(interpolate_column, 0, R_galois)
W_polys = np.apply_along_axis(interpolate_column, 0, O_galois)

# Nota: numpy muestra cada polinomio como un entero. Es la biyección entre
# GF(p)[x] y los enteros >= 0: int(f) = f(p) con coeficientes en {0,...,p-1}.
# Ej.: 13x^3 + 41x^2 + 22x + 4  ->  13·79³ + 41·79² + 22·79 + 4 = 6667130.
print("U (codificados como enteros):", U_polys)

# ----------------------------------------------------------------------
# 4. t(x) y h(x)
#
# term1 = Σ w_j u_j(x),  term2 = Σ w_j v_j(x),  term3 = Σ w_j w_j(x).
# term1·term2 y term3 NO son iguales como polinomios: solo coinciden en
# x = 1, ..., n (porque cada restricción se cumple). Por tanto
# term1·term2 - term3 se anula en 1, ..., n y, por el teorema del factor,
# es divisible por t(x) = (x-1)(x-2)···(x-n):
#
#       term1·term2 = term3 + h(x)·t(x)
# ----------------------------------------------------------------------
def inner_product_polynomials_with_witness(polys, witness):
    mul_ = lambda x, y: x * y
    sum_ = lambda x, y: x + y
    return reduce(sum_, map(mul_, polys, witness))

term_1 = inner_product_polynomials_with_witness(U_polys, witness)
term_2 = inner_product_polynomials_with_witness(V_polys, witness)
term_3 = inner_product_polynomials_with_witness(W_polys, witness)

# t(x) = (x - 1)(x - 2)(x - 3)(x - 4); en GF(79), x - k = x + (79 - k)
t = reduce(lambda acc, k: acc * galois.Poly([1, -k % p], field=GF),
           range(1, n + 1), galois.Poly([1], field=GF))

h, remainder = divmod(term_1 * term_2 - term_3, t)

assert remainder == 0, "la división deja resto: el witness no es válido"
assert term_1 * term_2 == term_3 + h * t

print("t(x) =", t)
print("h(x) =", h)
print("OK: term1·term2 = term3 + h·t, resto 0")
