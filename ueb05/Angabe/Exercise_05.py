import numpy as np

def choose_entering_variable_index(simplex_dict):
    """
    Chooses the index of the entering variable for the simplex method based on the most positive reduced cost.
    
    Parameters:
    - simplex_dict (dict): A dictionary containing the simplex dictionary components.
    
    Returns:
    - int or None: The index of the entering variable, or None if optimal.
    """

    c_bar_N = 
    N = 
    
    # Check if all reduced costs are non-positive (tolerance for numerical stability)
    if not np.any(c_bar_N > 1e-9):
        return None  # Optimal solution reached; no entering variable
        
    # Choose the nonbasic variable with the maximum positive reduced cost
    max_idx = 
    
    # Select the correct index in N
    entering_var_ind = 
    
    return entering_var_ind





def choose_leaving_variable_index(simplex_dict, entering_var_ind):
    """
    Chooses the index of the leaving variable for the simplex method using the minimum-ratio test.
    
    Parameters:
    - simplex_dict (dict): A dictionary containing the simplex dictionary components.
    - entering_var_ind (int): The original index of the entering variable.
    
    Returns:
    - int or None: The original index of the leaving variable, or None if unbounded.
    """

    b_bar = 
    A_bar = 
    N = 
    B = 
    
    # Find the index of the entering variable among the nonbasis variables
    j_idx = N.index(entering_var_ind)
    
    # Extract the column corresponding to the entering variable from A_bar
    entering_col = 
    
    # Minimum-ratio test: Consider only rows with strictly positive coefficients
    # (using a tolerance for numerical stability)
    valid_rows = np.where(entering_col > 1e-9)[0]
    
    # If no positive entries exist, the problem is unbounded
    if len(valid_rows) == 0:
        return None
        
    # Compute the ratios (b_bar / entering_col) for the valid rows
    ratios = 
    
    # Find the row index that yields the minimum ratio
    min_ratio_idx = 
    row_idx = 
    
    # Select the correct index in B
    leaving_var_ind =
    
    return leaving_var_ind


# --- Test with the example data ---