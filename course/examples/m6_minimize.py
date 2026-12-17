import numpy as np
from scipy.optimize import minimize

# Cheapest cylindrical tank holding 10 m3: minimize steel area
V_req = 10.0
def area(x):
    r, h = x
    return 2*np.pi*r**2 + 2*np.pi*r*h            # ends + wall

cons = {"type": "eq", "fun": lambda x: np.pi*x[0]**2*x[1] - V_req}
res = minimize(area, x0=[1, 1], constraints=cons,
               bounds=[(0.1, 5), (0.1, 10)])
r, h = res.x
print(f"r = {r:.3f} m, h = {h:.3f} m, h/D = {h/(2*r):.2f}")
print(f"Area = {res.fun:.2f} m2   success = {res.success}")
