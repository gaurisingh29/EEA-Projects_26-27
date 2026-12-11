import numpy as np
from pathlib import Path
from week01 import design_matrix, solve_lstsq, fit_bar

path = Path(__file__).parent / "250388_GauriSingh.npz"
data = np.load(path)

x = data["x"]
v = data["v"]
d = data["d"]
L = data["L"]
area = data["area"]
current = data["current"]
noise_std = data["noise_std"]

J = current / area

#generating true voltages
A3 = design_matrix(x, d, L, J, offset=True)
theta3 = solve_lstsq(A3, v)

v_true = A3 @ theta3

#generating random noise
rng = np.random.default_rng(42)

sigma1_values = []

for i in range(500):
    noise = rng.normal(0, noise_std, size=len(x))

    #Generates 25 random noise values, one for each probe

    v_fake = v_true + noise
    result = fit_bar(x, v_fake, d, L, current, area, offset=True)
    sigma1_values.append(result["sigma1"])

#now double the noise
noise_std=2*noise_std
sigma1_val_new=[]
for i in range(500):
    noise = rng.normal(0, noise_std, size=len(x))

    #Generates 25 random noise values, one for each probe

    v_fake = v_true + noise
    result = fit_bar(x, v_fake, d, L, current, area, offset=True)
    sigma1_val_new.append(result["sigma1"])



# Calculate the spread (standard deviation)
spread1 = np.std(sigma1_values)
spread2 = np.std(sigma1_val_new)

print("Spread with original noise:", spread1, "S/m")
print("Spread with double noise:", spread2, "S/m")

ratio = spread2 / spread1
print("Ratio of spreads:", ratio)