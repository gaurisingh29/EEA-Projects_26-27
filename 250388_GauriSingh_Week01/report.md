A1. Why is the current density J the same in both layers? (Two or three lines, using ∇ · J = 0.)
Because in steady state, there is no accumulation of charges. And since the area is same, the current density should also be the same(i has to be constant for steady state, and area is constant, so i/area is constant)

A2. At the interface x = d, which of φ, E and J is continuous, and which jumps? Write E2/E1 in terms of σ1 and σ2
As the area is constant, so J is constant (continuous). Now J=σ1.E by Ohm's Law, and J is constant on both sides so E_2/E_1=σ_1/σ_2. So clearly, E jumps depending on σ. Now potential φ is: The potential on either side is:
The potential in the two layers is given by:

$$
\varphi_1(x) = J\rho_1(d-x) + J\rho_2(L-d)
$$

$$
\varphi_2(x) = J\rho_2(L-x)
$$

At the interface (x = d), substituting into both equations gives:

$$
\varphi_1(d) = J\rho_2(L-d)
$$

$$
\varphi_2(d) = J\rho_2(L-d)
$$

Since both potentials are equal at x = d, the potential is
continuous across the interface. Only its slope changes
due to the change in conductivity.


```python
#practicing the functions to be used in the code
import numpy as np
x=np.array([0,1,2,3,4])
print(2*x) 
print (3-x)

d=2
print (np.maximum(d-x,0))
print(np.ones(5))
print(np.ones(len(x)))


a=np.array([1,2,35,5])
b=np.array([1,2,3,4])
c=np.ones(len(b))
A=np.column_stack((a,b,c)) #inner braces make it a tuple
print(A)
print("the arrays are printed vertically")
print (A.shape)
#attaching the output below:
```
```text
[0 2 4 6 8]
[ 3  2  1  0 -1]
[2 1 0 0 0]
[1. 1. 1. 1. 1.]
[1. 1. 1. 1. 1.]
[[ 1.  1.  1.]
 [ 2.  2.  1.]
 [35.  3.  1.]
 [ 5.  4.  1.]]
(4, 3)
```
```python
#More practice for matrix transpose and multiplication 
A=np.array([[1,3],[4,23], [5,10]])
print(A)
print(A.T)
print (A.T@A) #matrix multiply
```
```python
#For running the code i made a main function:
from pathlib import Path
if __name__ == "__main__":
    path = Path(__file__).parent / "250388_GauriSingh.npz"

    data = np.load(path) #Loads the dataset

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

    # Call the function using loaded data
    result=fit_bar(x,v, d, L, current, area)
    print("Conductivity 1:", result["sigma1"])
    print("Conductivity 2:", result["sigma2"])
    print("Voltage offset:", result["v0"])
```
```text
x : [0.00772624 0.00850181 0.01058377 0.01592946 0.02015784 0.02689859
 0.02981656 0.03061308 0.03495712 0.03571079 0.04246404 0.04419873
 0.04883274 0.05292402 0.05457702 0.05879019 0.06073833 0.06369144
 0.06374967 0.06521795 0.06894694 0.07177863 0.09075688 0.09182694
 0.09418327]
v : [5.22757884 5.2195574  5.19135493 5.13615324 5.0793787  5.01738095
 4.98612852 4.9828188  4.93482373 4.87581898 4.35165296 4.22174046
 3.87493967 3.56231015 3.41939249 3.09499805 2.94633379 2.73469602
 2.71928595 2.61123834 2.31513598 2.10970138 0.64179478 0.57023457
 0.37944858]
d : 0.035
L : 0.1
area : 0.0001
current : 0.002
noise_std : 0.005
Conductivity 1: 1.857874484108198
Conductivity 2: 0.2602499410920341
Voltage offset: -0.06461158443946013

```

C1:
Graph Explanation:
This is a residual plot (voltage error plot) for the two-parameter model, where we assumed \(v_0=0\).
- X-axis: Position of the voltage probe along the bar, in metres.
- Y-axis: Difference between measured and predicted voltage, in millivolts.
- Red dashed line: Interface between the two materials at \(d=0.035\) m.
- Black dotted line: Zero error, where the prediction perfectly matches the measurement.
- Blue dots: Individual voltage measurement errors at the 25 probe positions.

C2:
The residuals show a systematic pattern rather than random noise. They increase to approximately +24 mV near the interface at x = 0.035 m and then decrease to approximately −60 mV towards the end of the bar(x=0.094m). The largest absolute residual is around 12 times the given noise standard deviation (noise_std) of 5 mV. Therefore, measurement noise alone cannot explain the observed errors, suggesting that the two-parameter model is incomplete.


C3:
The systematic pattern in the residuals of the two-parameter model suggests that a constant voltage bias may be missing from the model. Therefore, the data was refitted with offset=True, introducing an additional unknown parameter v₀.

The estimated parameters are:

Parameter

Value

σ₁

1.857874 S/m

σ₂

0.260250 S/m

v₀

−0.064612 V

Residual RMS

5.429016 mV



After including the voltage offset, the residuals are scattered around zero. The residual range decreases (from −59.9 to +23.8 mV) in the two-parameter model to (−10.983 to +9.171 mV) in the three-parameter model.

The residual RMS decreases from 23.6 mV to 5.4 mV which is close to the given noise standard deviation of 5 mV.

Therefore, I trust the three-parameter model more because it accounts for the systematic voltage bias, and the remaining errors are also consistent with random measurement noise.

The second material has a higher electric field because its conductivity is lower, while the current density remains constant throughout the bar.

C4. Comparison with scikit-learn

Scikit-learn's LinearRegression() was fitted using the design matrix constructed with offset=False.

The resulting parameters were:

Parameter

Value

σ₁

1.857874 S/m

σ₂

0.260250 S/m

Intercept

−0.064612 V

These values agree with the three-parameter fit because the default setting of LinearRegression() is fit_intercept=True. Therefore, even though the supplied design matrix contains only two columns, scikit-learn automatically estimates a constant intercept. This intercept is equivalent to the voltage offset v₀ in our three-parameter model.
The current density is J = I/A = 20 A/m².

Using the conductivities from the three-parameter fit:

E₁ = J/σ₁ = 10.764990 V/m

E₂ = J/σ₂ = 76.849201 V/m


Part D

## Part D: Predict, then check

### Prediction

I predicted that doubling the probe noise would approximately
double the spread of the estimated conductivity σ₁.

### Simulation

I used the three-parameter offset fit as the true model and
generated 500 fake datasets by adding random noise to the
predicted voltages. I repeated the process with twice the
original noise.

For each dataset, I estimated σ₁ using least squares and
calculated the standard deviation of the 500 estimates.

### Results

| Quantity | Original noise | Doubled noise |
|---|---:|---:|
| Noise standard deviation (V) | 0.005 | 0.010 |
| Conductivity spread (S/m) | 0.02314647 | 0.04617853 |

The ratio of the two spreads is:

$$
\frac{0.04617853}{0.02314647} = 1.995057
$$

### Conclusion

The conductivity spread increased by a factor of 1.995,
which is very close to my predicted factor of 2.

The small difference may be due to the finite number of
random simulations and the nonlinear relationship between
conductivity and resistivity.

I learned that doubling the measurement noise does not
double the conductivity itself, but approximately doubles
the uncertainty in its estimated value.