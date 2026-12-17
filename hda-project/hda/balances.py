"""Milestone 1 - Level-3 material balances with recycle and purge.

Write the functions below. Check your work with:  pytest -v -k m1
"""
import numpy as np
from . import data as d


def selectivity(x):
    """Fraction of converted toluene that ends up as benzene.

    Douglas (1988) correlation, valid for x < 0.97:
        S = 1 - 0.0036 / (1 - x)**1.544

    Must work for a single number AND for a NumPy array of x values.
    """
    raise NotImplementedError("Milestone 1: write selectivity(x)")


def plant_flows(x, y_PH, P_B=d.P_B):
    """Return a dict of plant flows (kmol/h) for:
        x    = toluene conversion per reactor pass
        y_PH = mole fraction of H2 in the purge gas

    Keys to return: "S", "F_FT", "F_T", "R_T", "P_D", "F_G", "P_G", "R_G"

    Steps
    -----
    1. S = selectivity(x)
    2. Fresh toluene        F_FT = P_B / S
    3. Toluene to reactor   F_T  = F_FT / x
    4. Recycled toluene     R_T  = F_T - F_FT
    5. Diphenyl             P_D  = P_B * (1 - S) / (2 * S)
    6. Gas balances: 2 LINEAR equations, 2 unknowns (F_G = make-up gas, P_G = purge)
         H2 : Y_FH*F_G = (F_FT - P_D) + y_PH*P_G
         CH4: (1-Y_FH)*F_G + F_FT = (1-y_PH)*P_G
       Write them as A @ [F_G, P_G] = b and use np.linalg.solve.
    7. Recycle gas so that H2/toluene = H2_RATIO at the reactor inlet:
         R_G = (H2_RATIO*F_T - Y_FH*F_G) / y_PH
    """
    raise NotImplementedError("Milestone 1: write plant_flows(x, y_PH)")


def reactor_inlet(flows, y_PH):
    """Molar flows (kmol/h) entering the reactor, as a dict with keys
    "H2", "CH4", "B", "T", "D".

    Reactor feed = make-up gas + recycle gas + all toluene (fresh + recycle).
    Benzene and diphenyl are 0 at the inlet (assume perfect separation).
    """
    raise NotImplementedError("Milestone 1: write reactor_inlet(flows, y_PH)")
