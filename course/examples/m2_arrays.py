import numpy as np

T_C = np.array([25, 50, 75, 100])
T_K = T_C + 273.15            # math on the whole array: no loop!
print(T_K)

P, R = 101325, 8.314
V_molar = R * T_K / P * 1000  # L/mol, ideal gas
print(V_molar.round(2))

print(T_K.mean(), T_K.max(), T_K.argmax())
print(np.linspace(0, 1, 5))   # 5 points, ends included
print(np.arange(0, 1, 0.25))  # step 0.25, end excluded
