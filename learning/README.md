# Learning guide to discharging inverted spins without an axis calibration

## Source bridge

[S. D. Bartlett, T. Rudolph and R. W. Spekkens, Reference frames, superselection rules, and quantum information, arXiv v3 (2007)](https://arxiv.org/pdf/quant-ph/0610030v3)

Section III.A.2 and pp. 12–13 separate the rotating spin space from its multiplicity space. Here an input multiplicity label must survive the operation because it already holds entropy. Shifting to a lower spin supplies extra labels for the overlapping windows. The review supplies the representation theory, while the ladder translations and work estimate are derived here.

The first 12 questions connect a single spin to a thermal ensemble. The remaining 18 explain why a small change of total spin makes a reversible near-inversion possible and why some loss remains.

Within each section, the question builds on the preceding entry unless a different dependency is given. The left column identifies the starting point and the right column points to the argument.

## Background

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M01 · start | What fixes a spin's excitation energy? | Align the upper level with the unknown direction n to obtain a unit gap. [Model](../science/result.md) |
| M02 · M01 | How does inversion appear in the density matrix? | Read r as the excess excited population and relate it to the initial energy. [Model](../science/result.md) |
| M03 · M02 | Which pulse would a calibrated observer use? | Rotate about a perpendicular axis to turn the state into a passive Gibbs state. [Model](../science/result.md) |
| M04 · M03 | Why does minimizing energy determine work here? | A fixed spectrum and a driven unitary connect the two quantities in mean. [Model](../science/result.md) |
| M05 · M04 | What does the universal NOT benchmark test? | Compare single-output complement fidelity with the energy of an entire register. [Context](../references/README.md) |
| M06 · M02 | How do rotations act on N qubits? | Separate total spin j from the magnetic coordinate m within each irreducible representation. [Source](https://arxiv.org/pdf/quant-ph/0610030v3) |
| M07 · M06 | Which labels stay fixed under rotation? | Identify multiplicity as the space that does not carry magnetic orientation. [Source](https://arxiv.org/pdf/quant-ph/0610030v3) |
| M08 · M07 | How many such labels occur? | Subtract adjacent magnetization counts to obtain the multiplicity of spin j. [Model](../science/result.md) |
| M09 · M08 | What is the conditional distribution of m? | Normalize the exponential weights separately in each spin sector. [Model](../science/result.md) |
| M10 · M09 | Why are low-spin sectors unlikely? | Use a measurement along n to lower-bound total spin with high probability. [Model](../science/result.md) |
| M11 · M10 | How much weight lies below the top magnetic level? | Bound the expected deficit by the mean of a geometric distribution. [Model](../science/result.md) |
| M12 · M11 | How do these facts constrain a blind controller? | The important inputs have extensive spin, bounded mean deficit and already occupied multiplicity labels. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M13 · M12 | Why reduce j by a constant? | Compute how lowering the spin increases multiplicity while losing bounded polarization. [Model](../science/result.md) |
| M14 · M13 | How can a translation resemble a reflection? | Reverse each window center while keeping its internal order. [Proof](../science/inversion.md) |
| M15 · M14 | Why use a square-root coordinate? | Reduce window width near a pole as ladder amplitudes become more sensitive to position. [Proof](../science/inversion.md) |
| M16 · M15 | How is the norm shared between windows? | Adjacent cosine windows form a partition of squared amplitudes. [Proof](../science/inversion.md) |
| M17 · M16 | What protects the pole? | Check the inward displacement against the largest width allowed by the distance to the edge. [Proof](../science/inversion.md) |
| M18 · M17 | How can window labels be reused? | Same-color translated intervals do not intersect, limiting the memory requirement. [Proof](../science/inversion.md) |
| M19 · M18 | Does this preserve superpositions? | Orthogonal images of the basis define an isometry that extends to a full unitary. [Proof](../science/inversion.md) |
| M20 · M19 | Why alternate signs along a ladder? | The two contributions to a transverse step then subtract. [Proof](../science/inversion.md) |
| M21 · M20 | What bounds the window variation? | Its derivative cost near a pole is compensated by the small ladder coefficient. [Proof](../science/inversion.md) |
| M22 · M21 | How does the longitudinal error scale? | The local translation reverses magnetization up to an error of square-root order. [Proof](../science/inversion.md) |
| M23 · M22 | Which norm tests all orientations at once? | Diagonalize the sum of squared vector errors and compare across spins. [Checks](../verification/README.md) |
| M24 · M23 | How does a square-root spin error give constant work loss? | Expand both Casimirs and divide the resulting bound by the extensive spin. [Proof](../science/inversion.md) |
| M25 · M24 | What happens to the discarded sectors? | Any extension costs at most N energy units there, multiplied by exponentially small mass. [Proof](../science/inversion.md) |
| M26 · M12 | Why average over directions for necessity? | The worst orientation dominates the average, permitting a covariant channel calculation. [Proof](../science/inversion.md) |
| M27 · M26 | How far can a channel reverse mean spin? | Couple an output spin to the largest admissible environmental spin. [Proof](../science/inversion.md) |
| M28 · M27 | What prevents sending all input weight to large output spins? | Unitarity fixes the marginal sector dimensions under uniform input. [Proof](../science/inversion.md) |
| M29 · M28 | How do thermal weights enter the converse? | Verify monotonicity and apply rearrangement to match each spin with itself. [Proof](../science/inversion.md) |
| M30 · M25,M29 | Which loss is unavoidable? | Combine the uniform construction and averaged converse while leaving the sharp additive constant open. [Model](../science/result.md) |

[Overview](../README.md) · [Sources](../references/README.md)
