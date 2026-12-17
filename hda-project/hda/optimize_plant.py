"""Milestone 6 - Find the most profitable conversion and purge composition."""
import numpy as np
from scipy.optimize import minimize
from .economics import economic_potential


def optimize(x0=(0.70, 0.40)):
    res = minimize(lambda u: -economic_potential(*u) / 1e6, x0,
                   bounds=[(0.40, 0.90), (0.10, 0.90)], method="L-BFGS-B")
    return res.x[0], res.x[1], -res.fun * 1e6, res
