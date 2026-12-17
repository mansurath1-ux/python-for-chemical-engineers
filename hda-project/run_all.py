"""Milestone 7 - Run the whole plant design and write the final report.

Usage:  python run_all.py
Creates the folder results/ with figures, a stream table and a summary.
"""
import pathlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from hda import data as d
from hda.balances import selectivity, plant_flows, reactor_inlet
from hda.reactor import simulate_pfr, reactor_volume
from hda.flash import flash
from hda.column import (relative_volatility, splits, fenske, underwood_rmin,
                        gilliland_N, mccabe_thiele)
from hda.economics import economic_potential
from hda.optimize_plant import optimize

OUT = pathlib.Path("results")
OUT.mkdir(exist_ok=True)
plt.rcParams.update({"figure.figsize": (6.4, 4.2), "axes.grid": True, "grid.alpha": 0.3})

# ------------------------------------------------ 1. optimum design
try:
    x, y_PH, EP, res = optimize()
except NotImplementedError as e:
    raise SystemExit(f"Not ready yet -> {e}\nFinish Milestones 1-6 first (check with: pytest -v).")
print(f"Optimum: conversion x = {x:.3f}, purge H2 fraction y_PH = {y_PH:.3f}")
print(f"Economic potential = ${EP/1e6:.2f} M/yr\n")

fl = plant_flows(x, y_PH)
inlet = reactor_inlet(fl, y_PH)
V, T_out = reactor_volume(inlet, x)

# ------------------------------------------------ 2. figures
# (a) selectivity
xs = np.linspace(0.3, 0.95, 200)
plt.figure(); plt.plot(xs, selectivity(xs))
plt.axvline(x, ls="--", c="gray", label=f"optimum x = {x:.2f}")
plt.xlabel("Toluene conversion per pass, x"); plt.ylabel("Selectivity S")
plt.title("Selectivity to benzene"); plt.legend(); plt.tight_layout()
plt.savefig(OUT / "fig1_selectivity.png", dpi=150); plt.close()

# (b) reactor profile
Vp, conv, Tp, _ = simulate_pfr(inlet, x_target=x)
fig, ax1 = plt.subplots()
ax1.plot(Vp, conv, c="tab:blue"); ax1.set_xlabel("Reactor volume (m³)")
ax1.set_ylabel("Conversion", color="tab:blue")
ax2 = ax1.twinx(); ax2.plot(Vp, Tp - 273.15, c="tab:red"); ax2.grid(False)
ax2.set_ylabel("Temperature (°C)", color="tab:red")
ax2.axhline(d.T_MAX - 273.15, c="tab:red", ls=":", lw=1)
ax1.set_title(f"Adiabatic PFR: V = {V:.1f} m³, T_out = {T_out-273.15:.0f} °C")
fig.tight_layout(); fig.savefig(OUT / "fig2_reactor.png", dpi=150); plt.close(fig)

# (c) economic potential map
xg = np.linspace(0.5, 0.88, 25); yg = np.linspace(0.15, 0.80, 25)
EPg = np.array([[economic_potential(a, b) / 1e6 for a in xg] for b in yg])
plt.figure()
cs = plt.contourf(xg, yg, EPg, levels=20, cmap="viridis"); plt.colorbar(cs, label="EP (M$/yr)")
plt.contour(xg, yg, EPg, levels=10, colors="k", linewidths=0.4)
plt.plot(x, y_PH, "r*", ms=14, label="optimum"); plt.legend()
plt.xlabel("Conversion x"); plt.ylabel("H₂ fraction in purge, y_PH")
plt.title("Economic potential"); plt.tight_layout()
plt.savefig(OUT / "fig3_ep_map.png", dpi=150); plt.close()

# (d) cost breakdown at optimum
det = economic_potential(x, y_PH, detail=True)
items = {"benzene − toluene\n(raw-material margin)": det["benzene"] + det["toluene"],
         "fuel credit": det["fuel"], "make-up gas": det["makeup_gas"],
         "compressor": det["compressor"], "toluene recycle": det["toluene_recycle"],
         "reactor": det["reactor"]}
vals = np.array(list(items.values())) / 1e6
plt.figure(figsize=(6.8, 4.2))
plt.barh(list(items), vals, color=["tab:green" if v > 0 else "tab:red" for v in vals])
for i, v in enumerate(vals):
    plt.text(v + (0.4 if v > 0 else -0.4), i, f"{v:+.1f}", va="center",
             ha="left" if v > 0 else "right", fontsize=9)
plt.axvline(0, c="k", lw=0.8); plt.xlim(-22, 32); plt.gca().invert_yaxis()
plt.xlabel("M$/yr"); plt.title(f"Where the money goes: EP = {EP/1e6:.1f} M$/yr")
plt.tight_layout(); plt.savefig(OUT / "fig4_costs.png", dpi=150); plt.close()

# ------------------------------------------------ 3. separation
outlet = {"H2": inlet["H2"] - fl["F_FT"] + fl["P_D"], "CH4": inlet["CH4"] + fl["F_FT"],
          "B": fl["F_FT"] - 2 * fl["P_D"], "T": fl["R_T"], "D": fl["P_D"]}
beta, vap, liq = flash(outlet)
alpha = relative_volatility()
xF, xD, xW, D, W = splits(liq["B"], liq["T"])
Nmin = fenske(xD, xW, alpha)
Rmin = underwood_rmin(xF, xD, alpha)
R = d.R_FACTOR * Rmin
N = gilliland_N(Nmin, R, Rmin)
n_mt, stairs = mccabe_thiele(xF, xD, xW, alpha, R)

# (e) McCabe-Thiele
xx = np.linspace(0, 1, 200)
plt.figure(figsize=(5.2, 5))
plt.plot(xx, alpha * xx / (1 + (alpha - 1) * xx), label=f"equilibrium (α = {alpha:.2f})")
plt.plot([0, 1], [0, 1], "k", lw=0.8)
plt.plot(stairs[:, 0], stairs[:, 1], "r", lw=0.9, label=f"{n_mt} stages")
plt.xlabel("x benzene (liquid)"); plt.ylabel("y benzene (vapor)")
plt.title(f"Benzene column, R = {R:.2f}"); plt.legend(); plt.tight_layout()
plt.savefig(OUT / "fig5_mccabe_thiele.png", dpi=150); plt.close()

# ------------------------------------------------ 4. stream table
purge_frac = fl["P_G"] / (fl["P_G"] + fl["R_G"])
streams = {
    "Fresh toluene": {"T": fl["F_FT"]},
    "Make-up gas":   {"H2": d.Y_FH * fl["F_G"], "CH4": (1 - d.Y_FH) * fl["F_G"]},
    "Reactor inlet": inlet,
    "Reactor outlet": outlet,
    "Flash vapor":   vap,
    "Purge":         {k: v * purge_frac for k, v in vap.items()},
    "Flash liquid":  liq,
}
table = pd.DataFrame(streams).fillna(0.0).reindex(["H2", "CH4", "B", "T", "D"])
table.loc["Total"] = table.sum()
table.round(2).to_csv(OUT / "stream_table.csv")

summary = pd.Series({
    "Conversion x": x, "Purge H2 fraction": y_PH, "Selectivity": fl["S"],
    "Economic potential (M$/yr)": EP / 1e6, "Reactor volume (m3)": V,
    "Reactor outlet T (C)": T_out - 273.15, "Recycle gas (kmol/h)": fl["R_G"],
    "Flash V/F": beta, "Benzene lost to flash vapor (%)": 100 * vap["B"] / outlet["B"],
    "Relative volatility": alpha, "Nmin (Fenske)": Nmin, "Rmin (Underwood)": Rmin,
    "R operating": R, "N stages (Gilliland)": N, "N stages (McCabe-Thiele)": n_mt,
})
summary.round(4).to_csv(OUT / "summary.csv", header=["value"])
print("STREAM TABLE (kmol/h)\n", table.round(1).to_string(), "\n")
print("DESIGN SUMMARY\n", summary.round(3).to_string())
print(f"\nFigures and tables saved in {OUT.resolve()}")
