"""Numerische Kontrolle zu Exercise sheet 11 (Linear Optimization, 311.160).

Transportproblem mit m = 3 Produzenten, n = 2 Konsumenten.
Zeilenreihenfolge von A: p1, p2, p3, s1, s2.  Spalten: x11, x12, x21, x22, x31, x32.

Geprüft wird:
  * Summe der Produzentenzeilen = Summe der Konsumentenzeilen (Zeilenabhängigkeit),
  * rank(A) = m + n - 1 = 4,
  * a) die ausgewählten Spalten sind linear unabhängig,
  * b) die ausgewählten Spalten sind linear abhängig, mit dem Zyklus-Vektor
       a11 - a12 - a21 + a22 = 0,
  * die im Blatt benannten Kantenmengen sind wirklich Baum bzw. zyklischer Graph,
  * die Antwort zur Klassenzimmeraufgabe 11.1: |P| = 1 ist die einzige Lösung.
"""

from itertools import combinations
from fractions import Fraction

import sympy as sp

ROWS = ["p1", "p2", "p3", "s1", "s2"]
COLS = ["x11", "x12", "x21", "x22", "x31", "x32"]
M, N = 3, 2


def column(i, j):
    """Spalte der Kante (p_i, s_j): 1 in Zeile p_i, 1 in Zeile s_j."""
    v = [0] * (M + N)
    v[ROWS.index(f"p{i}")] = 1
    v[ROWS.index(f"s{j}")] = 1
    return v


A = sp.Matrix([[column(i, j)[r] for (i, j) in [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2)]]
               for r in range(M + N)])
print("A =")
sp.pprint(A)

# --- Lemma 4.5, obere Schranke: Zeilen sind abhängig -------------------------
p_sum = sum((A.row(r) for r in range(M)), sp.zeros(1, len(COLS)))
s_sum = sum((A.row(M + r) for r in range(N)), sp.zeros(1, len(COLS)))
assert p_sum == s_sum, "Summe der p-Zeilen != Summe der s-Zeilen"
print("\nSumme p-Zeilen =", list(p_sum), "= Summe s-Zeilen -> Zeilen linear abhängig")

rank_A = A.rank()
print("rank(A) =", rank_A, "(erwartet", M + N - 1, ")")
assert rank_A == M + N - 1

# --- a) Pfad p1-s1-p2-s2-p3 --------------------------------------------------
a_edges = [(1, 1), (2, 1), (2, 2), (3, 2)]
b_edges = [(1, 1), (1, 2), (2, 1), (2, 2), (3, 2)]


def tree_check(edges, nodes):
    """Zusammenhang + |E| = |V| - 1  <=>  Spannbaum."""
    parent = {v: v for v in nodes}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False  # Zyklus
        parent[ru] = rv
    return len({find(v) for v in nodes}) == 1


nodes = [f"p{i}" for i in range(1, M + 1)] + [f"s{j}" for j in range(1, N + 1)]
print("\na) Kanten:", a_edges, "-> Spannbaum:", tree_check([(f"p{i}", f"s{j}") for i, j in a_edges], nodes))
print("b) Kanten:", b_edges, "-> Spannbaum:", tree_check([(f"p{i}", f"s{j}") for i, j in b_edges], nodes))

A_a = A[:, [COLS.index(f"x{i}{j}") for i, j in a_edges]]
print("\nA_a =")
sp.pprint(A_a)
print("rank(A_a) =", A_a.rank(), "Spalten:", A_a.cols)
assert A_a.rank() == len(a_edges) == M + N - 1

# --- b) Zyklus ---------------------------------------------------------------
A_b = A[:, [COLS.index(f"x{i}{j}") for i, j in b_edges]]
print("\nA_b =")
sp.pprint(A_b)
print("rank(A_b) =", A_b.rank(), "Spalten:", A_b.cols)
assert A_b.rank() == M + N - 1 < len(b_edges)

lam = {-1: None}  # Platzhalter
# Koeffizienten laut Beweis von Theorem 4.6: entlang des Zyklus alternierend +1, -1
cycle_coeffs = {(1, 1): 1, (1, 2): -1, (2, 1): -1, (2, 2): 1, (3, 2): 0}
combo = sp.zeros(M + N, 1)
for e, c in cycle_coeffs.items():
    combo += c * sp.Matrix(column(*e))
print("\nLinearkombination a11 - a12 - a21 + a22 + 0*a32 =")
sp.pprint(combo.T)
assert combo == sp.zeros(M + N, 1)
assert any(c != 0 for c in cycle_coeffs.values())
print("-> nichttriviale Linearkombination, also linear abhängig")

# --- Alle 4-Spalten-Auswahlen gegenprüfen ------------------------------------
tree_sets = 0
for sel in combinations(COLS, M + N - 1):
    idx = [COLS.index(c) for c in sel]
    sub = A[:, idx]
    edges = [(int(c[1]), int(c[2])) for c in sel]
    is_tree = tree_check([(f"p{i}", f"s{j}") for i, j in edges], nodes)
    assert (sub.rank() == M + N - 1) == is_tree, (sel, sub.rank(), is_tree)
    tree_sets += is_tree
print("\nAlle", len(list(combinations(COLS, 4))), "Auswahlen von 4 Spalten: unabhaengig <=> Spannbaum;",
      "Spannbaeume:", tree_sets)

# --- Klassenzimmeraufgabe 11.1: |P| * |S| = |P| + |S| - 1 mit |S| = 3 --------
SIZE_S = 3
print("\nKlassenzimmeraufgabe 11.1 (|S| = 3):")
solutions = []
for size_p in range(1, 8):
    lhs = size_p * SIZE_S
    rhs = size_p + SIZE_S - 1
    if lhs == rhs:
        solutions.append(size_p)
    print(f"  |P| = {size_p}: |P|*|S| = {lhs} vs |P|+|S|-1 = {rhs}")
assert solutions == [1], solutions
print("  einzige Lösung: |P| = 1, also ein Stern K(1,3) auf 4 Knoten")

print("\nAlle Prüfungen bestanden.")
