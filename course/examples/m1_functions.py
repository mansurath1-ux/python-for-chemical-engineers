def reynolds(rho, v, D, mu):
    """Reynolds number for pipe flow.
    rho [kg/m3], v [m/s], D [m], mu [Pa·s]"""
    return rho * v * D / mu

# Water in a 5 cm pipe at 2 m/s
Re = reynolds(rho=998, v=2.0, D=0.05, mu=1.0e-3)
print(f"Re = {Re:,.0f}")

def ideal_gas_V(n, T, P=101325, R=8.314):   # default arguments
    return n * R * T / P

print(f"V = {ideal_gas_V(1, 273.15)*1000:.2f} L")   # STP molar volume
