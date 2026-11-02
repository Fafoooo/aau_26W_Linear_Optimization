"""Exercise 5.3: initial feasible dictionary and pivot selection.

Variable IDs are one-based (x1 has ID 1); NumPy positions are zero-based.
Convention: x_B = b_bar - A_bar @ x_N; z = z_bar + c_bar_N @ x_N.
Requires NumPy. Run: python LASTNAME_sheet_05.py
Replace LASTNAME in the filename with your surname before submission.
"""
import numpy as np

TOL = 1e-9


def initial_simplex_dictionary(A, b, c):
    """Build the slack-basis dictionary for max c@x, A@x <= b, x >= 0.

    A contains only the original-variable columns. This initializer requires
    b >= 0: a different starting basis needs Phase I, not this initializer.
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    c = np.asarray(c, dtype=float)
    if A.ndim != 2:
        raise ValueError('A must be a matrix')
    m, n = A.shape
    if b.shape != (m,) or c.shape != (n,):
        raise ValueError('b and c have incompatible dimensions')
    if not all(np.all(np.isfinite(v)) for v in (A, b, c)):
        raise ValueError('all coefficients must be finite')
    if np.any(b < 0):
        raise ValueError('the slack basis is infeasible; Phase I is required')
    return {'B': list(range(n + 1, n + m + 1)),
            'N': list(range(1, n + 1)),
            'b_bar': b.copy(), 'A_bar': A.copy(),
            'c_bar_N': c.copy(), 'z_bar': 0.0}


def choose_entering_variable_index(simplex_dict):
    """Return the ID with largest positive reduced cost, or None if optimal.

    Ties use the first position in N, matching the supplied skeleton.
    Numerical optimality uses tolerance TOL.
    """
    c_bar_N = np.asarray(simplex_dict['c_bar_N'])
    N = simplex_dict['N']
    if not np.any(c_bar_N > TOL):
        return None
    max_idx = int(np.argmax(c_bar_N))
    entering_var_ind = N[max_idx]
    return entering_var_ind


def choose_leaving_variable_index(simplex_dict, entering_var_ind):
    """Return the minimum-ratio basic-variable ID, or None if no row limits it.

    Preconditions: a feasible dictionary and a valid improving entering ID.
    With these preconditions, None denotes numerical unboundedness under TOL.
    Very small positive coefficients can be filtered out; rescale poorly
    scaled input before relying on this floating-point classification.
    Ties use the first eligible row, matching the supplied skeleton.
    """
    b_bar = np.asarray(simplex_dict['b_bar'])
    A_bar = np.asarray(simplex_dict['A_bar'])
    N = simplex_dict['N']
    B = simplex_dict['B']
    j_idx = N.index(entering_var_ind)
    entering_col = A_bar[:, j_idx]
    valid_rows = np.where(entering_col > TOL)[0]
    if len(valid_rows) == 0:
        return None
    ratios = b_bar[valid_rows] / entering_col[valid_rows]
    min_ratio_idx = int(np.argmin(ratios))
    row_idx = int(valid_rows[min_ratio_idx])
    leaving_var_ind = B[row_idx]
    return leaving_var_ind


def example_2_2():
    """Data from Lecture 4 p.1 / Lecture 5 p.2 (Example 2.2)."""
    A = np.array([[2, 3, 0], [1, 0, 2], [1, 2, 1]], dtype=float)
    b = np.array([10, 8, 6], dtype=float)
    c = np.array([-1, 2, 6], dtype=float)
    dictionary = initial_simplex_dictionary(A, b, c)
    entering = choose_entering_variable_index(dictionary)
    leaving = choose_leaving_variable_index(dictionary, entering)
    assert entering == 3
    assert leaving == 5
    print('Example 2.2')
    print('B =', dictionary['B'], '; N =', dictionary['N'])
    print('reduced costs =', dictionary['c_bar_N'])
    print('entering variable: x' + str(entering))
    print('eligible ratios: x5 -> 8/2 = 4; x6 -> 6/1 = 6')
    print('leaving variable: x' + str(leaving))
    return dictionary


if __name__ == '__main__':
    example_2_2()
