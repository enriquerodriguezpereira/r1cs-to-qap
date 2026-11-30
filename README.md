# r1cs-to-qap

> 🚧 **En construcción.** Hoy el repositorio contiene una implementación de referencia que usa `numpy` y `galois`. El objetivo es reescribirla **desde cero**, con el cuerpo finito, los polinomios y la interpolación de Lagrange implementados a mano.

Transformación de un **Rank 1 Constraint System (R1CS)** en un **Quadratic Arithmetic Program (QAP)** sobre un cuerpo finito GF(p). Forma parte de mi Trabajo de Fin de Grado (Matemáticas) sobre Zero-Knowledge Proofs.

## Estado

- [x] Implementación de referencia con `numpy` + `galois` ([`reference/r1cs_to_qap_galois.py`](reference/r1cs_to_qap_galois.py))
- [ ] GF(p) desde cero: suma, resta, producto, inverso (Euclides extendido) y potencia — `src/field.py`
- [ ] Polinomios sobre GF(p): suma, producto, evaluación (Horner), división con resto e interpolación de Lagrange — `src/poly.py`
- [ ] `r1cs_to_qap(L, R, O, p)` válida para cualquier R1CS, con t(x), h(x) y verificación — `src/qap.py`
- [ ] Tests: witness válidos (resto 0), witness inválidos (resto ≠ 0) y comparación con `galois`
- [ ] Más circuitos de ejemplo
- [ ] Desarrollo matemático completo en este README

## La idea matemática

1. **Circuito → R1CS.** Cada restricción tiene la forma (comb. lineal) × (comb. lineal) = (comb. lineal). Con el witness a, el sistema se escribe **La ∘ Ra = Oa**, donde ∘ es el producto componente a componente y L, R, O son matrices n × m.
2. **Paso a GF(p).** Las entradas se reducen módulo p (por ejemplo, −5 ≡ 74 mod 79). Se necesita p > n para que los puntos 1, …, n sean distintos.
3. **Interpolación por columnas.** Para cada columna j se toma el único polinomio uⱼ de grado < n con uⱼ(k) = L[k][j] para k = 1, …, n; igual para vⱼ (R) y wⱼ (O).
4. **El QAP.** Sean u(x) = Σ aⱼ·uⱼ(x), v(x) = Σ aⱼ·vⱼ(x) y w(x) = Σ aⱼ·wⱼ(x). Entonces u(k) = (La)ₖ, y lo mismo para v y w. El R1CS se cumple si y solo si u·v − w se anula en 1, …, n, y por el teorema del factor eso equivale a que sea divisible por t(x) = (x − 1)(x − 2)···(x − n):

   **u(x)·v(x) = w(x) + h(x)·t(x)**

   Recíprocamente, si existe un h así, al evaluar en x = k se recupera la restricción k.
5. **Siguiente paso.** Por el lema de Schwartz–Zippel basta comprobar la igualdad en un punto aleatorio. Esa es la base del trusted setup y de Groth16.

## Ejemplo

Circuito z = x⁴ − 5y²x² sobre GF(79), con witness a = [1, z, x, y, v₁, v₂, v₃]:

```
v1 = x * x
v2 = v1 * v1          // x^4
v3 = -5y * y
-v2 + z = v3 * v1     // -5y^2 x^2
```

Para x = 4, y = −2:

- t(x) = x⁴ + 69x³ + 35x² + 29x + 24
- h(x) = 68x² + 17x + 59, con resto 0

## Cómo ejecutarlo

```bash
pip install -r requirements.txt
python reference/r1cs_to_qap_galois.py
```

## Estructura

```
r1cs-to-qap/
├── reference/
│   └── r1cs_to_qap_galois.py   # versión de referencia (numpy + galois)
└── src/                        # versión desde cero (en construcción)
    ├── field.py                # GF(p)
    ├── poly.py                 # polinomios sobre GF(p) + Lagrange
    └── qap.py                  # r1cs_to_qap, t(x), h(x), verify
```

## Créditos

Basado en el capítulo [*R1CS to Quadratic Arithmetic Program over a Finite Field in Python*](https://rareskills.io/post/r1cs-to-qap) del RareSkills ZK Book. El ejemplo y el planteamiento son suyos.

Proyecto educativo, sin auditar: no usar en producción.
