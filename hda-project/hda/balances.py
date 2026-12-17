"""Milestone 1 - Level-3 material balances with recycle and purge."""
import numpy as np
from . import data as d


def selectivity(x):
    """Fraction of converted toluene that ends up as benzene product.
    Correlation from Douglas (1988), valid for x < 0.97."""
    return 1 - 0.0036 / (1 - x) ** 1.544


def plant_flows(x, y_PH, P_B=d.P_B):
    """All plant flows (kmol/h) for conversion x and purge H2 fraction y_PH."""
    S = selectivity(x)
    F_FT = P_B / S                         # fresh toluene
    F_T = F_FT / x                         # toluene entering reactor
    R_T = F_T - F_FT                       # recycled toluene
    P_D = P_B * (1 - S) / (2 * S)          # diphenyl by-product

    # Gas balances: unknowns F_G (make-up gas) and P_G (purge)
    # H2 :  Y_FH*F_G = (F_FT - P_D) + y_PH*P_G
    # CH4: (1-Y_FH)*F_G + F_FT = (1 - y_PH)*P_G
    A = np.array([[d.Y_FH, -y_PH],
                  [1 - d.Y_FH, -(1 - y_PH)]])
    b = np.array([F_FT - P_D, -F_FT])
    F_G, P_G = np.linalg.solve(A, b)

    # Recycle gas sets H2/toluene = 5 at reactor inlet
    R_G = (d.H2_RATIO * F_T - d.Y_FH * F_G) / y_PH
    return {"S": S, "F_FT": F_FT, "F_T": F_T, "R_T": R_T, "P_D": P_D,
            "F_G": F_G, "P_G": P_G, "R_G": R_G}


def reactor_inlet(flows, y_PH):
    """Molar flows (kmol/h) of each species entering the reactor."""
    H2 = d.Y_FH * flows["F_G"] + y_PH * flows["R_G"]
    CH4 = (1 - d.Y_FH) * flows["F_G"] + (1 - y_PH) * flows["R_G"]
    return {"H2": H2, "CH4": CH4, "B": 0.0, "T": flows["F_T"], "D": 0.0}
