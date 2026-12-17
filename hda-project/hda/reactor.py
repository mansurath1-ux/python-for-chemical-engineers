"""Milestone 2 - Adiabatic plug-flow reactor (main reaction only)."""
import numpy as np
from scipy.integrate import solve_ivp
from . import data as d

SPECIES = ["H2", "CH4", "B", "T", "D"]


def rate_constant(T):
    """k in (m3/kmol)^0.5 / s."""
    return d.K0 * np.exp(-d.EA / (d.R * T))


def pfr_rhs(V, y):
    """y = [F_H2, F_CH4, F_B, F_T, F_D (kmol/s), T (K)]; V in m3."""
    F = y[:5]
    T = y[5]
    Ftot = F.sum()
    Q = Ftot * 1000 * d.R * T / d.P_REACTOR          # m3/s (ideal gas)
    C = F / Q                                        # kmol/m3
    r = rate_constant(T) * C[3] * np.sqrt(max(C[0], 0.0))   # kmol/(m3·s)
    dF = np.array([-r, r, r, -r, 0.0])
    cp_flow = sum(F[i] * 1000 * d.CP[s] for i, s in enumerate(SPECIES))  # W/K
    dT = (-d.DH_RXN) * r * 1000 / cp_flow
    return np.concatenate([dF, [dT]])


def simulate_pfr(inlet, V_max=2000.0, x_target=None):
    """Integrate along the reactor. inlet: dict of kmol/h.
    If x_target is given, stop when toluene conversion reaches it."""
    F0 = np.array([inlet[s] for s in SPECIES]) / 3600.0
    y0 = np.concatenate([F0, [d.T_IN]])
    FT0 = F0[3]
    events = None
    if x_target is not None:
        def reach(V, y):
            return (1 - y[3] / FT0) - x_target
        reach.terminal = True
        events = reach
    sol = solve_ivp(pfr_rhs, (0, V_max), y0, events=events,
                    max_step=V_max / 500, rtol=1e-8, atol=1e-12)
    conv = 1 - sol.y[3] / FT0
    return sol.t, conv, sol.y[5], sol


def reactor_volume(inlet, x):
    """Volume (m3) and outlet temperature (K) to reach conversion x."""
    V, conv, T, sol = simulate_pfr(inlet, x_target=x)
    if sol.status != 1:
        raise ValueError(f"conversion {x} not reached within V_max")
    return sol.t_events[0][0], sol.y_events[0][0][5]
