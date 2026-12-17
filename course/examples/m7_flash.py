import numpy as np
from scipy.optimize import brentq

# Isothermal flash: propane / n-butane / n-pentane
z = np.array([0.30, 0.40, 0.30])     # feed mole fractions
K = np.array([2.80, 1.10, 0.38])     # K-values at drum T, P

def rachford_rice(beta):             # beta = V/F
    return np.sum(z * (K - 1) / (1 + beta * (K - 1)))

beta = brentq(rachford_rice, 1e-9, 1 - 1e-9)
x = z / (1 + beta * (K - 1))         # liquid
y = K * x                            # vapor
print(f"V/F = {beta:.4f}")
print("x =", x.round(4), " sum =", x.sum().round(4))
print("y =", y.round(4), " sum =", y.sum().round(4))
