"""Automatic checks for the HDA plant project.

Run all:            pytest -v
Run one milestone:  pytest -v -k m1      (m1 ... m6)

A test fails with NotImplementedError until you write that function.
Reference values come from a verified solution; tolerances allow for
small differences in solver settings.
"""
import numpy as np
import pytest

from hda import data as d

X, Y = 0.75, 0.40          # standard test case
rel = dict(rel=2e-3)


# ---------------------------------------------------------------- M1
def test_m1_selectivity():
    from hda.balances import selectivity
    assert selectivity(0.75) == pytest.approx(0.96937, abs=1e-4)
    assert selectivity(0.50) == pytest.approx(0.98946, abs=1e-4)
    xs = np.array([0.5, 0.7, 0.9])            # must work on arrays too
    assert np.all(np.diff(selectivity(xs)) < 0), "S must fall as x rises"


def test_m1_plant_flows():
    from hda.balances import plant_flows
    f = plant_flows(X, Y)
    assert f["F_FT"] == pytest.approx(273.37, **rel)
    assert f["F_T"] == pytest.approx(364.49, **rel)
    assert f["R_T"] == pytest.approx(91.12, **rel)
    assert f["P_D"] == pytest.approx(4.18, rel=5e-3)
    assert f["F_G"] == pytest.approx(492.47, **rel)
    assert f["P_G"] == pytest.approx(496.65, **rel)
    assert f["R_G"] == pytest.approx(3386.5, **rel)


def test_m1_atom_balances():
    """Physics check: carbon and hydrogen atoms in = out for the whole plant."""
    from hda.balances import plant_flows
    f = plant_flows(X, Y)
    C_in = 7 * f["F_FT"] + 1 * (1 - d.Y_FH) * f["F_G"]
    C_out = 6 * d.P_B + 12 * f["P_D"] + 1 * (1 - Y) * f["P_G"]
    H_in = 8 * f["F_FT"] + 2 * d.Y_FH * f["F_G"] + 4 * (1 - d.Y_FH) * f["F_G"]
    H_out = 6 * d.P_B + 10 * f["P_D"] + 2 * Y * f["P_G"] + 4 * (1 - Y) * f["P_G"]
    assert C_in == pytest.approx(C_out, rel=1e-9)
    assert H_in == pytest.approx(H_out, rel=1e-9)


def test_m1_reactor_inlet_ratio():
    from hda.balances import plant_flows, reactor_inlet
    inl = reactor_inlet(plant_flows(X, Y), Y)
    assert inl["H2"] / inl["T"] == pytest.approx(d.H2_RATIO, rel=1e-9)


# ---------------------------------------------------------------- M2
def test_m2_rate_constant():
    from hda.reactor import rate_constant
    assert rate_constant(900.0) == pytest.approx(d.K0 * np.exp(-d.EA / (d.R * 900)), rel=1e-12)
    assert rate_constant(950.0) > rate_constant(900.0)


def test_m2_reactor_volume():
    from hda.balances import plant_flows, reactor_inlet
    from hda.reactor import reactor_volume
    V, T_out = reactor_volume(reactor_inlet(plant_flows(X, Y), Y), X)
    assert V == pytest.approx(44.52, rel=1e-2)
    assert T_out == pytest.approx(933.6, abs=1.0)
    assert T_out < d.T_MAX, "reactor outlet hotter than the hydrocracking limit!"


def test_m2_energy_balance():
    """Adiabatic temperature rise must match a hand energy balance (within 2 K)."""
    from hda.balances import plant_flows, reactor_inlet
    from hda.reactor import reactor_volume
    inl = reactor_inlet(plant_flows(X, Y), Y)
    V, T_out = reactor_volume(inl, X)
    cp_in = sum(inl[s] * d.CP[s] for s in inl)                 # per kmol/h basis
    dT_hand = X * inl["T"] * (-d.DH_RXN) / cp_in
    assert (T_out - d.T_IN) == pytest.approx(dT_hand, abs=2.0)


# ---------------------------------------------------------------- M3
OUTLET = {"H2": 1553.27, "CH4": 2329.91, "B": 265.0, "T": 91.12, "D": 4.18}


def test_m3_k_values():
    from hda.flash import k_values
    K = k_values()
    assert K[2] == pytest.approx(6.80e-3, rel=1e-2)   # benzene
    assert K[3] == pytest.approx(2.18e-3, rel=1e-2)   # toluene


def test_m3_flash():
    from hda.flash import flash
    beta, vap, liq = flash(OUTLET)
    assert beta == pytest.approx(0.9141, abs=1e-3)
    assert vap["B"] == pytest.approx(17.88, rel=1e-2)
    assert liq["T"] == pytest.approx(89.06, rel=1e-2)
    for s in OUTLET:                                   # component balances
        assert vap[s] + liq[s] == pytest.approx(OUTLET[s], rel=1e-8)


# ---------------------------------------------------------------- M4
def test_m4_volatility():
    from hda.column import boiling_point, relative_volatility
    assert boiling_point("B") == pytest.approx(80.10, abs=0.05)
    assert boiling_point("T") == pytest.approx(110.63, abs=0.05)
    assert relative_volatility() == pytest.approx(2.471, abs=2e-3)


def test_m4_shortcut_design():
    from hda.column import splits, fenske, underwood_rmin, gilliland_N
    xF, xD, xW, D, W = splits(247.12, 89.06)
    assert (xF, xD, xW) == pytest.approx((0.7351, 0.9982, 0.0138), abs=2e-4)
    a = 2.4712
    Nmin = fenske(xD, xW, a)
    Rmin = underwood_rmin(xF, xD, a)
    assert Nmin == pytest.approx(11.70, abs=0.05)
    assert Rmin == pytest.approx(0.9116, abs=2e-3)
    assert gilliland_N(Nmin, 1.3 * Rmin, Rmin) == pytest.approx(25.41, abs=0.2)


def test_m4_mccabe_thiele_agrees_with_shortcut():
    from hda.column import mccabe_thiele
    n, stairs = mccabe_thiele(0.7351, 0.9982, 0.0138, 2.4712, 1.185)
    assert 24 <= n <= 26


# ---------------------------------------------------------------- M5
def test_m5_economic_potential():
    from hda.economics import economic_potential
    assert economic_potential(X, Y) == pytest.approx(22.232e6, rel=5e-3)
    assert economic_potential(0.90, Y) < economic_potential(X, Y)   # too much by-product
    assert economic_potential(0.50, Y) < economic_potential(X, Y)   # too much recycle


# ---------------------------------------------------------------- M6
def test_m6_optimum():
    from hda.optimize_plant import optimize
    x, y, EP, res = optimize()
    assert x == pytest.approx(0.747, abs=0.01)
    assert y == pytest.approx(0.406, abs=0.02)
    assert EP == pytest.approx(22.23e6, rel=5e-3)
