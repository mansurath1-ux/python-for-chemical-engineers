import numpy as np
from scipy.optimize import fsolve

# LINEAR system -> use np.linalg.solve
# Blend 10% and 40% salt feeds into 100 kg/h of 30% salt
A = np.array([[1.0, 1.0],      # mA + mB        = 100
              [0.1, 0.4]])     # 0.1mA + 0.4mB  = 30
b = np.array([100, 30])
print("Feeds (kg/h):", np.linalg.solve(A, b).round(2))

# NONLINEAR system -> use fsolve
# Equilibrium A + B <=> C, K = 4 L/mol, start CA0 = 1, CB0 = 2 mol/L
def eqs(u):
    x, CC = u                                  # extent, product conc.
    return [CC - x,
            CC - 4.0 * (1 - x) * (2 - x)]      # K = CC/(CA·CB)
x, CC = fsolve(eqs, x0=[0.5, 0.5])
print(f"Extent = {x:.4f} mol/L, conversion of A = {x/1*100:.1f}%")
