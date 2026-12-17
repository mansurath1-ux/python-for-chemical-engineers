import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

# Non-isothermal CSTR, A -> B, exothermic, with cooling jacket
q, V, CAf, Tf = 100, 100, 1.0, 350     # L/min, L, mol/L, K
k0, E_R, dH = 7.2e10, 8750, -5e4       # 1/min, K, J/mol
rhoCp, UA, Tc = 239, 5e4, 300          # J/(L·K), J/(min·K), K

def cstr(t, x):
    CA, T = x
    r = k0 * np.exp(-E_R / T) * CA
    dCA = q/V*(CAf - CA) - r
    dT  = q/V*(Tf - T) + (-dH)/rhoCp*r + UA/(V*rhoCp)*(Tc - T)
    return [dCA, dT]

sol = solve_ivp(cstr, (0, 10), [0.5, 350], max_step=0.01)
print(f"Steady state: CA = {sol.y[0,-1]:.3f} mol/L, T = {sol.y[1,-1]:.1f} K")
plt.plot(sol.t, sol.y[1]); plt.xlabel("t (min)"); plt.ylabel("T (K)")
plt.savefig("m4_cstr.png", dpi=150); plt.show()
