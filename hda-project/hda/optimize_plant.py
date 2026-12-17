"""Milestone 6 - Find the most profitable conversion and purge composition.

Check your work with:  pytest -v -k m6
"""
import numpy as np
from scipy.optimize import minimize
from .economics import economic_potential


def optimize(x0=(0.70, 0.40)):
    """Maximize economic_potential over (x, y_PH).

    - SciPy minimizes, so minimize the NEGATIVE of EP.
    - Divide EP by 1e6 inside the objective: optimizers like numbers near 1.
    - Bounds: x in (0.40, 0.90), y_PH in (0.10, 0.90); method="L-BFGS-B".
    Return (x_opt, y_opt, EP_opt_in_dollars_per_year, res).
    Then try several different x0 values: do they all agree?
    """
    raise NotImplementedError("Milestone 6: write optimize()")
