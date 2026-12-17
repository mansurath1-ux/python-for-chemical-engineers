import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

k1, k2 = 0.5, 0.2            # 1/min,   A -> B -> C

def rates(t, C):
    CA, CB, CC = C
    return [-k1*CA, k1*CA - k2*CB, k2*CB]

t = np.linspace(0, 30, 301)
sol = solve_ivp(rates, (0, 30), [1.0, 0, 0], t_eval=t)
CA, CB, CC = sol.y

i = np.argmax(CB)
print(f"B peaks at t = {t[i]:.1f} min, CB = {CB[i]:.3f} mol/L")
for C, name in zip(sol.y, "ABC"):
    plt.plot(t, C, label=name)
plt.xlabel("t (min)"); plt.ylabel("C (mol/L)"); plt.legend()
plt.savefig("m4_series.png", dpi=150); plt.show()
