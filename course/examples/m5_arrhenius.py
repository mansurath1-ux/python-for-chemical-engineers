import numpy as np
from scipy.optimize import curve_fit
import matplotlib.pyplot as plt

T = np.array([300, 320, 340, 360, 380])                  # K
k = np.array([0.0012, 0.0051, 0.0186, 0.0590, 0.1650])   # 1/s
R = 8.314

# Method 1: linearize  ln k = ln A - Ea/(R T)
slope, intercept = np.polyfit(1/T, np.log(k), 1)
print(f"Linear fit: Ea = {-slope*R/1000:.1f} kJ/mol")

# Method 2: nonlinear fit directly on k
def arrhenius(T, A, Ea):
    return A * np.exp(-Ea / (R * T))

popt, pcov = curve_fit(arrhenius, T, k, p0=[1e5, 5e4])
A_fit, Ea_fit = popt
err = np.sqrt(np.diag(pcov))
print(f"curve_fit:  Ea = {Ea_fit/1000:.1f} ± {err[1]/1000:.2f} kJ/mol")
print(f"            A  = {A_fit:.3g} 1/s")

Tf = np.linspace(290, 390, 100)
plt.plot(T, k, "o", label="data")
plt.plot(Tf, arrhenius(Tf, *popt), label="fit")
plt.xlabel("T (K)"); plt.ylabel("k (1/s)"); plt.legend()
plt.savefig("m5_arrhenius.png", dpi=150); plt.show()
