# Python for Chemical Engineers

> 🔑 **You are on the `solution` branch.** `hda-project/hda/` contains the complete reference solution and all 14 tests pass. Switch back to `main` to work on your own version.

A self-study course and a capstone design project: learning Python by solving
real chemical engineering problems.

## 📘 1. The course — [`course/`](course/)
**[Python_for_Chemical_Engineers.pdf](course/Python_for_Chemical_Engineers.pdf)**: 64 slides in 7 modules, each with lessons, worked examples, a hands-on *trial* and a quiz. The answer key is at the back.

| Module | Topic | ChemE examples |
|---|---|---|
| 1 | Python basics | ideal gas, Reynolds number |
| 2 | NumPy & plotting | Antoine vapor pressure |
| 3 | Solving equations | van der Waals, bubble point |
| 4 | ODEs | batch reactor, draining tank, non-isothermal CSTR |
| 5 | Data & curve fitting | Arrhenius parameters |
| 6 | Optimization | insulation thickness, tank design |
| 7 | Capstones | flash drum, project ideas |

- `course/examples/`: every example from the slides (`.py`) plus its expected output (`.out`)
- `course/solutions/`: solutions to Trials 1–6 (try them yourself first!)

## 🏭 2. Capstone project: design a benzene plant — [`hda-project/`](hda-project/)
**[HDA_Capstone_Project_Brief.pdf](hda-project/HDA_Capstone_Project_Brief.pdf)**: a 6-week project designing a toluene hydrodealkylation plant, covering recycle balances, an adiabatic PFR, a flash drum, a distillation column, economics and optimization.

```bash
pip install numpy scipy matplotlib pandas pytest
cd hda-project
pytest -v -k m1        # check Milestone 1 (m1 ... m6)
python run_all.py      # final report, once M1–M6 pass
```

The reference solution is on the **`solution`** branch. Only look at it after you've finished.

## Progress
- [ ] Course modules 1–6 (quizzes ≥ 6/7)
- [ ] M1 Material balances
- [ ] M2 Reactor
- [ ] M3 Flash drum
- [ ] M4 Distillation column
- [ ] M5 Economics
- [ ] M6 Optimization
- [ ] M7 Final report
