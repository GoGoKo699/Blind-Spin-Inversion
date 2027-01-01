# The window construction and the energy lower bound

## Overlapping magnetic windows

Write q=j−K. For magnetic indices m along the laboratory z axis define $`u(m)=\mathrm{sgn}(m)(\sqrt j-\sqrt{j-|m|})`$. Use windows $`w_a(m)=\cos(\pi(u(m)-a)/2)`$ for |u(m)−a|≤1 and zero elsewhere, indexed by integers a. Squares sum to one. Choose s=1 for a≥0, −1 otherwise, $`c=s(j-\max(0,\sqrt j-|a|)^2)`$, and $`h_a=\mathrm{round}(-2c)+s(K+4)`$. Write b for the original multiplicity index, and map each basis state by

```math
V|j,m,b\rangle=(-1)^{j+m}\sum_a w_a(m)\,|q,m+h_a,(b,s,a\bmod 6)\rangle.
```

No additional register is needed.

## Isometry at the poles

If w_a(m)≠0 then |m−c|≤2√(j−|c|)+1, by integrating the inverse coordinate (including across the origin). Writing d=j−|c|, s(m+h_a)≥−j+d−2√d−1.5+K+4≥−q, and the opposite endpoint is respected for large j. Same-color nonempty windows have centers at least 5(√d_1+√d_2) apart by the square difference, since clipping each square-root coordinate can reduce spacing by at most one. Their translated supports are disjoint since √d_1+√d_2≥5. This proves isometry including orthogonality of distinct inputs. Signs avoid overlap between opposite hemispheres.

## Cancellation of transverse spin

For each component α the operator $`D_\alpha=J_\alpha^\prime V+VJ_\alpha`$ has norm O_K(√j), where primes act in spin q. For z this follows from |2m+h_a|≤O_K(√j).

For raising and lowering there are at most constantly many entries per column and row, by support separation and lattice translation. The two terms for raising have opposite phase and involve $`w_a(m)A_q(m+h_a)-w_a(m+1)A_j(m)`$, $`A_l(x)=\sqrt{(l-x)(l+x+1)}`$, extended by zero at a missing boundary.

Put D=j−|m|. The window difference is O(1/√(1+D)) while A_j=O(√(j(1+D))). On the support of w_a(m), |m+h_a+m|=O_K(√(1+D)), so the difference of squared ladder coefficients is O_K(j√(1+D)). For D≥1 divide by A_j≥√(jD), and for D=0 use the squared bound directly. The lowering proof exchanges the endpoints. These entry bounds imply the norm bound by row and column sums.

## From angular error to work

For a J_n eigenvector ψ with eigenvalue j−t, the sum over α of ‖(J'_α+j n_α)Vψ‖² is O_K(j(1+t)). Use D_α and the input sum j(j+1)−2j(j−t)+j²=j+2jt. Expanding the output sum as q(q+1)−j²+2j⟨J'_n+j⟩ proves the claimed excess after averaging over t and adding the exponentially rare sector cost bounded by N.

Specifically, the excess on this input vector relative to its informed reversal is ⟨J′_n+j⟩−t. Its thermal average stays bounded. Different magnetic inputs are mixed incoherently in each sector, so there are no interference terms to bound.

## A loss that no unitary avoids

Average directions using the rotation-invariant measure. Twirling here averages a proposed unitary only for a lower bound. The constructed discharge needs no random choice.

Given j and output spin l, Haar twirling the channel from a maximally mixed input multiplicity gives trace proportional to identity, so divide by its transition probability P(l|j) when nonzero. The induced covariant channel acts on vector expectations by a scalar because the vector representation occurs only once in the operator space of a positive input spin. For j positive, the scalar follows by coupling the output to an environment. A covariant channel has an intertwining Stinespring isometry. Resolve the environment into spins k and multiplicities. Each allowed copy of j in the product of l and k is unique, and tracing the environment removes cross terms. On that copy, dot the output angular momentum with the total angular momentum. Expanding the squared difference gives the scalar

```math
\frac{j(j+1)+l(l+1)-k(k+1)}{2j(j+1)}\ge -\frac{l}{j+1}.
```

The minimum occurs at k=l+j, so the same bound holds for the convex combination. For j=0 the expectation vanishes.

Unitarity preserves the reference weights d_j=(2j+1)M_j under P. Let μ_j=E[m|j], Z_j=Σ exp(βm), p_j=M_j Z_j / Σ M_i Z_i. Then p_j μ_j/[(j+1)d_j] is increasing. Up to normalization it equals Z'_j/[(j+1)(2j+1)], and when j increases by one, Z' gains 2(j+1)sinh(β(j+1)). Its relative gain is at least 6(j+1)/[j(2j+1)] by monotonicity of sinh(βx)/x and summing squares, exceeding the denominator's gain. The j=0 case is direct.

Rearrangement for a coupling with identical d marginals maximizes $`\mathbb E[p_j\mu_j l/((j+1)d_j)]`$ at l=j. Consequently the mean excess is at least $`\sum_j p_j\mu_j/(j+1)=1-O_{r_0}(1/N)`$. Take β→∞ for pure inputs. The worst axis is at least the mean.

[Model and claim](result.md) · [Related work](../references/README.md) · [Reproduction guide](../verification/README.md)
