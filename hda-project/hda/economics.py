"""Milestone 5 - Economic potential of the plant ($/yr).

Check your work with:  pytest -v -k m5
"""
from . import data as d
from .balances import plant_flows, reactor_inlet
from .reactor import reactor_volume


def economic_potential(x, y_PH, detail=False):
    """EP = revenues - costs, all in $/yr (multiply hourly values by d.HOURS).

    + benzene sales      P_B  [kmol/h] * MW_B * PRICE_B
    + fuel credit        purge gas (H2 + CH4) and diphenyl burned as fuel:
                         (kmol/h * HHV [GJ/kmol]) * FUEL_PRICE
    - fresh toluene      F_FT * MW_T * PRICE_T
    - make-up gas        only its H2 is paid for: Y_FH*F_G * MW_H2 * PRICE_H2
    - reactor            REACTOR_COST_50 * (V/50)**REACTOR_EXP * ANNUAL_FACTOR
                         (V from reactor_volume - your Milestone 2!)
    - compressor         COMP_COST * R_G          (already per year)
    - toluene recycle    TOL_RECYCLE_COST * R_T   (already per year)

    If detail=True return a dict containing "EP", every item above, "V" and
    "T_out" (useful for the cost-breakdown chart); otherwise return EP only.
    """
    raise NotImplementedError("Milestone 5: write economic_potential(x, y_PH)")
