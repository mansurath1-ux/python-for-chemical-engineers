# Trial 2: normal boiling points from Antoine using a boolean mask
import numpy as np
import matplotlib.pyplot as plt

def antoine(T, A, B, C):
    return 10 ** (A - B / (C + T))

T = np.arange(0, 120, 0.01)
fluids = {"water": (8.07131, 1730.63, 233.426),
          "ethanol": (8.20417, 1642.89, 230.300)}
for name, abc in fluids.items():
    P = antoine(T, *abc)
    Tb = T[P >= 760][0]                  # first T where P* >= 1 atm
    print(f"{name:8s} normal boiling point ~ {Tb:.2f} °C")
    plt.semilogy(T, P, label=name)
plt.axhline(760, ls="--", c="gray")
plt.xlabel("T (°C)"); plt.ylabel("P* (mmHg, log scale)"); plt.legend()
plt.show()
