import numpy as np
import matplotlib.pyplot as plt

def antoine(T, A, B, C):
    """P* in mmHg, T in °C (works for numbers AND arrays)"""
    return 10 ** (A - B / (C + T))

T = np.linspace(20, 110, 200)
P_w = antoine(T, 8.07131, 1730.63, 233.426)   # water
P_e = antoine(T, 8.20417, 1642.89, 230.300)   # ethanol

plt.plot(T, P_w, label="Water")
plt.plot(T, P_e, label="Ethanol")
plt.axhline(760, ls="--", c="gray", label="1 atm")
plt.xlabel("Temperature (°C)"); plt.ylabel("Vapor pressure (mmHg)")
plt.legend(); plt.grid(alpha=0.3)
plt.savefig("m2_antoine.png", dpi=150); plt.show()
