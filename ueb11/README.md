# Exercise 11 — Linear Optimization

## Files

- `angabe_blatt11.pdf`: original assignment, including the classroom task and Exercises 11.1–11.3 with both subgraphs.
- `blatt11.tex`: shared source for both PDFs.
- `loesung_blatt11.pdf`: English solution, 5 pages; contains the two subgraphs of Exercise 11.1 and the star of the classroom task.
- `erklaerung_blatt11.pdf`: the same solution plus German explanation boxes, 8 pages.
- `checks.py`: exact SymPy checks and a full cross-check of all 4-column selections.

## Content and results

- Classroom task 11.1: `|P|*|S| = |P|+|S|-1` with `|S| = 3` has the single solution `|P| = 1`, i.e. the star `K_{1,3}`. The solution set is enumerated in `checks.py`.
- Exercise 11.1: the transportation matrix `A` is stated completely (5 rows, 6 columns). a) The four columns of the path are independent; every coefficient is forced to zero row by row. b) The five columns are dependent with the cycle combination `a11 - a12 - a21 + a22 + 0*a32 = 0`.
- Exercise 11.2: upper bound `rank(A) <= m+n-1` from `sum(p-rows) = sum(s-rows)`; lower bound by the star tree `(p1,sj), (pi,s1)` with an explicit independence proof, hence `rank(A) = m+n-1`.
- Exercise 11.3: bakery-chain example, balanced with 150 crates supply and 150 crates demand, plus the full model for the board.

## Verification performed

- `checks.py` passes: rows dependent, `rank(A) = 4`, a) has rank 4, b) has rank 4 with the stated null vector, all 15 four-column selections are independent exactly when they form a spanning tree, and no other `|P|` solves the classroom task.
- `check_steps.py` reports no findings.
- Both PDF modes compile without overfull or underfull warnings.
- An independent review read the assignment figure again, recomputed everything with SymPy and checked every line; its findings (one wrong row in the a) system, missing row check, column-space wording, unused notation, page overflow in 11.3) were all incorporated. A second independent review checked layout, page count and that all 25 explanation boxes exist only in the explanation PDF.

## Lecture data source

Lemma 4.5 and Theorem 4.6 are stated in **Lecture 11 – 15.12.2026**, page 8; the transportation matrix and Example 4.1 are on pages 1 and 7 of the same lecture. Both statements are quoted in the solution.

## Rebuild PDFs

```sh
bash ~/.hermes/profiles/kurs/skills/education/solve-and-explain/scripts/build.sh blatt11.tex
```

For the numeric checks use a Python with SymPy:

```sh
PYTHONDONTWRITEBYTECODE=1 ~/.hermes/skill-venvs/math/bin/python checks.py
```

Nothing has been submitted to Moodle.
