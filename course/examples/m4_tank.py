import numpy as np
from scipy.integrate import solve_ivp

# Draining tank (Torricelli): A dh/dt = -Cd * a * sqrt(2 g h)
A, a, Cd, g = 1.0, 0.005, 0.6, 9.81     # m2, m2, -, m/s2

def dhdt(t, h):
    return [-Cd * a * np.sqrt(2 * g * max(h[0], 0)) / A]

def empty(t, h):            # "event": stop when h hits ~0
    return h[0] - 1e-6
empty.terminal = True

sol = solve_ivp(dhdt, (0, 2000), [2.0], events=empty,
                t_eval=np.linspace(0, 2000, 401))
print(f"Tank empties after {sol.t_events[0][0]:.0f} s")
print(f"Analytical:        {A/(Cd*a)*np.sqrt(2*2.0/g):.0f} s")
