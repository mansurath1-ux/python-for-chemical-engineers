# Dictionaries: look up properties by name
Tc = {"water": 647.1, "methane": 190.6, "CO2": 304.2}   # K
Pc = {"water": 220.6, "methane": 46.0,  "CO2": 73.8}    # bar

for name in Tc:
    print(f"{name:8s} Tc = {Tc[name]:6.1f} K, Pc = {Pc[name]:5.1f} bar")

Tc["ethane"] = 305.3        # add a new entry
print(len(Tc), "species stored")
