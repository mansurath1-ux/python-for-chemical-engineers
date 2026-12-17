# Capstone: Design a Benzene Plant in Python (HDA process)

Read **[HDA_Capstone_Project_Brief.pdf](HDA_Capstone_Project_Brief.pdf)** first. It has the mission, the equations,
the milestones, the timeline and the grading rubric.

## Setup
    pip install numpy scipy matplotlib pandas pytest
    cd hda-project

## Work loop (one milestone at a time)
1. Open the file for the milestone (`hda/balances.py` is Milestone 1) and read the docstrings.
2. Replace each `raise NotImplementedError(...)` with your code.
3. Check it:  `pytest -v -k m1`   (m1 ... m6; plain `pytest -v` runs everything)
4. All green? Commit and move on.

When Milestones 1–6 pass:  `python run_all.py` writes your figures and tables to `results/`.

| Milestone | File | Topic |
|---|---|---|
| M1 | hda/balances.py | material balances with recycle and purge |
| M2 | hda/reactor.py | adiabatic PFR (solve_ivp + events) |
| M3 | hda/flash.py | flash drum (Rachford–Rice) |
| M4 | hda/column.py | Fenske–Underwood–Gilliland + McCabe–Thiele |
| M5 | hda/economics.py | economic potential |
| M6 | hda/optimize_plant.py | optimization of x and y_PH |
| M7 | run_all.py | final report |

`hda/data.py` holds all the given data. Don't change it, or the tests will not match.
