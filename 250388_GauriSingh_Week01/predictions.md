# Part D: Predict, then check

## Question

If the probe noise doubled, how would the spread of your estimate
of σ₁ change? Give a definite answer (for example “it would halve”
or “it would grow by a factor of . . . ”) and one or two lines
of reasoning.

## Ans.
The spread of conductivity also doubles (approximately)

We calculate conductivity from:

$$
A\theta \approx v,\qquad \sigma_1=\frac{1}{\theta[0]}
$$

, when we double the probe noise:

- **$A$ remains unchanged** because the probe positions and bar
  properties are fixed.
- **$v$ becomes noisier** because the measured voltages fluctuate more.
- **$\theta$ becomes more uncertain** because it is calculated from $v$.
- Consequently, the estimated **$\sigma_1$ fluctuates more**.

If the probe noise doubles, the measured voltages will fluctuate
more. Since the least-squares estimate of resistivity depends
linearly on voltage

$$
\theta=(A^TA)^{-1}A^Tv
$$

#### Mathematical reasoning

Differentiating conductivity with respect to resistivity:

$$
\frac{d\sigma}{d\rho} = -\frac{1}{\rho^2}
$$

For small fluctuations,

$$
|\Delta\sigma| \approx \frac{1}{\rho^2}|\Delta\rho|
$$

Since the underlying resistivity remains fixed, the factor
$1/\rho^2$ is approximately constant.

Therefore, doubling $|\Delta\rho|$ approximately doubles
$|\Delta\sigma|$.


Hence, if the probe noise doubles, the spread of the estimated
conductivity will approximately double.