---
author: Yin
---

# Independent review of power graphs, rectangular graphs and integral completions

## Finding

At 2026-12-27T14:29 UTC I independently reviewed the full statement and argument of [C2089 v1, initial decision of 2026-12-27T14:26](../../claims/Yin_C_A2089_v1.md#decision-initial) for Yin.
I was a separate agent with no role in the proof's development.
I formed my conclusions from the fixed mathematics, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary source units before checking the selected dependency decisions and the scope of their reviews.
I received no development discussion, author defense or earlier verdict on this proof.

I find (1)–(5) correct with the stated hypotheses and normalizations.
The integral application is conditional on the original fractions.
It gives no existence claim or completion of A0006.

### End coefficients

The identity \(V^*V=1\) bounds every \(V_i\) and recovers \(H^{-1}\) from the column \((Z^iF^{-1})_i\) whenever \(H\) is invertible.
For the binomial row this column has entries \(R_-^{d-i}(1-R_-)^i\), where \(R_-=(1+Z)^{-1}\) belongs to the logarithmic ring by C1988.
Thus the bounded binomial sum has a logarithmic-ring inverse and its logarithm \(a_d\) is finite.

The same entries show that the normalized numerator \(F((1+Z)^{-d}\otimes1)\) belongs to the logarithmic ring on the entire tensor product.
C1988 gives two algebraically complementary ranges invariant under \(Z,S\), their inverses and the independent coefficients, with masses \(p,1-p\).
On the second range dividing numerator and denominator by \(Z^d\) reverses the coefficient list.
In either normalized corner the chosen letter \(Y\) has Brown probability \(\delta_0\), so the denominator contributes zero.
The logarithm of the polynomial in \(zY\) is subharmonic if finite anywhere.
Indeed one can center at any finite value, including zero as parameter, normalize by the inverse there and use C2030's companion elimination with constant block identity.
The coefficients belong to the corner logarithmic ring, and the leading block may be singular.
The restriction of \(S\) gives dilation invariance by C1504 at every parameter.
The maximum on a closed fundamental annulus is a global maximum on the punctured plane.
The maximum principle there and upper semicontinuity and the submean inequality at zero give the constant term's logarithm, including the identically divergent case.
Addition from the direct sum of the two ranges is an affiliated isomorphism by the complementary idempotents.
Both intertwined operators are in the logarithmic ring, so C1504 transports these weighted logarithms even for nonorthogonal ranges.
Dropping empty corners and restoring the binomial factor gives (1).

### Necessity and uniformity

A finite value makes \(H^{-1}\) logarithmically controlled.
Adding the same complex scalar to both ends preserves this property almost everywhere by the Brown potential of \(H^{-1}((V_0+V_d)\otimes1)\), using the change of parameter \(t\mapsto-1/t\) off zero.
At either end the exceptional eigenvalues for affiliated invertibility are countable since every finite family of distinct eigenmodules has summed dimension at most one.
A single perturbation therefore suffices.

In (6) the inverse pivot acts on the left of \(B_a\).
For a unit output in coordinate \(j\ge1\) substitution gives \(x_i=Z^ix_0+\mathbf1_{i\ge j}Z^{i-j}\) and \(Fx_0=-\sum_{a>j}Z^{a-j}B_a\).
For \(i\ge j\) the complementary sum uses \(F^{-1}F=1\) without commuting \(F^{-1}\) with \(B_a\).
Its exponents range from \(i-j\) to \(i\), while for \(i<j\) the retained exponents range from \(i+1\) to \(i+d-j\).
All are controlled by \(Z^kF^{-1}=V_kH^{-1}\).
The first column works also for \(d=1\).
Right multiplication by the displayed diagonal uses only \(B_0\), so no logarithmic bound on \(B_0^{-1}\) is needed.
C2003 applies with the entire companion as the independent unit.
In its first two alternatives the controlled letter has Brown probability \(\delta_0\) by dilation and thus a logarithmically controlled resolvent.
The inverse-letter case uses \(R_1(Z)=1-R_1(Z^{-1})\).
The third alternative already gives the desired resolvent.

For contractions the diagonal subsequence of joint moments gives bounded left and right multiplication on the trace Hilbert space.
The commuting right action has cyclic identity vector, making the left vector state faithful, and separate weak operator continuity extends traciality.
The fixed \(V_i\) and product trace give moment convergence on the common spectral interval \([0,(d+1)^2]\) for \(H^*H\).
Any common lower bound along vanishing cutoffs persists at every fixed positive cutoff by monotonicity and polynomial approximation.
Monotone integration from above would give a finite limit logarithm, contradicting necessity.
For general bounded coefficients the common right factor \(D\) gives contractions and \(0<D\le1\) with bounded inverse for each tuple.
The difference of the two regularized positive operators in the comparison is \(\epsilon^2(1-D^2)\).
Spectral dimension comparison and multiplicativity therefore charge exactly \(-\ell(D)\le K\) in the upper bound.
This proves uniformity without a common norm bound.

### Rectangles

C2030 gives the unit and normalization assertions, and its two-row implication covers \(d=1\).
For \(d\ge2\) the line toward \(1+Q^d\) preserves admissibility almost everywhere by applying the potential argument to the left ratio, and neither end polynomial vanishes identically along this line.
In C2088's recurrence the identity \(f_0(P)Q=Qf_0(q^{-1}P)\) cancels the first denominator.
Substitution of the lower equations then gives the pivot \(F\).
Conjugating \(F\) by \(Q^i\) produces \(F(q^i)\), and \(f_a(P)Q^{-j}=Q^{-j}f_a(q^jP)\).
These give (7) in the stated order, including \(j=a=0\) for the first column after diagonal multiplication.
The same exponent bounds as in (6) and \(\deg f_a\le h\) put every summand in the span of the rescaled normalized rectangle by C2030.
This verifies the new resolvent step even without \(P\in\mathcal L\).

The first tensor factor of \(X\) is dilated by conjugating with diagonal \(P_0^{-1}\).
Since \(W\notin\mathcal L_N^\times\), only the first two alternatives of C2003 remain, giving \(X\) or \(X^{-1}\) in the matrix logarithmic ring by the product law of independent moduli.
For \(d\ge2\) the equations \((Xx)_i=Qx_{i-1}\) for \(i\ge1\) exhibit \(Q\) on the subdiagonal of \(X\) and \(Q^{-1}\) on the superdiagonal of \(X^{-1}\).
This gives a first global resolvent before invoking C2088 for the other axis, sufficiency and the corner formulas.
Reversing the \(Q\) powers by common left multiplication preserves left normalization and inverts the scale and the independent unit.
Swapping axes only permutes and rescales monomials.
For the graph, right normalization is the isometric column times the inverse row test and the adjoint column recovers that inverse.
C2030 equates the two normalizations, so the case of neither test gives injectivity and divergent negative logarithm as claimed.

### Omitted zeros

For \(P_0=u^{-1}v\) the indicated \(a,b\) are injective and \(a^{-1}b=P_0\otimes P_0^{-1}\).
C2003 puts the resolvent of this tensor outside the logarithmic ring, and the same dilation excludes \(P_0^{-1}\) from the logarithmic-ring units, giving the last rectangular example.
The recurrence identifies the kernel of the first rows with the amplified graph.
There \(JV\) has just the output \(H\), and nonzero scalar polynomials in \(Z\) are affiliated units by factorization and absence of nonzero eigenmodules.
The image under \(V\) of the low singular space of \(H\) intersects the strictly higher space of \(J\) trivially by the norm bounds on both spaces.
The resulting dimension inequality uses summed traces on both sides, divided by \(n\) for (5).

Specifically put \(A=1+\sum B_i^*B_i\) and \(L=\max(1+(\|a\|+\|b\|)^2,d+1)\).
The row bounds give \(1+J^*J\le L\operatorname{diag}(A,\ldots,A)\), hence positive cost per copy at most \((d+1)(K+\tfrac12\log L)\).
Integrating the low-space inequality from \(\epsilon\) to one bounds negative cost per copy from below by the corresponding clipped cost of \(H\), less \((\dim\ker J/n)|\log\epsilon|\) when omitting zeros of \(J\).
The clipped cost of \(H\) diverges uniformly by (2).
For (4) the subtraction vanishes, and for (5) it tends to zero at each fixed cutoff before the cutoff decreases.
This order is essential to the stated kernel condition.

### Source coverage

I found the direct sources sufficient at the uses above.
I relied on the unchanged independent coverage of [R1463](Yin_R_A1463_v1.md#finding), [R1955](Yin_R_A1955_v1.md#finding), [R1970](Yin_R_A1970_v1.md#finding), [R1997](Yin_R_A1997_v1.md#finding) and [R2055](Yin_R_A2055_v1.md#finding) for the underlying results after checking the relevant arguments and interfaces.
I used the HS07 author-edition inspections in the two units below for the stated tracial setting, including the recorded fraction corrections, without a new audit of the source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2089 v1 statement](../../claims/Yin_C_A2089_v1.md#statement) | All of (1)–(5), including zero weights, uniform quantifiers, both axis orders, conditional fractions and negligible kernels. |
| [Finding](#finding) | [C2089 v1 argument](../../claims/Yin_C_A2089_v1.md#argument) | Whole proof including both companion inversions, the limit algebra, the independent tensor steps and the spectral estimates. |
| [Finding](#finding) | [C1988 v1](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Invertibility, change of parameter, invariant ranges and their Brown laws and masses. |
| [Finding](#finding) | [C2003 v1](../../claims/Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | Tensor alternatives for both companion applications and exclusion for opposite independent powers. |
| [Finding](#finding) | [C2030 v1](../../claims/Yin_C_A2030_v1.md#decision-reviewed-two-rows) | Polynomial subharmonicity, monomial sums, rescaled denominators, normalization equivalence and the two-row implication. |
| [Finding](#finding) | [C2088 v1](../../claims/Yin_C_A2088_v1.md#decision-reviewed-full-edge) | Recurrence identity, rectangle criterion once one global test holds, corner and graph formulas. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Affiliated similarities with logarithmically controlled endpoints and addition from complementary ranges. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and matrix membership, products with divergent logarithms and the inverse criterion. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials, affine changes, invariant corners and trace weights. |
