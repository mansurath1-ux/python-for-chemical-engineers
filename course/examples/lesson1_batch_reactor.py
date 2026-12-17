"""
Lesson 1: Batch reactor, A -> B -> C (first-order reactions in series)

    dCA/dt = -k1*CA
    dCB/dt =  k1*CA - k2*CB
    dCC/dt =  k2*CB

Goal: find the time at which the intermediate B reaches its maximum.
That is a classic reaction-engineering question you'd normally solve by hand.
"""
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")  # save to file instead of opening a window
import matplotlib.pyplot as plt

# --- Parameters (change these and re-run!) ---
k1 = 0.5      # 1/min
k2 = 0.2      # 1/min
CA0 = 1.0     # mol/L
t_end = 30.0  # min


def rates(t, C):
    CA, CB, CC = C
    return [-k1 * CA,
            k1 * CA - k2 * CB,
            k2 * CB]


t_eval = np.linspace(0, t_end, 301)
sol = solve_ivp(rates, (0, t_end), [CA0, 0.0, 0.0], t_eval=t_eval)
CA, CB, CC = sol.y

# Numerical answer
i_max = np.argmax(CB)
print(f"Numerical:  B peaks at t = {sol.t[i_max]:.2f} min, CB = {CB[i_max]:.3f} mol/L")

# Analytical answer from the textbook: t_max = ln(k1/k2) / (k1 - k2)
t_max = np.log(k1 / k2) / (k1 - k2)
print(f"Analytical: t_max = {t_max:.2f} min")

# Plot
plt.plot(sol.t, CA, label="A")
plt.plot(sol.t, CB, label="B")
plt.plot(sol.t, CC, label="C")
plt.axvline(t_max, ls="--", c="gray", lw=0.8)
plt.xlabel("Time (min)")
plt.ylabel("Concentration (mol/L)")
plt.title("Batch reactor: A → B → C")
plt.legend()
plt.savefig("lesson1_plot.png", dpi=150)
print("Plot saved to lesson1_plot.png")
