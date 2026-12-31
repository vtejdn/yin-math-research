---
author: Yin
---

# Independent review of logarithmic cutoffs and inverse columns

## Finding

At 2026-12-31T17:29 UTC an isolated agent working for Yin independently checked the full [statement](../../claims/Yin_C_A2781_v1.md#statement) and [argument](../../claims/Yin_C_A2781_v1.md#argument) of C2781 v1.
The reviewer had no part in developing the proof and received only the mathematical texts of C2781 and C2779, the statement of C1311 and the A0006 v2 contract, without assessments, prior reviews or development discussion.
The argument establishes (1)–(4) and the stated infinite-cutoff consequences with the specified inputs.

### Resolvents and normalization

For \(A=P^{-1/2}RP^{-1/2}\), the square of the modulus of \(R^{1/2}P^{-1/2}\) is \(A\) in the affiliated algebra.
The replacement \(A'\) is bounded above and bounded away from zero, although the congruence \(R'\) can be unbounded.
Both \(R'\) and \(P\) are positive affiliated units.
The factor \(A-A'=(A-I)e\) bounds the rank of \(R-R'\) by \(\mathrm t(e)\), since neither left nor right multiplication increases rank.
For \(d=e^s\), the difference of the two functions of \(R,R'\) equals \(d(R+dI)^{-1}(R-R')(R'+dI)^{-1}\) with closed operations.
Its operator norm is at most one by order, so its squared \(L^2\)-norm is at most \(\mathrm t(e)\).
The length \(8T\) and the factor two from splitting give \(16T\mathrm t(e)\).
The retained part costs at most \(8\mathrm t((I-e)z(A))\) by [C2779 (6)](../../claims/Yin_C_A2779_v1.md#comparing-two-resolvents), which includes unbounded inputs by the common spectral compression of \(P+R'\) and convergence of the bounded resolvents.
These two contributions give (5) even with infinite original logarithmic integral.

The [normalization](../../claims/Yin_C_A2779_v1.md#conditional-normalization-and-integration-on-a-half-line) gives zero initial excess for \(Q\) and \(Q^{-1}\).
The differential inequality there involves bounded functions with uniformly bounded first and second derivatives in \(s\).
Integrating its nonnegative kernel over a shorter interval preserves the bound \(\pi\).
The inverse contributes the negative half of the variance since \(f(e^{-s}Q^{-1})=I-u_{-s}\).
The combined scalar integral uses \((1+bx)(1+b/x)=(1-b)^2+4be^{2z}\).
For \(a=\operatorname{sech}^2(2T)\) the derivative of \(-\log(a+(1-a)e^{-2z})\) is positive and decreasing.
At \(z=T\) the function is at least \(2T-\log(1+4e^{-2T})\ge T\) for \(T\ge1\), so the chord from zero and monotonicity give the claimed lower bound.
The polar factors of the common congruence are unitaries because the factors are affiliated units.
Thus the spectral gap, applied only to bounded \(u_s\), and (5) give the constant \(16\pi/\lambda\) without a change of cutoff.

### Products and additive displacements

Integrating the two [product tail estimates](../../claims/Yin_C_A2779_v1.md#products-and-changes-of-coordinates) up to \(\operatorname{arcosh}(e^T)\) charges each input at log singular value \(u\) at most \(4\min(\log\cosh u,T)\).
The two factors through \(D\) have equal cost by inversion and \(cD=D\).
The [triangular involution](../../claims/Yin_C_A2779_v1.md#upper-triangular-matrices) likewise inserts only a unitary between those factors in the amplified calculation.
In particular \(D_{11}\) there has zero kernel by positivity and injectivity of the amplified \(D\).
The resulting \(Z_v=(2v)^{-1}D_{11}^{-1}D_{12}\) is fixed before \(T,c\) are chosen.
The reciprocal singular values \(\sqrt{1+z^2}\pm z\) each cost half of \(\log(1+z^2)\) before clipping.
Summing the two clipped costs gives cap \(2T\) and the product estimate contributes a factor eight, hence \(128\pi/\lambda\).
The gap amplifies with the same constant by summing the entrywise squares.

At \(T=1\) the scalar comparison at \(x/b\) costs a further factor four, yielding \(512\pi/\lambda\) for \(\min(x,b)\).
The slope drops of the interpolants include the last drop to zero.
On refining the grid every old node is retained, and beyond the old endpoint the new interpolant dominates the old constant.
Hence the approximants increase pointwise even for a jump at zero, and nonnegative integration gives (2).

### Minimal failures and scope

With the summed group trace, integrating the strict singular tails from \(0\) to \(T\) gives exactly \(J_T\), including zero contribution on the kernel.
For the column corner, \(x-pZ_1q=p(x-Z_1)q\) and \(p,q\in N\).
Compression contracts singular tails, and (3) places this single subtraction in the scope of [C1311 (2)](../../claims/Yin_C_A1311_v1.md#rows-and-columns-of-the-inverse) for every \(T\).
The scalar upper error is at most \((n+1)\log 2\) per generator.
For the reverse inequality the shift by \(\log 2\) adds at most \(2(n+1)\log 2\) per generator, and column restriction contracts the positive singular tails of \(B^\dagger\).
The inclusion of the subgroup preserves the trace.
For rows the ambient size is \(m+1\), the restriction is on the left and the subtraction uses \(U_{\mathcal N(H)}d_j\).
Below height one all costs are bounded by the respective matrix sizes.
Thus the constants depend only on the stated bounds, allowing the choices to vary with the cutoff.

For group automorphisms the orbit of \(g h^{-1}\) lies in the product of the orbit of \(g\) with the inverse of the orbit of \(h\), so the finite-orbit elements form a subgroup \(H\).
Finite orbit sums span a dense subspace of the invariant vectors, and the subgroup expectation retains exactly the Fourier coefficients in \(H\).
This gives the required fixed-algebra inclusion, also for affiliated operators by spectral projections and polar decomposition.
An infinite orbit meeting \(G\) supplies the missing coset condition.
For each fixed admissible choice one may let \(T\) increase to infinity in (4).
Finiteness of the family forces an infinite generator cost in the individual case, while the uniform constants force divergence of the sums along the sequence without requiring any single infinite term.

The direct input locators and their hypotheses match these uses.
The review takes the normalization from C2779 and the minimal-failure theorem of C1311 as inputs and does not certify their earlier dependencies or external source history.
The comparison presupposes a minimal failure and an admissible action.
It settles neither lower-bound question of the [contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2781 statement](../../claims/Yin_C_A2781_v1.md#statement) | All hypotheses, cutoffs, constants, quantifiers and conclusions. |
| [Finding](#finding) | [C2781 argument](../../claims/Yin_C_A2781_v1.md#argument) | Whole proof including unbounded inputs, both corners and the group action. |
| [Finding](#finding) | [C2779 statement](../../claims/Yin_C_A2779_v1.md#statement) | Fixed normalization and additive construction used by C2781. |
| [Finding](#finding) | [C2779 argument](../../claims/Yin_C_A2779_v1.md#argument) | Resolvent, integration, product and triangular calculations used at finite height. |
| [Finding](#finding) | [C1311 statement](../../claims/Yin_C_A1311_v1.md#statement) | Minimal failures, coset subtractions and uniformity as stated inputs. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction between individual and uniform questions only. |
