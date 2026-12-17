"""Milestone 4 - Benzene/toluene column: shortcut design + McCabe-Thiele.

Check your work with:  pytest -v -k m4
"""
import numpy as np
from scipy.optimize import brentq
from . import data as d
from .flash import psat_mmHg


def boiling_point(comp, P_mmHg=760.0):
    """Temperature (°C) where psat_mmHg(comp, T) = P_mmHg. Bracket: 0-300 °C."""
    raise NotImplementedError("Milestone 4: write boiling_point(comp)")


def relative_volatility():
    """alpha = Psat_B / Psat_T, evaluated at the benzene boiling point AND at the
    toluene boiling point; return the geometric mean sqrt(a1*a2)."""
    raise NotImplementedError("Milestone 4: write relative_volatility()")


def splits(F_B, F_T, rec_B=d.REC_B, rec_T=d.REC_T):
    """Column feed F_B, F_T (kmol/h). Distillate gets rec_B of the benzene and
    (1 - rec_T) of the toluene. Return (xF, xD, xW, D, W): benzene mole
    fractions in feed, distillate and bottoms, plus the D and W flows."""
    raise NotImplementedError("Milestone 4: write splits(F_B, F_T)")


def fenske(xD, xW, alpha):
    """Minimum stages (total reflux):
    Nmin = ln[ (xD/(1-xD)) * ((1-xW)/xW) ] / ln(alpha)"""
    raise NotImplementedError("Milestone 4: write fenske(xD, xW, alpha)")


def underwood_rmin(xF, xD, alpha):
    """Minimum reflux, binary, saturated-liquid feed (q = 1):
    Rmin = [ xD/xF - alpha*(1-xD)/(1-xF) ] / (alpha - 1)"""
    raise NotImplementedError("Milestone 4: write underwood_rmin(xF, xD, alpha)")


def gilliland_N(Nmin, R, Rmin):
    """Gilliland correlation (Eduljee form):
    X = (R - Rmin)/(R + 1);  Y = 0.75*(1 - X**0.5668);  N = (Nmin + Y)/(1 - Y)"""
    raise NotImplementedError("Milestone 4: write gilliland_N(Nmin, R, Rmin)")


def mccabe_thiele(xF, xD, xW, alpha, R):
    """Step off stages from the top of the column down.

    Equilibrium:      y = alpha*x / (1 + (alpha-1)*x)   ->  invert to get x from y
    Rectifying line:  y = R/(R+1)*x + xD/(R+1)            (used while x > xF)
    Stripping line:   straight line from (xW, xW) to the point on the
                      rectifying line at x = xF          (used while x <= xF)

    Loop: start at (xD, xD); go horizontally to the equilibrium curve (one stage);
    stop when x <= xW; otherwise go vertically to the operating line and repeat.
    Return (number_of_stages, array_of_staircase_points) for plotting.
    """
    raise NotImplementedError("Milestone 4: write mccabe_thiele(...)")
