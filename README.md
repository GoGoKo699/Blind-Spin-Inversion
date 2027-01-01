# Discharging inverted spins without an axis calibration

**Can one collective pulse reverse a population inversion without knowing which direction defines the excited state?** A fixed unitary loses only a bounded amount of mean work on N spins with polarization above any fixed positive floor. Informed control extracts Nr energy units. The unknown axis costs at least one unit in the large-array limit, up to a vanishing correction.

```math
\inf_U\sup_{\|\mathbf n\|=1}\left[\mathrm{Tr}(H_{\mathbf n}U\rho_{\mathbf n}^{\otimes N}U^\dagger)-N(1-r)/2\right]=\Theta_{r_0}(1).
```

The controller translates overlapping windows of magnetic levels and stores their labels inside the array. One pulse works for all r between a fixed r₀ > 0 and one. Work means the decrease in mean energy. The model allows arbitrary collective unitaries and uses no clean spare spins, bath, or measurement. The optimal additive constant and local circuit cost remain open.

## Read and reproduce

- [Model and available spin sectors](science/result.md)
- [The window construction and the energy lower bound](science/inversion.md)
- [Learning guide and 30 milestones](learning/README.md) · [Related work](references/README.md)

Run `python3 verification/check.py` using Python 3.10 or later with NumPy. The [verification guide](verification/README.md) explains the finite examples and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
