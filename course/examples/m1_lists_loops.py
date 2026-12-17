# Average molecular weight of air
species = ["N2", "O2", "Ar"]
y  = [0.78, 0.21, 0.01]        # mole fractions
MW = [28.01, 32.00, 39.95]     # g/mol

print(species[0], species[-1])  # first and last

MW_avg = 0.0
for i in range(len(species)):
    MW_avg += y[i] * MW[i]
print(f"Air MW = {MW_avg:.2f} g/mol")

# The 'Pythonic' way: zip pairs items up
MW_avg = sum(yi * Mi for yi, Mi in zip(y, MW))
print(f"Air MW = {MW_avg:.2f} g/mol")
