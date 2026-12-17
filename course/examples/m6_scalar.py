import numpy as np
from scipy.optimize import minimize_scalar

# Optimal insulation thickness: minimize (heat-loss cost + insulation cost)
def annual_cost(x):            # x = thickness in m
    heat_loss = 2000 / (1 + 40 * x)   # $/yr of lost energy
    insulation = 9000 * x             # $/yr (annualized capital)
    return heat_loss + insulation

res = minimize_scalar(annual_cost, bounds=(0, 0.5), method="bounded")
print(f"Best thickness = {res.x*100:.1f} cm")
print(f"Minimum cost   = ${res.fun:,.0f}/yr")
