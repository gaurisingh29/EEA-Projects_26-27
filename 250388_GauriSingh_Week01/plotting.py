import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from week01 import design_matrix, solve_normal, solve_lstsq, fit_bar

path = Path(__file__).parent / "250388_GauriSingh.npz"

data = np.load(path)  # Loads the dataset

for key in data.files:
    print(key, ":", data[key])

# Extract the measured data
x = data["x"]
v = data["v"]
d = data["d"]
L = data["L"]
area = data["area"]
current = data["current"]
noise_std = data["noise_std"]

# Fit without voltage offset
result = fit_bar(x, v, d, L, current, area, offset=False)

print(result)

J = current / area

A = design_matrix(x, d, L, J, offset=False)

theta = solve_lstsq(A, v)

# Calculate predicted voltage
v_predicted = A @ theta

# Calculate voltage error and convert to millivolts
v_error = v - v_predicted
v_error_mV = v_error * 1000

# Plot voltage error against probe position
plt.figure()

plt.scatter(x, v_error_mV)

plt.axvline(d, color="red", linestyle="--", label="Interface")
plt.axhline(0, color="black", linestyle=":")

plt.xlabel("Probe position x (m)")
plt.ylabel("Measured - Predicted Voltage (mV)")
plt.title("Voltage error without voltage offset")
plt.legend()

# Save the plot
folder = Path(__file__).parent / "figures"
folder.mkdir(exist_ok=True)

plt.savefig(folder / "residuals_2param.png", dpi=300)
print("Minimum voltage error:", np.min(v_error_mV), "mV")
print("Maximum voltage error:", np.max(v_error_mV), "mV")
print("Noise standard deviation:", noise_std * 1000, "mV")

ratio = np.max(np.abs(v_error)) / noise_std
print("Maximum error to noise ratio:", ratio)

# C3: Fit with voltage offset
result3 = fit_bar(x, v, d, L, current, area, offset=True)

print("Three parameter fit:", result3)

A3 = design_matrix(x, d, L, J, offset=True)
theta3 = solve_lstsq(A3, v)

v_predicted3 = A3 @ theta3

v_error3 = v - v_predicted3
v_error3_mV = v_error3 * 1000

# Calculate RMS
rms = np.sqrt(np.mean(v_error3**2))

print("RMS in V:", rms)
print("RMS in mV:", rms * 1000)

# Plot
plt.figure()
plt.scatter(x, v_error3_mV)

plt.axvline(d, color="red", linestyle="--", label="Interface")
plt.axhline(0, color="black", linestyle=":")

plt.xlabel("Probe position x (m)")
plt.ylabel("Measured - Predicted Voltage (mV)")
plt.title("Voltage error with voltage offset")
plt.legend()

plt.savefig(folder / "residuals_3param.png", dpi=300)
plt.show()

#calculating electric field:
E1 = J / result3["sigma1"]
E2 = J / result3["sigma2"]

print("E1:", E1, "V/m")
print("E2:", E2, "V/m")

rms2 = np.sqrt(np.mean(v_error**2))

print("RMS without offset:", rms2 * 1000, "mV")
print("RMS with offset:", rms * 1000, "mV")
print("Noise std:", noise_std * 1000, "mV")

print("Minimum error with offset:", np.min(v_error3_mV))
print("Maximum error with offset:", np.max(v_error3_mV))

from sklearn.linear_model import LinearRegression

A2 = design_matrix(x, d, L, J, offset=False)

model = LinearRegression()
model.fit(A2, v)

sigma1_sklearn = 1 / model.coef_[0]
sigma2_sklearn = 1 / model.coef_[1]

print("Sklearn sigma1:", sigma1_sklearn)
print("Sklearn sigma2:", sigma2_sklearn)
print("Sklearn offset:", model.intercept_)