# How many moles of gas are in a 50 L tank at 5 bar and 25 °C?
P = 5e5            # Pa
V = 0.050          # m^3
T = 25 + 273.15    # K
R = 8.314          # J/(mol·K)

n = P * V / (R * T)
print(f"n = {n:.2f} mol")
print(type(P), type(T), type(n))
