---
author: Yin
---

# Independent review of the positive singular mass forced by a pencil rank drop

## Finding

On 2026-12-30T00:50 UTC an isolated agent who had no part in developing the proof checked [C2496 v1 through its initial decision](../../claims/Yin_C_A2496_v1.md#decision-initial) at Git blob `49978ae136dbf1241a00a96fa4fb7bdd7c75383c`.
The reviewer read the proposed statement and proof first, then the relevant [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the fixed inputs below, without proposer discussion or prior findings on the proposal.
The full argument establishes (1)–(4) and the stated consequences.

For \(F=Y+tX\), backward substitution gives \(Xv_1=F\sum_{i=1}^j t^{-i}v_i\).
On \(X^{-1}(\overline{\operatorname{ran} F})\), the kernel of \(X\) still has dimension \(n-a\) and its image has dimension at most \(\alpha\).
Once all earlier coordinates vanish, the next one contributes at most \(n-a\) dimensions.
The closures of the last coordinate images decrease with chain length, so the final increment \(\nu_j-\nu_{j-1}\) is at most the average \(\nu_j/j\).
These restrictions use polar decomposition with the summed traces on the two spaces, valid also for \(m\ne n\).

The last coordinate recovers the adjoined parameter \(v\) by division by \(t^{j-1}\), giving a bounded inverse on the sum for each fixed \(t\ne0\).
The output depends only on that coordinate, so no inverse norm enters the spectral cutoff.
Projection onto the spectral interval \([0,|t|\|X\|]\) is injective on the sum since every nonzero vector in the complementary spectral space violates the norm bound.
Subtracting the full kernel leaves at least \(n-\alpha-(\nu_j-\nu_{j-1})\) positive mass, also when \(j=1\).
The quadratic bound on \(L_j^*L_j\) in the proof contributes the scalar logarithm on exactly \(jn\) input coordinates.
The negative logarithmic integral gives the stated saving below cutoff one, including when \(\mathcal P=-\infty\).

For the block of size \(j+1\), \(Y^j\) kills the first \(j\) coordinates and has rank one even at \(t=0\), where \(S_{j+1}^j\ne0\).
Thus no positive singular value of this pencil block tends to zero.
For small nonzero \(t\), the three blocks contribute respectively \((j+1,j,0),(1,0,1),(1,1,0)\) to the triple of input size of \(X\), rank of \(F\), and positive mass of \(L_j\) through \(|t|\).
In the middle case \(L_j=S_j-tI_j\) is invertible with \(j-1\) singular values tending to one.
The proposed multiplicities give exactly \((a,\alpha,\eta_j)\) after common scaling, including \(\alpha=0\) and the threshold \(a-\alpha=\alpha/j\).

The transformed moments factor across the tensor legs even when the second tuple lacks a uniform norm bound.
C1077 and C1074 therefore apply to the fixed polynomial matrix in both lists of entries, with the square root carrying the measures of \(L_j^*L_j\) to those of \(|L_j|\).
For fixed \(u>0\), weak convergence bounds the upper limit of the masses of \([0,u]\) by its limiting mass.
Only after that step does \(u\) decrease to zero, giving \(\nu(L_j(y))\ge\limsup_l\nu(L_j(y_l))+\eta_j\) at common width \(jn\).
Some fixed \(j\) has \(\eta_j>0\) since \(a>\alpha\), ruling out convergence of all mixed ranks to the corresponding ranks at the limiting law.
For each such \(j\) the bounded coefficients \(S_j\otimes X,I_j\otimes A_i\) give the same C883 maximum at every index.
A bounded limit strictly exceeds this maximum in nullity, forcing the vacuum pairing for this pencil and excluding the three free laws, whose ranks can be computed in their generated algebras.

In (4) the uniform gap in (2) means an unnormalized rank at most \(\alpha N_l\) for \(X\otimes I_{N_l}+q_lY_l\).
The fixed labels and signed addition model of C2493 give an unnormalized volume \(o(N_l\log q_l)\) under either small cost hypothesis.
After division by \(N_l\), the positive term in (1) is \(o(\log q_l)\) for fixed \(j\), while \(\log^+(q_l/\|X\|)=\log q_l+O(1)\).
The integral blocks involve no division by \(q_l\).
At linear cost the coefficient volume comparison bounds every normalized logarithmic volume, giving uniform tails \(O(1/\log(1+R^2))\) and subsequential compactness for the finite list.

The cited claims and their arguments supply the required inputs at the scopes below.
The reviewer checked the source conventions for the free examples and affiliated operations against the cited source records and the volume comparisons against the one-site and gate estimates in [C2488](../../claims/Yin_C_A2488_v1.md#decision-reviewed-factor-cost).
No unresolved source issue was found in these uses.
The review accepts the underlying foundational results without a fresh audit of their original proofs.
It gives no existence result for cheap residuals or fixed-size divergence and does not settle A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2496_v1.md#statement) | Rectangular mass and determinant estimates, rational sharpness, rank gaps, cycles, free exclusions and both residual cost regimes. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2496_v1.md#argument) | All chain and spectral estimates, block multiplicities, limiting arguments and trace normalizations. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Common lower nullity bound, trace-class cycle with nonzero vacuum pairing and all three free examples. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Weak convergence of the full spectral measures of the squared absolute values for a fixed rectangular polynomial matrix. |
| [Finding](#finding) | [C1077](../../claims/Yin_C_A1077_v1.md#decision-reviewed-bounded-transforms) | Joint transformed moments, affiliated laws and compactness under uniform marginal tightness. |
| [Finding](#finding) | [C2493](../../claims/Yin_C_A2493_v1.md#decision-reviewed-residual-growth) | Both volume bounds on fixed group labels with the specified free operations and signed binary additions. |
