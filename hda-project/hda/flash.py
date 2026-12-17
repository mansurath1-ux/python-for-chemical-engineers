"""Milestone 3 - Flash drum after the reactor cooler.

Check your work with:  pytest -v -k m3
"""
import numpy as np
from scipy.optimize import brentq
from . import data as d

ORDER = ["H2", "CH4", "B", "T", "D"]


def psat_mmHg(comp, T_C):
    """Antoine vapor pressure (mmHg) of "B" or "T" at T_C (°C). Use d.ANTOINE."""
    raise NotImplementedError("Milestone 3: write psat_mmHg(comp, T_C)")


def k_values(T_C=d.T_FLASH, P_bar=d.P_FLASH):
    """NumPy array of K-values in ORDER.
    H2, CH4: from d.K_GAS.  B, T: Raoult's law K = Psat/P (1 bar = 750.062 mmHg).
    D: d.K_D."""
    raise NotImplementedError("Milestone 3: write k_values()")


def rachford_rice(beta, z, K):
    """sum( z*(K-1) / (1 + beta*(K-1)) ), where beta = V/F."""
    raise NotImplementedError("Milestone 3: write rachford_rice(beta, z, K)")


def flash(feed, T_C=d.T_FLASH, P_bar=d.P_FLASH):
    """Isothermal flash of `feed` (dict, kmol/h).
    Return (beta, vapor_dict, liquid_dict); the dicts hold kmol/h of each species.

    Steps: z = feed fractions; solve Rachford-Rice for beta with brentq on
    (1e-10, 1 - 1e-10); x = z/(1 + beta(K-1)); y = K*x; V = beta*F; L = F - V.
    """
    raise NotImplementedError("Milestone 3: write flash(feed)")
