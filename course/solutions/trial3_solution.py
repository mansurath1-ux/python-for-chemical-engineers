# Trial 3a: Colebrook friction factor;  3b: dew point of benzene/toluene
import numpy as np
from scipy.optimize import brentq, fsolve

def colebrook(f, Re, eD):
    return 1/np.sqrt(f) + 2*np.log10(eD/3.7 + 2.51/(Re*np.sqrt(f)))

Re, eD = 1e5, 1e-4
f = brentq(colebrook, 1e-4, 0.1, args=(Re, eD))
print(f"Darcy friction factor f = {f:.5f}")

def Psat(T, A, B, C):
    return 10 ** (A - B / (C + T))
ben = (6.90565, 1211.033, 220.790); tol = (6.95464, 1344.800, 219.482)
yb, yt, P = 0.40, 0.60, 760
def dew(T):                               # sum(y/K) - 1 = 0
    return yb*P/Psat(T, *ben) + yt*P/Psat(T, *tol) - 1
Td = fsolve(dew, x0=95)[0]
print(f"Dew point = {Td:.2f} °C")
print(f"Liquid x_benzene = {yb*P/Psat(Td, *ben):.3f}")
