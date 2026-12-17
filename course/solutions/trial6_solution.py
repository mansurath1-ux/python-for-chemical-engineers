# Trial 6: temperature that maximizes B after 10 min in A -> B -> C
import numpy as np
from scipy.optimize import minimize_scalar

R = 8.314
A1, E1 = 1.0e7, 50_000      # 1/min, J/mol
A2, E2 = 5.0e11, 85_000
t, CA0 = 10.0, 1.0

def CB(T):
    k1 = A1*np.exp(-E1/(R*T)); k2 = A2*np.exp(-E2/(R*T))
    return CA0*k1/(k2 - k1)*(np.exp(-k1*t) - np.exp(-k2*t))

res = minimize_scalar(lambda T: -CB(T), bounds=(280, 400), method="bounded")
print(f"Optimal T = {res.x:.1f} K, max CB = {-res.fun:.4f} mol/L")
for T in [300, 320, 340]:
    print(f"  T = {T} K -> CB = {CB(T):.4f}")
