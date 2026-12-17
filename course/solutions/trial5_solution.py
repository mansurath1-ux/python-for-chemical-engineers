# Trial 5: fit Antoine constants to vapor-pressure data
import numpy as np
from scipy.optimize import curve_fit

T = np.array([20, 30, 40, 50, 60, 70, 80, 90, 100])           # °C
P = np.array([17.5, 31.8, 55.3, 92.5, 149.4, 233.7, 355.1, 525.8, 760.0])  # mmHg

def log_antoine(T, A, B, C):
    return A - B / (C + T)

popt, pcov = curve_fit(log_antoine, T, np.log10(P), p0=[8, 1700, 230])
A, B, C = popt
print(f"A = {A:.4f}, B = {B:.2f}, C = {C:.2f}")
resid = P - 10**log_antoine(T, *popt)
print(f"Max abs error = {np.abs(resid).max():.2f} mmHg")
