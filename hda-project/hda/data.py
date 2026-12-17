"""Project data for the HDA (toluene hydrodealkylation) plant.

Main reaction : C7H8 (toluene) + H2  -> C6H6 (benzene) + CH4
Side reaction : 2 C6H6 <=> C12H10 (diphenyl) + H2

All values are GIVEN project data. Kinetics, costs and K-values are
simplified values chosen for this learning project.
"""
R = 8.314                      # J/(mol·K)

# ---------------- Production target & operating basis
P_B = 265.0                    # benzene product, kmol/h
HOURS = 8000                   # operating hours per year
Y_FH = 0.95                    # H2 mole fraction in make-up gas (rest CH4)
H2_RATIO = 5.0                 # H2 / toluene at reactor inlet

# ---------------- Molecular weights, g/mol
MW = {"H2": 2.016, "CH4": 16.04, "B": 78.11, "T": 92.14, "D": 154.21}

# ---------------- Antoine constants: log10(P/mmHg) = A - B/(C + T/°C)
ANTOINE = {"B": (6.90565, 1211.033, 220.790),
           "T": (6.95464, 1344.800, 219.482)}

# ---------------- Reactor (adiabatic PFR)
T_IN = 894.0                   # K   (621 °C)
P_REACTOR = 34e5               # Pa  (34 bar)
T_MAX = 977.0                  # K   (704 °C) - above this, hydrocracking!
DH_RXN = -41_800.0             # J/mol toluene reacted
K0 = 5.0e11                    # (m3/kmol)^0.5 / s
EA = 217_600.0                 # J/mol
# rate r = k * C_T * C_H2**0.5   [kmol/(m3·s)], C in kmol/m3
CP = {"H2": 30.0, "CH4": 70.0, "B": 200.0, "T": 250.0, "D": 380.0}  # J/(mol·K), ~900 K

# ---------------- Flash drum (after cooling)
T_FLASH = 38.0                 # °C
P_FLASH = 33.0                 # bar
K_GAS = {"H2": 60.0, "CH4": 10.0}  # light gases
K_D = 1.0e-5                   # diphenyl (essentially non-volatile)

# ---------------- Benzene column (benzene / toluene split, 1 atm)
REC_B = 0.995                  # fraction of benzene recovered in distillate
REC_T = 0.995                  # fraction of toluene recovered in bottoms
R_FACTOR = 1.3                 # operating reflux = 1.3 x minimum

# ---------------- Prices and costs (project values)
PRICE = {"B": 1.10, "T": 0.80, "H2": 2.00}      # $/kg
FUEL_PRICE = 8.0                                 # $/GJ
HHV = {"H2": 0.286, "CH4": 0.890, "D": 6.25}     # GJ/kmol
REACTOR_COST_50 = 1.5e6        # $ installed for a 50 m3 reactor
REACTOR_EXP = 0.6              # six-tenths rule
ANNUAL_FACTOR = 1 / 3          # capital annualized over ~3 years
COMP_COST = 800.0              # $/yr per (kmol/h) of recycle gas
TOL_RECYCLE_COST = 30_000.0     # $/yr per (kmol/h) of toluene recycle (column + pump)
