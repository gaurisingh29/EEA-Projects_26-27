"""Week 1 assignment: least squares on a two-layer composite bar.

Fill in every function marked TODO. Do not change the function names or
signatures: they are tested automatically on hidden cases.

Copy this file to Submissions/Week01/<ID>_Week01/week01.py
(your ID is your data file name, e.g. 250123_AryanSharma)
"""
import numpy as np


def design_matrix(x, d, L, J, offset=True): 
    """Return the least-squares design matrix for the two-layer bar.
    
    Unknowns (in this order): rho1 = 1/sigma1, rho2 = 1/sigma2 and, if offset=True, v0.
    Column 1: J * max(d - x, 0)
    Column 2: J * (L - max(x, d))
    Column 3: all ones (only if offset=True)
    Hint: np.maximum and np.column_stack.
    x  : probe positions [m], any order
    d  : interface position [m]
    L  : bar length [m]; the end x = L is grounded
    J  : current density I/A [A/m^2]
    Returns an array of shape (len(x), 2) or (len(x), 3).
    """
    
    #Convert the equation into a matrix
    #Voltage φ(x)=J.ρ1.max(d-x,0) +J.ρ2.(L-max(x,d))+v_0 where v_0 offset accounts for measurement bias.
    #so the unknowns are ρ1, ρ2 and v_0. 
    #Aθ~=B where A is coeffecient matrix, B is voltage value at various distances x
    #The design matrix is the matrix of coefficients of the unknowns.
    col1=J * np.maximum(d - x, 0)
    col2=J*(L-np.maximum(x,d))
    if(not offset):
        A= np.column_stack((col1, col2))
        return A
    else:
        
        col3=np.ones(len(x))
        A= np.column_stack((col1, col2, col3))
        return A



def solve_normal(A, b):
    """Solve min ||A theta - b|| with the normal equations (A^T A) theta = A^T b.
    Use np.linalg.solve, not lstsq or inv."""
    
    #We define squared error function f(θ)=||Aθ-B||^2  where norm means (Aθ-B)^T.(Aθ-B)
    #The minimized square error comes from putting df/dθ=0
    #Hence: A^T(Aθ-B)=0 gives θ that gives minimum value of f(θ)
    lhs=A.T @ A #A.T is A transpose, @ is matrix multiply
    rhs=A.T @ b
    soln=np.linalg.solve(lhs, rhs)
    return soln

def solve_lstsq(A, b):
    """Solve min ||A theta - b|| with np.linalg.lstsq."""
    #numpy.linalg.lstsq Returns the least-squares solution to a linear matrix equation.
    #It finds the vector x that approximately solves the equation a @ x = b
    soln=np.linalg.lstsq(A,b, rcond=None) #returns multiple values
    #soln[0] is θ (i.e., Array of estimated parameters)
    #soln[1] Sum of squared errors, minimised f(θ) whenever A isnt square matrix
    #soln[2] Rank of matrix A
    #soln[3] Array of singular values of A
    return soln[0]
def fit_bar(x, v, d, L, current, area, offset=True):
    """Estimate the layer conductivities from probe voltages.

    Returns a dict with keys 'sigma1', 'sigma2' [S/m] and 'v0' [V]
    ('v0' must be 0.0 when offset=False). Use solve_lstsq.
    """
    #takes the measured voltages and physical properties of the bar 
    #and returns the estimated conductivities and voltage offset    
    J=current/area
    A=design_matrix(x,d, L, J, offset)
    theta=solve_lstsq(A,v) #solution for A.theta=v where theta is unknown matrix
    sigma1 = 1 / theta[0]
    sigma2 = 1 / theta[1]
    if offset:
        v0 = theta[2]
    else:
        v0 = 0.0
    #dictionary stores values against named keys, 
    #but in an array values are accessed using numerical indices
    return{"sigma1": sigma1, "sigma2": sigma2, "v0": v0}
   
from pathlib import Path
if __name__ == "__main__":
    path = Path(__file__).parent / "250388_GauriSingh.npz"

    data = np.load(path) #Loads the dataset

    for key in data.files:
        print(key, ":", data[key])

    # Extract the measured data
    x = data["x"]
    v = data["v"]
    d = data["d"]
    L = data["L"]
    area = data["area"]
    current = data["current"]
    noise_std = data["noise_std"]

    # Call the function using loaded data
    result=fit_bar(x,v, d, L, current, area)
    print("Conductivity 1:", result["sigma1"])
    print("Conductivity 2:", result["sigma2"])
    print("Voltage offset:", result["v0"])
