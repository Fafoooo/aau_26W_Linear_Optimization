# Exercise 05 — Linear Optimization

## Files

- `angabe_blatt05.pdf`: original assignment, including the classroom task and Exercises 5.1–5.3.
- `Angabe/Exercise_05.py`: unchanged official programming skeleton (intentionally incomplete).
- `blatt05.tex`: shared source for both PDFs.
- `loesung_blatt05.pdf`: English solution, 9 pages; includes the required graphical solution.
- `erklaerung_blatt05.pdf`: same solution plus German explanation boxes, 11 pages.
- `LASTNAME_sheet_05.py`: all three functions requested in Exercise 5.3 and an executable Example 2.2 test.
- `checks.py`: exact algebra, independent SciPy LP check, and programming regression tests.

Before submission, replace the literal `LASTNAME` in the Python filename and use the same surname-based naming scheme for the submission PDF. Nothing has been submitted to Moodle.

## Run the code

Use a Python environment with NumPy:

```sh
python LASTNAME_sheet_05.py
```

For all checks, install NumPy, SciPy and SymPy in your Python environment, then run:

```sh
PYTHONDONTWRITEBYTECODE=1 python checks.py
```

The example selects entering variable `x3`, leaving variable `x5`, and step 4. Dictionary variable IDs are one-based, while array positions are zero-based.

The initializer uses the feasible slack basis for `max c@x` subject to `A@x <= b`, `x >= 0`; it requires nonnegative `b`. No Phase I is implemented. The two selectors follow the supplied skeleton, including the `1e-9` absolute tolerance and first-position tie-breaking. This tie rule is not an anti-cycling guarantee. Very small coefficients can be discarded by the tolerance, so numerical classifications require suitably scaled data.

## Verification performed

- Exact SymPy checks reproduced all four pivot dictionaries, their ratio tests, both optimal endpoints, all feasible vertices and the entire optimal segment.
- Independent SciPy `linprog` confirmed the optimum 10.
- The source step checker completed with `keine Meldungen`.
- Both PDF modes compiled successfully, with no overfull or underfull warnings in the final layout checks.
- The graph and an explanation page were rendered and inspected visually.
- Independent source review checked the assignment against the TeX source; presentation findings were incorporated and the second review passed.
- A separate code review ran Example 2.2 successfully and verified skeleton compatibility. Its additional independent edge-case execution was blocked by the unattended runner; the parent run successfully executed the regression tests in `checks.py`.
- Regression tests cover optimality, tolerance, ties, an unbounded column, zero ratio, excluded rows, reordered variable IDs, invalid inputs and array copies.

Exercise 5.2 is verified by its complete symbolic proof and independent source review; numerical examples are not used as a substitute for that proof.

## Lecture data source

Example 2.2 is displayed at the beginning of **Lecture 4 – 20.10.2026**, page 1, and recalled in **Lecture 5 – 27.10.2026**, page 2 (labelled Example 2.6 there). The scanned pages were inspected visually. Its inequality arrays are:

```text
A = [[2, 3, 0], [1, 0, 2], [1, 2, 1]]
b = [10, 8, 6]
c = [-1, 2, 6]
```

## Rebuild PDFs

Compile `blatt05.tex` with pdfLaTeX twice for each mode. Pass `\def\explainmode{0}` for the solution and `\def\explainmode{1}` for the explanation, using the corresponding output job name.
