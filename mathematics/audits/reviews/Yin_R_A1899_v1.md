---
author: Yin
---

# Independent review of the positive congruence for nonnormal subgroups

## Finding

At 2026-12-26T09:39 UTC I found the full statement and argument of [C1933 v1, initial decision of 2026-12-26T09:37 UTC](../../claims/Yin_C_A1933_v1.md#decision-initial) correct, including the periodic exclusion and the free product example.
I reviewed the fixed text as an isolated agent who took no part in developing it.
I formed my mathematical judgment from the statement, proof, relevant contract and mathematical inputs before checking the selected decisions and review coverage of the direct dependencies.
I received no development discussion, author defense or prior verdict on C1933.
This tests one possible equation in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and leaves the general determinant questions open.

### The two lists for a class

For a first-side class \(c\), the identity \(Y_c=bSb^*-\sum_{d\ne c}a_dRa^*\), with \(d\) on the first side, gives the required second list.
The same subtraction works on the second side.
Taking adjoints sends \(U_{J_i}g_i g_{i'}^{-1}\) to \(g_{i'}g_i^{-1}U_{J_i}\), so both the intersection test and the subgroup used for each coefficient survive inversion.
There is a common finite upper bound on the indices in C1931 (2) because the lists are finite.
Every \(Y_c^*\) already belongs to both sums, so membership in their measure closures suffices to obtain an **actual** finite expansion.
Inverting representatives and taking the union over classes gives a list \(E\) independent of the solution.
Only bounded cutoffs of the affiliated coefficients need Fourier analysis.

There is a redundancy in assumption 2.
For any two first indices from different classes their diagonal cosets are their directions and meet at the identity.
Consequently the finite-index condition applies to every such pair of directions, even when particular off-diagonal cosets are disjoint.
Disjoint cosets contribute no further condition, and the two lists for a class always have a nonempty common part.
The assertion and proof require no relaxation of the diagonal conditions.

### Recovery and separation

For \(k_i=g_{i_0}^{-1}g_i\) the required finite index is in \(k_i J k_i^{-1}\), since the coefficient to expand is \(k_i(a_iR)k_i^{-1}\).
The right-coset version of C581 (12) follows by adjoints.
For rational coefficients the normal core \(I_0\) of \(I'\) in \(I\) has finite index and conjugation preserves \(F_{I_0}\).
Thus the indicated direct sum is also a finite-dimensional right vector space over \(F_{I_0}\) inside \(F_I\).
Injective left multiplication is surjective there, giving inverse closure and hence equality with \(F_I\).
Grouping right cosets then needs only \(F_{I_0}\subseteq F_{I'}\).
This proves the rational expansion without assuming the reverse index finite.

On the resulting list, \(wB=0\) implies \((\sum_v w_v v)a^*=0\).
Injectivity in the finite algebra makes \(a^*\) an affiliated unit, and C373 v3 separates the cosets.
Thus \(B\) has full row rank over \(F_J\), and multiplying \(xB=y\) on the right by a right inverse recovers \(x\).
For \(q=(1+\sum_v x_v x_v^*)^{-1/2}\) and \(p=(1+R^*R)^{-1/2}\) the two bounded expressions for \(qg_{i_0}^{-1}a_cRp\) have expectations onto \(\mathcal N(J)\) equal to \(qx_ep\) and \(qa_{i_0}Rp\).
Indeed \(q x_v\) and \(Rp\) are bounded and \(k_i\notin J\) for \(i\ne i_0\).
Cancellation and left multiplication by \(a_{i_0}^{-1}\) recover \(R\).
The calculation for \(S\) uses \(b^*,K\) in the same order.

The finite inner action gives \(D\) a center of finite index, so torsion freedom gives abelianness as in C1930.
The Vandermonde differences are nonzero elements of \(F\), hence units in \(U_D\).
For \(I=J,K\), the kernel of \(I\to\Phi\) is locally indicable, contains \(D\) centrally and has finite index in \(I\).
These are exactly the hypotheses used in C1930 (7) to reduce a shortest relation to the finite-conjugacy subgroup of the kernel and separate its \(D\)-cosets after clearing denominators.
The extension from the kernel uses its normality in \(I\) alone.
In particular (3) remains injective even though \(C\) can have zero divisors.

Conjugating \(F\) by \(g_{i_0}^{-1}\) preserves it, and regrouping \(g_{i_0}^{-1}E\) into right \(J\)-cosets multiplies the coefficients on the right by elements of \(J\).
Thus the recovery gives the claimed rational coefficients of \(R,S\) for the same independent list in \(C\).
The crucial second use of the class decomposition is valid for **each** class with its own representative.
It places every translated difference in a finite sum over \(F_J\) or \(F_K\), so coset independence followed by (3) separates the coefficients of that difference.
Separating the two totals over \(U_D\) now gives the rational congruences.
For rational \(R\), inclusion of \(1\) in the independent list forces all other \(r_\nu\) to vanish, hence also the corresponding class outputs.
The common output therefore embeds the rational solution space into a space of dimension at most \(|E|[F:F_0]\) over \(F_0\).

### Positivity and the periodic specialization

The expansion of a positive unit gives a nonzero rational pair, and taking a nonzero real or imaginary part gives the selfadjoint pair.
Both components are units by the congruence and C513.
Writing \(\theta=\operatorname{Ad}_Z\), one has \(\theta(r'r^{-1})=s's^{-1}\) for each rational solution and \(\theta(rx^*r^{-1})=s\theta(x)^*s^{-1}\) for \(x\in A\).
These identities give the claimed bijection and the involution needed to form \(P_0=\sum_i a_i R a_i^*\), where the \(a_i\) here denote a basis of \(A\) starting with the identity as in C1930.
In particular \(P_0 r^{-1}\in A\otimes_{F_0}C\).

I checked that the sign argument uses no invariance of \(J,K\) in \(H\).
The left multiplication matrices over \(F_0\) give \(a_iP_0a_i^*\le L P_0\), hence the bounded rescaled basis in C1930.
The averaged subgroup expectation is faithful onto the central bounded invariants, so the Gram matrix has zero kernel by independence.
Its affiliated inverse recovers coefficients in measure under bounded \(L^2\) approximation.
This allows the sign of \(P_0^{-1/2}rP_0^{-1/2}\) in the conjugated finite module, using the inverse closure and polynomial approximation there.
The regular trace pairing is nondegenerate since each nonzero element of \(A\) pairs with its inverse to give \(\dim_{F_0} A\).
Thus (8) of C1930 bounds the trace coordinates of the sign, and the inverse pairing matrix over \(F_0\) puts its coefficients in the logarithmic ring.
The resulting involution \(x\) and \(\theta(x)\) use rational factors in \(F_J,F_K\) respectively, with the same central coefficients.
This yields the positive units \(xr,\theta(x)s\) and integrable positive logarithms in both directions.
Taking square roots in the unitary factorization gives the same conclusion for \(Z,Z^{-1}\).

For \(X=2Z\), \(\alpha(X)=X^{-1}\) gives logarithmic determinant zero.
The product \(\beta^2(X)\beta(X)X\) then has logarithmic determinant zero, whereas the **original** positive congruence makes it similar through \(P^{1/2}\) to eight times a unitary, with logarithmic determinant \(3\log 2\) by C1930.
No relation \(S_1=\beta(R_1)\) or logarithm bound on \(P\) is needed.
Common translation preserves \(Z\), and subgroup inclusion preserves spectral laws, so the automorphisms need act only in the original ambient group.

In the normal case every cross intersection of directions is \(J\cap K\).
In the example, reduced words give exactly \(V_0,V_1\) as the two intersections modulo \(D\), and conjugating a nontrivial factor letter by a reduced word ending outside its factor leaves both adjacent boundaries uncancelled.
This proves the singleton condition and nonnormality even for trivial \(W_0\).
Projection to \(V_i\) and then the torsion-free abelian case give local indicability where needed.
With the specified common support, choosing support points \(s\in g_i J\) and \(s'\in g_{i'}J\) gives \(s(s')^{-1}\in A_{ii'}\) and in some \(B_{jj'}\), together with its entire central \(D\)-coset.
Starting with \(B_{jj'}\) gives the same conclusion with the lists interchanged.
Ratios of the form \((ts)^{-1}(ts')\) still generate \(H\), and the dominating identity coefficient gives bounded invertibility by the norm estimate.

### Input coverage

I checked the selected decisions below and the corresponding independent review scopes in [R1897](Yin_R_A1897_v1.md#finding), [R1896](Yin_R_A1896_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R526](Yin_R_A0526_v1.md#finding) and [R456](Yin_R_A0456_v1.md#finding).
I used those results at the stated interfaces, without a new audit of all their transitive inputs or the original external proofs.
C1926 supplies the motivation for the periodic equation only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1933_v1.md#statement) | All assumptions, both logarithms, periodic exclusion, smaller ambient group, normal and singleton cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1933_v1.md#argument) | Whole proof including (1)–(3), class recovery, scalar extension, sign, periodic contradiction and both free product examples. |
| [Finding](#finding) | [C1931](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Equation (2) on the two adjoint lists for each class with a common subgroup of bounded finite index in every occurring direction intersection. |
| [Finding](#finding) | [C1930](../../claims/Yin_C_A1930_v1.md#decision-reviewed-positive-congruence) | Right multiplication and two cutoffs, finite action and (7), the sign construction through (8), and the similarity contradiction for the original pair. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusions, preservation of spectral laws and independence of affiliated coset coefficients. |
| [Finding](#finding) | [C581](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Equation (12) and its adjoint for a finite-index subgroup with no normality assumption. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division closures and integrability of both logarithmic parts for locally indicable coefficient groups, and the logarithmic ring in the ambient group. |
| [Finding](#finding) | [C1926](../../claims/Yin_C_A1926_v1.md#the-periodic-equations) | Contextual support identifying the positive equation (6) from the periodic test, with no use of its derivation as a premise. |
