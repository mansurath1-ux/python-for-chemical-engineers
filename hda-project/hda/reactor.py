"""Milestone 2 - Adiabatic plug-flow reactor (main reaction only).

Check your work with:  pytest -v -k m2
"""
import numpy as np
from scipy.integrate import solve_ivp
from . import data as d

SPECIES = ["H2", "CH4", "B", "T", "D"]   # use this order everywhere


def rate_constant(T):
    """Arrhenius: k = K0 * exp(-EA / (R*T)),  units (m3/kmol)^0.5 / s."""
    raise NotImplementedError("Milestone 2: write rate_constant(T)")


def pfr_rhs(V, y):
    """Right-hand side of the PFR ODEs.

    y = [F_H2, F_CH4, F_B, F_T, F_D, T]   flows in kmol/s, T in K
    V = reactor volume (m3) is the independent variable (like time).

    Steps
    -----
    1. Volumetric flow (ideal gas):  Q = F_total*1000 * R * T / P_REACTOR   [m3/s]
    2. Concentrations:               C = F / Q                              [kmol/m3]
    3. Rate:   r = k(T) * C_T * sqrt(C_H2)                                 [kmol/(m3·s)]
    4. Mole balances, dF/dV for H2, CH4, B, T, D = [-r, +r, +r, -r, 0]
    5. Energy balance (adiabatic):
         dT/dV = (-DH_RXN) * r*1000 / sum(F_i*1000 * CP_i)
    6. Return the 6 derivatives as one array.
    """
    raise NotImplementedError("Milestone 2: write pfr_rhs(V, y)")


def simulate_pfr(inlet, V_max=2000.0, x_target=None):
    """Integrate pfr_rhs from V = 0 with inlet flows (dict, kmol/h; convert to
    kmol/s!) and T = T_IN.

    If x_target is given, use a terminal EVENT that stops the integration when
    toluene conversion 1 - F_T/F_T0 reaches x_target.

    Return (V_array, conversion_array, T_array, sol).
    Tip: solve_ivp(..., max_step=V_max/500, rtol=1e-8, atol=1e-12)
    """
    raise NotImplementedError("Milestone 2: write simulate_pfr(inlet, ...)")


def reactor_volume(inlet, x):
    """Volume (m3) and outlet temperature (K) needed to reach conversion x.
    Use simulate_pfr with x_target=x and read sol.t_events / sol.y_events.
    Raise ValueError if the event never happened (sol.status != 1).
    """
    raise NotImplementedError("Milestone 2: write reactor_volume(inlet, x)")
