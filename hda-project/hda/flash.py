"""Milestone 3 - Flash drum after the reactor cooler."""
import numpy as np
from scipy.optimize import brentq
from . import data as d

ORDER = ["H2", "CH4", "B", "T", "D"]


def psat_mmHg(comp, T_C):
    A, B, C = d.ANTOINE[comp]
    return 10 ** (A - B / (C + T_C))


def k_values(T_C=d.T_FLASH, P_bar=d.P_FLASH):
    P_mmHg = P_bar * 750.062
    return np.array([d.K_GAS["H2"], d.K_GAS["CH4"],
                     psat_mmHg("B", T_C) / P_mmHg,
                     psat_mmHg("T", T_C) / P_mmHg,
                     d.K_D])


def rachford_rice(beta, z, K):
    return np.sum(z * (K - 1) / (1 + beta * (K - 1)))


def flash(feed, T_C=d.T_FLASH, P_bar=d.P_FLASH):
    """feed: dict kmol/h. Returns V/F, vapor and liquid flow dicts (kmol/h)."""
    F_i = np.array([feed[s] for s in ORDER])
    F = F_i.sum()
    z = F_i / F
    K = k_values(T_C, P_bar)
    beta = brentq(rachford_rice, 1e-10, 1 - 1e-10, args=(z, K))
    x = z / (1 + beta * (K - 1))
    y = K * x
    V, L = beta * F, (1 - beta) * F
    return beta, dict(zip(ORDER, V * y)), dict(zip(ORDER, L * x))
