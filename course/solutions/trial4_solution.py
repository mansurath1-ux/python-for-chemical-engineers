# Trial 4: isothermal CSTR start-up, 2nd-order reaction 2A -> B
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

tau, CAf, k = 5.0, 2.0, 0.4       # min, mol/L, L/(mol·min)

def dCdt(t, C):
    return [(CAf - C[0]) / tau - k * C[0]**2]

# steady state from algebra: (CAf - C)/tau - k C^2 = 0
Css = brentq(lambda C: (CAf - C)/tau - k*C**2, 0, CAf)
print(f"Steady-state CA = {Css:.4f} mol/L")

t = np.linspace(0, 30, 3001)
sol = solve_ivp(dCdt, (0, 30), [0.0], t_eval=t, rtol=1e-8)
CA = sol.y[0]
t95 = t[np.argmax(CA >= 0.95 * Css)]
print(f"ODE value at 30 min = {CA[-1]:.4f} mol/L")
print(f"Reaches 95% of steady state at t = {t95:.2f} min")
