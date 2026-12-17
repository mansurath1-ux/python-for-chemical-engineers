# Trial 1: unit converter + Reynolds number + flow regime
def psi_to_kPa(p_psi):
    return p_psi * 6.894757

def F_to_K(T_F):
    return (T_F - 32) * 5 / 9 + 273.15

def reynolds(rho, v, D, mu):
    return rho * v * D / mu

def flow_regime(Re):
    if Re < 2100:
        return "laminar"
    elif Re <= 4000:
        return "transition"
    else:
        return "turbulent"

print(f"150 psi = {psi_to_kPa(150):.1f} kPa")
print(f"212 °F  = {F_to_K(212):.2f} K")

for v in [0.01, 0.05, 0.5, 2.0]:               # m/s, water in 5 cm pipe
    Re = reynolds(998, v, 0.05, 1.0e-3)
    print(f"v = {v:5.2f} m/s  Re = {Re:9,.0f}  {flow_regime(Re)}")
