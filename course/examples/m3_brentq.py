from scipy.optimize import brentq

# van der Waals molar volume of CO2 at 50 bar, 300 K
R = 8.314e-5           # m3·bar/(mol·K)
a, b = 3.640e-6, 4.267e-5   # m6·bar/mol2, m3/mol
P, T = 50.0, 300.0

def f(V):                       # we want f(V) = 0
    return (P + a / V**2) * (V - b) - R * T

V_ideal = R * T / P
V = brentq(f, 0.5 * V_ideal, 1.5 * V_ideal)   # bracket [lo, hi]
print(f"Ideal gas : {V_ideal*1e3:.4f} L/mol")
print(f"van der W.: {V*1e3:.4f} L/mol")
print(f"Z = PV/RT = {P*V/(R*T):.3f}")
