from scipy.optimize import fsolve

# Bubble-point T of 40 mol% benzene / 60 mol% toluene at 1 atm
def Psat(T, A, B, C):                 # mmHg, °C
    return 10 ** (A - B / (C + T))
ben = (6.90565, 1211.033, 220.790)
tol = (6.95464, 1344.800, 219.482)
xb, xt, P = 0.40, 0.60, 760

def residual(T):                      # bubble point: sum(K*x) - 1 = 0
    return xb*Psat(T, *ben)/P + xt*Psat(T, *tol)/P - 1

T_bp = fsolve(residual, x0=90)[0]     # x0 = initial guess
yb = xb * Psat(T_bp, *ben) / P
yt = xt * Psat(T_bp, *tol) / P
print(f"Bubble T = {T_bp:.2f} °C")
print(f"Vapor: y_benzene = {yb:.3f}, y_toluene = {yt:.3f}, sum = {yb+yt:.3f}")
