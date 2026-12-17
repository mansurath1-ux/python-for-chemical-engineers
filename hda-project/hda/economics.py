"""Milestone 5 - Economic potential of the plant ($/yr)."""
from . import data as d
from .balances import plant_flows, reactor_inlet
from .reactor import reactor_volume


def economic_potential(x, y_PH, detail=False):
    fl = plant_flows(x, y_PH)
    V, T_out = reactor_volume(reactor_inlet(fl, y_PH), x)
    h = d.HOURS
    benzene = d.P_B * d.MW["B"] * d.PRICE["B"] * h
    toluene = fl["F_FT"] * d.MW["T"] * d.PRICE["T"] * h
    gas = fl["F_G"] * d.Y_FH * d.MW["H2"] * d.PRICE["H2"] * h
    fuel = (fl["P_G"] * (y_PH * d.HHV["H2"] + (1 - y_PH) * d.HHV["CH4"])
            + fl["P_D"] * d.HHV["D"]) * d.FUEL_PRICE * h
    reactor = d.REACTOR_COST_50 * (V / 50) ** d.REACTOR_EXP * d.ANNUAL_FACTOR
    comp = d.COMP_COST * fl["R_G"]
    tol = d.TOL_RECYCLE_COST * fl["R_T"]
    EP = benzene + fuel - toluene - gas - reactor - comp - tol
    if not detail:
        return EP
    return {"EP": EP, "benzene": benzene, "fuel": fuel, "toluene": -toluene,
            "makeup_gas": -gas, "reactor": -reactor, "compressor": -comp,
            "toluene_recycle": -tol, "V": V, "T_out": T_out, **fl}
