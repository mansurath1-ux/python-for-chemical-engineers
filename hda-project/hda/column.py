"""Milestone 4 - Benzene/toluene column: shortcut design + McCabe-Thiele."""
import numpy as np
from scipy.optimize import brentq
from . import data as d
from .flash import psat_mmHg


def boiling_point(comp, P_mmHg=760.0):
    return brentq(lambda T: psat_mmHg(comp, T) - P_mmHg, 0, 300)


def relative_volatility():
    """Geometric mean of alpha at the benzene and toluene boiling points."""
    a1 = psat_mmHg("B", boiling_point("B")) / psat_mmHg("T", boiling_point("B"))
    a2 = psat_mmHg("B", boiling_point("T")) / psat_mmHg("T", boiling_point("T"))
    return np.sqrt(a1 * a2)


def splits(F_B, F_T, rec_B=d.REC_B, rec_T=d.REC_T):
    D_B, D_T = rec_B * F_B, (1 - rec_T) * F_T
    W_B, W_T = F_B - D_B, F_T - D_T
    xF = F_B / (F_B + F_T)
    xD = D_B / (D_B + D_T)
    xW = W_B / (W_B + W_T)
    return xF, xD, xW, D_B + D_T, W_B + W_T


def fenske(xD, xW, alpha):
    return np.log((xD / (1 - xD)) * ((1 - xW) / xW)) / np.log(alpha)


def underwood_rmin(xF, xD, alpha):
    """Binary, saturated-liquid feed (q = 1)."""
    return (xD / xF - alpha * (1 - xD) / (1 - xF)) / (alpha - 1)


def gilliland_N(Nmin, R, Rmin):
    """Eduljee form of the Gilliland correlation; N includes the reboiler."""
    X = (R - Rmin) / (R + 1)
    Y = 0.75 * (1 - X ** 0.5668)
    return (Nmin + Y) / (1 - Y)


def mccabe_thiele(xF, xD, xW, alpha, R):
    """Step off stages from the top. Returns stage count and the staircase."""
    def y_eq(x):
        return alpha * x / (1 + (alpha - 1) * x)

    def x_eq(y):
        return y / (alpha - (alpha - 1) * y)

    x_int = xF                                   # q = 1: q-line is vertical
    y_int = R / (R + 1) * x_int + xD / (R + 1)
    slope_s = (y_int - xW) / (x_int - xW)
    pts = [(xD, xD)]
    x, y, n = xD, xD, 0
    while x > xW and n < 200:
        x = x_eq(y); pts.append((x, y)); n += 1
        if x <= xW:
            break
        y = (R / (R + 1) * x + xD / (R + 1)) if x > x_int else (xW + slope_s * (x - xW))
        pts.append((x, y))
    return n, np.array(pts)
