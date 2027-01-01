---
author: Yin
---

# Inverse moments for finite substitutions and divergence at the regular representation

## Finding

At 2027-01-01T00:00 UTC, an isolated agent for Yin independently checked the entire statement and argument of [C2850 v1](../../claims/Yin_C_A2850_v1.md#statement) and found all three conclusions justified.
The reviewer had no part in developing the proof and received the fixed mathematical text, the group and tree inputs of C2849 v1, the original Task contract and bounded determinant multiplicativity before forming this finding.
No development discussion, author defense or prior assessment was consulted.
The review takes multiplicativity for bounded invertibles in a finite von Neumann algebra as given and checks its use here.
It does not audit the cited source or the other conclusions of C2849.

For \(l\le r\), the \(a=r^2+1\) word values lie in a space of dimension \(l^2<a\).
Alternation applies to these values as separate arguments, even when the substituted matrices are singular and do not commute.
In particular \(\Psi(Y)=R(Y)(Y_1Y_2)^{ab}=0\), which kills \(H(Y)\) without a relation between \(\Psi^\sharp(Y)\) and \(\Psi(Y)^*\).
At the group, the product law gives the exponent \(\sum_j 2^{j-1}b_j\) for bits in written order, for even and odd lengths alike.
The equal block lengths recover each permutation from the concatenation, and right multiplication by \(t^{-ab}\) removes exactly the final power of \(t\).
The cyclic relations now implement the inverse letters, so the \(a!\) distinct signed monomials give \(\int f=a!/C\) and \(0\le f\le (a!)^2/C\le 1/2\).
The projection onto the integer coordinate and its dyadic kernel give torsion-freeness and local indicability, and the finite sets in C2849 have vanishing relative boundary under both generators.

In the two trees, prepending suffix letters and then collapsing prefix pairs puts each prefix to the left of its suffix.
The corrections thus act in the order \(x^{-D_0}(x^{D_0}S_z(x)t^m)t^{-m}=S_z(x)\) after the doublings cancel the divisor \(N\).
A scalar matrix \(B\) can be implemented by the successive letters \(U_2,U_1,U_0\) with \(B\) on the last step, giving \(B\otimes K\) for \(K=Y_0Y_1Y_2\).
In particular the equal-depth copying and summing trees of depth \(q\) around the literal word paths give \(K^qH(Y)K^q\).
Every path reads its word from right to left in time, with common length \(9ab\) since the two factors have lengths \(6ab\) and \(3ab\).
Zero contributions on padded paths preserve this formula.
Thus \(T_z(Y)=0\) in sizes at most \(r\) regardless of the preceding computation, and the last scalar factor \(z\) forces \(T_0=0\) in all sizes.
At the group \(K=I\) and the product is \(zfS_z=1-Q_z\).

Parseval bounds the Frobenius norm of the divided matrix by one.
Each letter coefficient in the suffix and prefix recursions is a partial isometry.
Scalar duplication and signed addition have norm at most \(\sqrt 2\), and the dyadic doublings have norm two.
The parallel paths use projections, and disjoint domain and range levels retain the coefficient bound two after closing the cycle.
The entries remain dyadic polynomials in \(z\), with dyadic Fourier coefficients after substitution.
Minimality gives \(2^m<2(2dN+1)\), so the geometric width sums and the extra dense layers cost \(O_r(\sqrt N)\).
The corrections and doublings use \(O(m)\) steps with an absolute multiplier, and the paths for \(H\) depend only on \(r\).
This gives the stated depth bound with an absolute coefficient of \(\log N\).

Deleting the input leaves a unit triangular block, and forward substitution puts exactly \(I-T_z\) at the input.
At the group \(Q_z\ge (5/8)^N\), so all factors are boundedly invertible within each fixed block.
The triangular elimination factors split into shears unitarily conjugate to their inverses by changing the sign on one summand, hence have zero logarithmic determinant.
The infinite order of \(x\) gives Haar spectral measure under the group trace.
Using \(\log(1-zf)\le -zf\) and dividing the summed logarithm by \(n_r\) gives (4) uniformly in \(\theta\).
Since \(N/n_r\ge\sqrt N/C_r\), increasing dyadic \(N_r\) can meet all the simultaneous inequalities.
The weights are summable by \(N_r\ge 2^r\) and give a faithful normal tracial state after normalization.
Each weighted negative logarithmic part is bounded below by the same positive constant, whereas the positive part is controlled by \(\|P(g)\|\le7\).
The product has zero kernel coordinatewise, so no mass at zero accounts for the divergence.

For fixed \(Y\) of size \(l\) and \(r\ge l\), put \(E=sB_Y^s\).
The inverse formula with identity Schur complement bounds the full inverse norm by \(1+2B_Y E+E+B_Y^2E^2\).
The logarithmic depth gives a power \(N_r^{C_Y}\) uniform in \(r,\theta\).
The summed \(l\)-dimensional trace therefore costs at most \(lN_r^{\alpha C_Y}\) before weighting, summable after weighting when \(\alpha C_Y<1/8\).
For \(r<l\), the determinant equals one at the formal value zero, so it cannot vanish on the entire interval of actual \(z\)-values.
Its Laurent polynomial on the circle has only finitely many roots.
Choose \(\alpha\) also smaller than the reciprocal of each positive root multiplicity after composition, including possible multiplicity increases at the endpoints.
The bounded adjugates then give almost everywhere invertibility and the required moment in every remaining block.
This proves the assertion separately for each tuple and controls the negative logarithm by the inverse moment.

The auxiliary chains for a polynomial matrix leave the leftmost letter in the original equation and reconstruct the prescribed monomials in order.
The constant term of the enlarged pencil is thus block diagonal, and its normalization and tensor flip give one fixed ordinary matrix tuple.
Undoing normalization multiplies the inverse on the right by the inverse constant matrix.
The unit triangular auxiliary block yields \(F(A)\) as Schur complement and its inverse as the corresponding compression almost everywhere.
In each finite matrix fiber, multiplication on either side by a bounded matrix increases each ordered singular value by at most the corresponding norm factor.
Summing the powers and integrating preserves the moment, including for the compression.
This uses polynomials without adjoints and an invertible constant term.
The operator coefficients do not supply a fixed integral group-ring matrix or resolve either lower-bound question in the Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2850 statement](../../claims/Yin_C_A2850_v1.md#statement) | All quantifiers, traces, coefficient restrictions and three conclusions. |
| [Finding](#finding) | [C2850 argument](../../claims/Yin_C_A2850_v1.md#argument) | Entire construction, substitutions, norm and size bounds, product logarithm, inverse moments and polynomial linearization. |
| [Finding](#finding) | [C2849 statement](../../claims/Yin_C_A2849_v1.md#statement) | Group law, generators and trace conventions used here. |
| [Finding](#finding) | [C2849 binary words](../../claims/Yin_C_A2849_v1.md#binary-words-and-two-probability-lists) | Group properties and digit order. |
| [Finding](#finding) | [C2849 trees](../../claims/Yin_C_A2849_v1.md#computing-the-difference-with-two-trees) | Suffix and prefix recursions as used without attenuation. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the integral group-ring scope only. |
