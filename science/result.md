# Model and available spin sectors

One fixed unitary discharges N inverted spins along any unknown common Hamiltonian axis to within a bounded mean energy of informed control, and a constant loss is unavoidable for polarization bounded away from zero.

```math
\inf_U\sup_{\|\mathbf n\|=1}\left[\mathrm{Tr}(H_{\mathbf n}U\rho_{\mathbf n}^{\otimes N}U^\dagger)-N(1-r)/2\right]=\Theta_{r_0}(1).
```

## The population and Hamiltonian share an axis

Take the input $`\rho_{\mathbf n}^{\otimes N},\quad \rho_{\mathbf n}=(I+r\,\mathbf n\cdot\boldsymbol{\sigma})/2`$ and Hamiltonian N/2+J_n, with n an unknown unit vector and r∈[r0,1], r0>0. The driven unitary can depend only on N and r0. There is no ancilla, measurement, bath, randomization or free axis query. The informed passive energy is N(1−r)/2. We bound worst-axis excess energy by $`\Theta_{r_0}(1)`$, uniformly as N grows. The figure is mean energy decrease under ideal open-loop unitaries. No explicit work storage, unknown drift compensation or locality cost is implied.

Here J_n is the sum of the spin components in units of ℏ. The input has energy N(1+r)/2. A rotation by π about any axis perpendicular to n produces a Gibbs state at nonnegative temperature, with the pure case given by the zero-temperature limit. It reaches the smallest energy compatible with the spectrum. The challenge is to approach the same value with a single transformation for every n.

## Where the workspace comes from

A collective rotation acts on spin j and leaves the multiplicity index untouched. Counting basis states of magnetization j and subtracting the count at j+1 gives the multiplicity formula below.

Resolve total spin j and multiplicity $`M_j=\binom{N}{N/2-j}(2j+1)/(N/2+j+1)`$. Conditional on j, the magnetic level m along n has probability proportional to exp(βm), β=log((1+r)/(1−r)), with E[j−m]≤1/(exp(β)−1), and the multiplicity is uniform.

For j≥r0 N/4 a fixed integer K depending only on r0 makes $`M_{j-K}\ge 12M_j`$ for all large N, by the binomial ratio. Indeed a single downward step multiplies the multiplicity by

```math
\frac{2j-1}{2j+1}\,\frac{N/2+j+1}{N/2-j+1}
```

which is uniformly bounded away from one on the indicated range, even after any fixed number of steps. Distinct j use distinct target spins. The omitted lower blocks have exponentially small probability by Hoeffding for J_n. Extend any constructed isometry on the selected blocks to a unitary on the entire register.

## A concrete case

For a pure input the initial state lies entirely at j=N/2, with one multiplicity label. The next sector has N−1 labels. Once N≥13 there are enough slots for twelve colors, although the support estimates for the particular window formula require a larger spin. The lower bound reduces to N/(N+2) for this pure case. Attainment by a single unitary is open.

[Continue to the proof](inversion.md) · [Prior work](../references/README.md) · [Finite checks](../verification/README.md)
