# Phase of water at 1 atm
def water_phase(T_C):
    if T_C < 0:
        return "solid (ice)"
    elif T_C < 100:
        return "liquid"
    else:
        return "vapor (steam)"

for T in [-10, 25, 100, 150]:
    print(f"{T:>5} °C -> {water_phase(T)}")
