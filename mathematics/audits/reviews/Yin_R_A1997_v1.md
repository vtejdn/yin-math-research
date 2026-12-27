---
author: Yin
---

# Independent review of logarithmic tests on two rows of dilated monomials

## Finding

At 2026-12-27T05:43 UTC I independently reviewed for Yin the complete [C2030 v1 submission](../../claims/Yin_C_A2030_v1.md#decision-initial) dated 2026-12-27T05:40 UTC.
I worked in an isolated agent context outside proof development, with the fixed statement and argument, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the applicable rules.
I formed my mathematical judgment before checking the selected decisions and review coverage of the direct dependencies.
I used no development discussions, drafts, defenses or prior findings on this submission.

I find the argument correct for the full statement, including the conditional conclusion (7).
The hypothesis of two ordinary fractions over a torsion-free group remains open, so this gives no unconditional counterexample or completion of A0006 v2.

### Scaling and the minimizing face

The Laurent unit argument in C1972 works for every real \(q>1\) here.
Reordering \(Q^aP^j\) introduces only a nonzero scalar.
After separation by an integral height the leading coefficient is a scalar times a monomial.
The scalar parameters \(q^k\) give equal kernel dimensions by conjugation and distinct companion eigenspaces in direct sum by interpolation.
The finite dimension bound forces that common dimension to vanish.
This also applies separately to the two extreme height sums, even when either contains several monomials.
Rationality in the group fraction classification has no role in this argument.

For \(d>0\), the last entry in the first companion row is an affiliated unit.
The action on \(A_0^{-1}A_i\) gives \(q^i\), and the column multiplier gives \(q^{1-i}\), producing the same \(q\) as on the subdiagonal.
Eliminating the lower block of \(L(z)\) gives the powers \(z^{i-1}\) multiplying the first-row terms \(zU_i\).
At one the pivot sum is the identity.
This proves logarithmic invertibility of \(L(1)\) with logarithm zero, even though \(U_0^{-1}\) need not be logarithmically controlled.
It gives \((I-X)^{-1}\in\mathcal L\) in the matrix algebra.
The two factors in \((I-X)^{-1}(I-zX)\) commute, so C1988 (1) at \(w=1\) applies in that order.
Restoring the matrix trace and the scalar monomial gives \(d(1-p)+r\) as slope, with \(d=1\) allowing empty elimination and \(d=0\) giving \(r\) directly.

In (9) the left multiplier has logarithm \(-n\alpha_h\log q\) and belongs to the unit group by (8).
Thus C1504 compares two logarithmically controlled operators, even when the pencil has a kernel.
For a polynomial obtained by clearing negative exponents, a finite value gives an invertible normalizing constant over the logarithmic ring.
The centered companion then has entries in that ring without any inverse of the leading coefficient.
For \(|t|\le R\) the upper bound \(\log(1+R|\lambda|)\) is integrable against its Brown measure.
Subtracting the integrand from this bound permits both Fatou's inequality and integration of the circular mean inequality at extended values.
The integral of \(\log|1-t\lambda|\) is zero at \(t=0\).
This gives the required subharmonicity, also at zero for the cleared polynomial.
After removal of the logarithmic slope on the punctured plane, dilation invariance supplies an attained maximum on one closed annulus.
The submean inequality and upper semicontinuity force equality throughout every sufficiently small disk about a maximum, hence throughout the connected domain.
If every logarithm equals \(-\infty\), the same scaling identity holds directly.

Applying this one-variable conclusion with the other coordinate absorbed into the coefficients proves (2).
The row \(b\) identifies the slope of each height with \(h(\xi)\).
Changing to another admissible row multiplies the normalized pencil on the left by a fixed unit of the logarithmic ring.
For the right normalization, conjugation by \(W_{(j,a)}\) gives height \(ai-jc\) on \(W_{(i,c)}\), so (8) controls the change of denominator.
Adjoints reverse the commutation scalar and the direction of dilation, preserving the argument.
Only after both normalizations are controlled is similarity by \(F_b\) used.
For the polynomial cleared at its least occupied height \(r'\), local upper boundedness excludes \(h(\xi)<r'\).
Integral separation therefore gives the stated convex hull inclusion.
At equality the submean inequality and upper semicontinuity at zero give exactly the value on the punctured plane.
For an exposed vertex the retained term of the row \(b\) is then a logarithmic unit \(b_vT_v\).
Multiplying the list by \(T_v^{-1}\) proves monomial admissibility.

### The two successive decompositions

When both rows are occupied, \(P^{-1}\) dilates \(A_0^{-1}A_1\) by \(q\).
The resolvent at \(-1\) is \(F_b^{-1}A_0\).
The resulting idempotents commute with \(P\) and with \(Q=f_0(P)Xf_1(P)^{-1}\).
On the respective images the factors \(A_a^{-1}F_b\) are \(1+X\) and \(1+X^{-1}\), giving (10) after restriction.
For a single occupied row this factor is the identity.
The inverse of a commuting unit preserves each image, which justifies the restrictions as affiliated units.

Division of \(f_a\) by \(1-x/\lambda\) for a nonzero root uses only the available powers in (10).
For a monomial there is an adjacent power since \(m_a\ge1\), giving one controlled sign of \(P\).
Its Brown probability is concentrated at zero by dilation on the invariant corner.
Thus every nonzero scalar resolvent parameter works by the unit criterion, including for the inverse by the complementary resolvent identity.
The new idempotents commute with both restricted letters by C1988.
Extending along the algebraic complement preserves these commutations because both original row images are invariant.
No orthogonality of those images is required.

On a nonzero final image the polynomial \(P^{-j_*}f_a(P)\) in the selected sign \(R\) has a controlled inverse by (10).
Its logarithm is \(\log|b_{v_*}|\) by factorization and the Brown law \(\delta_0\), forcing a nonzero endpoint coefficient.
Multiplication by this polynomial now controls all the ratios from \(v_*\).
For the opposite row the ratio is \(HR^j\) in that order, with \(j\) measured from its own end.
The horizontal exponent is \((\pm1,0)\), and the other exponent has vertical component \(\pm1\), even at unequal lengths.
There is therefore an integral height one on both, and its inverse dilation gives C2026 (5).
The only denominator in the normalized list evaluates to \(b_{v_*}\).
This gives the evaluation vector \(e_{v_*}/b_{v_*}\) for the full polynomial matrix.

The addition map from the direct sum of the range modules has affiliated inverse given by the idempotents.
Both matrix operators in this comparison are already logarithmically controlled.
C1504 gives (4) with dimensions adding to one and, by shifts, a Brown measure of total mass the matrix size.
Zero-dimensional images contribute nothing.
In particular \(F_b^{-1}F_t\) is a logarithmic unit precisely when \(t\) is nonzero at every positive weight.
Its inverse changes the normalization, and for admissible \(t\) that inverse is the controlled sum \(F_t^{-1}F_b\).
For two admissible bases the logarithms at full rows \(t\) differ by a constant.
Varying \(\log|t_v|\) at one position recovers the same weight for both.
Taking \(t_v=b_v z^v\) in (4) gives the claimed mean in (2).

### Global tests and the graph

The product \(Z(1+P)\) is a global sum of controlled entries, with coefficient one at every end even when \(m_a=1\).
Its inverse belongs to the logarithmic ring by (4), and left multiplication of \(Z\) by this inverse gives (3).
For the rectangle, \(P^jQ=q^{-j}QP^j\) gives the coefficients \(1,q^{-j}\) for the corresponding \(Q\) test.
Conversely moving \(P^j\) to the left through the \(Q\) factor of the inverse denominator changes the parameter to \(q^j\).
The resulting factors are products of the two resolvents at the indicated parameters and their differences from the identity.
C1988 supplies all such parameters.
The binomial row has nonzero coefficients at all ends, and on each simultaneous sign range all ratios to the corresponding corner use nonnegative powers of those signs up to scalars.
The same evaluation proves the asserted identification of the weights.

The identity entry gives \(W^*W\ge1\) and \(V_0\) is the isometric polar factor of \(W\).
The bounded \(H_t\) is an affiliated unit by the Laurent argument.
Consequently \(H_tH_t^*\) is injective, and using \(V_0\) and \(V_0^*\) in turn proves the two implications between right admissibility and logarithmic control of \(H_t^{-1}\).
If any test succeeds, the all-ones row works by (4), so subtracting its finite logarithm in the right normalization is legitimate for every other row.
The two equal logarithms of \(H_t,H_t^*\) account for the factor two in (6).
In C1990 the trace-preserving rotation by two steps takes \(Q\) to \(P\).
The starting indices \(0,3\) of the consecutive triples give respectively the two positive and the two negative signs.
Indices \(1,2\) give \(P,Q^{-1}\), and \(4,5\) give \(P^{-1},Q\), yielding the stated four masses.

### Integral completion and source scope

For (7) the regular trace on the product group is the product trace.
The displayed tensor denominators and numerators are injective by their affiliated inverses, and \(a^{-1}b=P_0\otimes P_0^{-1}\).
C2003 (2) applies with \(T=P_0,S=Q_0,m=1,V=1,z=-1\), excluding (3).
Taking \(m_1=1,m_0=k-3\) already covers every \(k\ge4\).
The \(m_0+m_1+1=k-1\) rows use only \(b,-a,d,-c\).
Solving gives \(x_{j,0}=P^jx_{0,0}\) and \(x_{j,1}=QP^jx_{0,0}\), so the kernel has dimension one and the added row is injective there.
For the spectral comparison \(K_tV_0\) has only the last component \(H_t\).
The image of the low space for \(|H_t|\) therefore meets the strictly higher space for \(|K_t|\) trivially.
Projection onto the complementary low space preserves its dimension by polar decomposition.
Integrating the resulting inequality against \(ds/s\) over \((0,1)\) counts the negative logarithmic parts since both kernels vanish.
Boundedness controls the positive parts.
This yields the omitted-zero conclusion for every nonzero scalar row, in particular the integral choices required for the conditional application.

I checked the six selected Claim decisions and their independent coverage in [R1939](Yin_R_A1939_v1.md#finding), [R1955](Yin_R_A1955_v1.md#finding), [R1463](Yin_R_A1463_v1.md#finding), [R1993](Yin_R_A1993_v1.md#finding), [R1957](Yin_R_A1957_v1.md#finding) and [R1970](Yin_R_A1970_v1.md#finding) at the uses below.
The source coverage is adequate for these uses.
I accept the recorded HS07 author-edition inspections of Lemmas 2.3–2.4 and Propositions 2.5–2.6 on pp. 3–7, Theorem 2.7 on pp. 7–8 and Proposition 2.24 on pp. 22–23 at statement and applicability depth.
I checked the full-log convention, matrix and corner weights and the use of Brown potentials without a fresh audit of the original proofs or the entire transitive chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2030 v1 statement](../../claims/Yin_C_A2030_v1.md#statement) | All hypotheses and conclusions (1)–(7), both normalizations, arbitrary pencils, endpoint laws, resolvent criteria, lift and conditional integral completion. |
| [Finding](#finding) | [C2030 v1 argument](../../claims/Yin_C_A2030_v1.md#argument) | Whole proof including (8)–(10), extended potentials, exposed faces, both splittings, global inverses, graph projection, four weights from six summands and the spectral comparison. |
| [Finding](#finding) | [C1972 v1](../../claims/Yin_C_A1972_v1.md#decision-reviewed-free-group-fractions) | Laurent unit argument for all positive real dilations greater than one, separately checked for the scalar rows and occupied height sums. |
| [Finding](#finding) | [C1988 v1](../../claims/Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Companion ratio and slope, all resolvent parameters, complementary invariant ranges, commutation and simultaneous signs. |
| [Finding](#finding) | [C1504 v1](../../claims/Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Affiliated similarity of controlled endpoints and rectangular comparison on direct sums with restored trace masses. |
| [Finding](#finding) | [C2026 v1](../../claims/Yin_C_A2026_v1.md#decision-reviewed-pairs-and-graphs) | Rational matrix evaluation under a common contraction, normalization by conjugation, recombination and graph and spectral arguments at the new widths. |
| [Finding](#finding) | [C1990 v1](../../claims/Yin_C_A1990_v1.md#decision-reviewed-six-summands) | Rotation, reciprocal directions and dimensions of the six consecutive sign ranges. |
| [Finding](#finding) | [C2003 v1](../../claims/Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | Exclusion of the resolvent for independent opposite powers at exponent one. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Matrix logarithmic ring, adjoints, unit criterion and multiplicativity with the full logarithm. |
| [Finding](#finding) | [HS07 U002](../literature/HS07/Yin_U002.md#hs07-u002) | Brown potential and uniqueness, positive logarithmic moment, triangular factors and normalized invariant corners. |
