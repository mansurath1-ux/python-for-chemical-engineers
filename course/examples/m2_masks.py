import numpy as np

# Hourly reactor temperatures (°C) from a plant log
T = np.array([348, 352, 361, 375, 369, 355, 349, 380, 358])
limit = 365

hot = T > limit                 # boolean mask
print(hot)
print("Readings over limit:", T[hot])
print("How many:", hot.sum())
print("First exceedance at hour", np.argmax(hot))
print("Middle readings:", T[2:-2])
