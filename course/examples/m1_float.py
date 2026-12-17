import math

x = 350 - 273.15
print(x)                       # 76.85000000000002
print(x == 76.85)              # False  -> never use == on floats
print(math.isclose(x, 76.85))  # True   -> compare with tolerance
