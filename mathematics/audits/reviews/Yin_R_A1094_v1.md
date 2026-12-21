---
author: Yin
---

# Independent review of the finite common annihilator test in five variables

## Finding

At 2026-12-21T19:25 UTC I found that the [argument of C1143 v1](../../claims/Yin_C_A1143_v1.md#argument) proves the full [statement](../../claims/Yin_C_A1143_v1.md#statement) in the working file with Git blob hash `a9b8b055841fbb4e1f95aa2c01f21cda07026637`.
I reviewed the fixed input for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the objective and scope without proposer discussion or defenses.
I formed my initial findings from the mathematics and necessary inputs before consulting assessment outcomes or earlier project reviews.

The test applies to every two-plane satisfying the coefficient condition on the indicated side.
It rules out a common annihilator at each length \(j\ge c\), including in the affiliated algebra.
The argument leaves open whether the single equation \(GF=0\) can have two nonzero factors when \(c>0\).
This finding gives no Task completion verdict.

### Pencil degrees and generation

Multiplication by the central \(t\) preserves the leading coefficient, so the chosen leading coefficients form a basis of \(U_m\) through each degree \(m\).
The coefficient of the highest possible power in a sum of right polynomial multiples cannot cancel by independence over \(D\).
This gives both the reduction to the chosen solutions and the dimension formula (4), including an empty list.
Left and right pivot reductions either clear the required entries or strictly decrease the pivot degree.
The operations are invertible after every complex specialization, and interpolation excludes only finitely many parameters per nonzero diagonal entry.
The two polynomial kernel bases are related by an invertible polynomial matrix, so the chosen basis specializes to a basis at generic parameters.
Evaluation of the image at \(m+2\) such points bounds its dimension by \((m+2)r_n\).
Subtracting \((m+1)r_n\) for large \(m\) gives the sum bound in (2).
If any index occurs then \(r_n\le h_n-1\), justifying the stated stopping degree even when \(h_n=1\).

Any two distinct forms \(x+\lambda y\) are right linearly independent, so at most one lies in \(FD\).
In degree \(n+1\) the residual quotient has dimension \(b_{n+1}-r_n\).
Both alternatives of C1138 bound it by \(\binom{n+3}{2}\), and the shifts at most \(549\) give entry degrees at most \(548\).
For any proposed bound \(d\) as in (2), only finitely many degrees and exceptional sets are involved at each fixed \(n\).
Projection of a relation onto its second entry gives exactly the specialized kernel, without any injectivity requirement on multiplication by \(F\).
The products of the low-degree solutions by the required homogeneous right multipliers remain solutions before specialization.
The degree formula excludes any basis vector of higher \(t\)-degree from their expansions.
Since the products span after specialization and the specialized basis is independent, no such vector exists.
This proves the bound for all \(n\) over the original \(D\).

### The decreasing intersections

Multiplying the row \(P_j\) on the left by \(y^{-j}\) preserves rank, since \(y\) has full support.
The recurrence for the left kernel of \(T_j\) gives \(W_{i+1}=-W_i z\), with all powers on the right of \(W_0\).
The first coordinate and its inverse therefore identify this kernel with \(E_j\), giving (5) with the summed trace.
The diagonal columns in degree \(n+1\) leave \(j+1\) copies of the quotient by \(FS\).
The other \(j\) columns implement precisely the coefficient map for inputs of degree less than \(j\).
Their nullity is \(\sum_i(j-e_i(n))_+\), also zero at \(j=0\).
Substituting \(\ell_n=h_n-r_n\) gives both lines of (6).

With \(\Delta=h_{n+1}-h_n\), C1112 (1) puts \(d_{j,n}\) between \(\delta_j h_{n+1}\) and \(\delta_j h_n+(j+1)\Delta\).
For each fixed \(j\) the normalized limit is thus \(\delta_j\).
In the difference of (6) at \(j\) and \(c\), the quotient term divided by \(h_n\) tends to zero by the quadratic bound.
The last sum vanishes at every \(j\ge c\), giving stabilization and the claimed preliminary limit \(\delta_j-\delta_c\).

### Commutation and the subgroup

The relative inverse identities in the sphere algebra show that projections generate the left kernels.
Inclusion orders those projections, so equality of their traces forces \(E_{c+1}=E_c=\mathcal A p\).
Right multiplication by \(z\) then gives \(pz(1-p)=0\).
For \(A=pzp\) and \(B=(1-p)zp\), normality gives \(AA^*=A^*A+B^*B\) in the affiliated algebra.
Factoring by \((1+A^*A)^{1/2}\) leaves the identity plus a positive square, giving the asserted order of the bounded inverses.
Polar decomposition identifies their trace contributions off the kernels, and the complementary kernel traces agree by finiteness.
Faithfulness gives equality, whence \(B^*B=0\) and \(pz=zp\).
This argument takes no trace of an unbounded square.

Clearing \(y\) on both sides gives the bounded identity \(ypx=xpy\).
For a nonzero Fourier coefficient the homogeneous polynomial \(y\rho(g)x-x\rho(g)y\) must vanish on a set of positive measure and hence identically.
Coprimality and linearity force the same scalar on both letters.
Thus the subgroup expectation fixes \(p\).
Compression to the subgroup summands keeps exactly these coefficients and the identity coefficient, giving the trace-preserving bimodule map and its faithful restriction to the group algebra.

### Elimination of the stable projection

The common right denominator has full support and makes each \(b_i\) bounded.
The phase cancels the common character on the first two coordinates, and \(q(X+Y)=\eta pFa=0\).
The expectation of the product with \(X^*\) gives \(q(R+T)=0\) with the factors in the stated order.
The invariant multipliers commute with \(\mathcal N(H)\), so the product trace integrates every polynomial moment of (7).
Almost every coefficient pair avoids the proper linear subspace annihilating \((a_1,a_2)\), since the common phase leaves membership in that subspace unchanged.
The division ring hypothesis and full denominator support give an affiliated inverse of \(b(\omega)\) there.
A kernel projection of (7) would compress the positive product to zero by faithfulness of \(E_H\), and hence must vanish.
Uniform approximation for each bounded resolvent followed by bounded convergence gives zero kernel trace for \(R\).

The orthogonal complement of the two-plane is \(H\)-invariant.
The radius change has inverse at parameter \(1/s\), commutes with \(H\) and preserves the measure class, which suffices for the stated automorphism.
The common factor \(l_s^{-2}\) is central and invertible, and exactly one factor in every term of \(T\) receives the extra \(s\).
Consequently \(q_s(R+sT)=0\), giving eigenvalue \(-1/s\) for right multiplication by \(TR^{-1}\) on \(L^0(N_H)q_s\).
Scalar interpolation separates any finite collection of these left modules.
The addition map on their direct sum is injective into one copy of the affiliated algebra, so its initial support has trace \(\sum_s \mathrm t(q_s)\le1\).
For each positive integer \(k\) at most \(k\) of these traces can be at least \(1/k\).
Nonzero \(q\) would give uncountably many positive traces, a contradiction.
This proves \(\delta_c=0\) and completes (1) and (3).

### Error, reversal and comparison

For \(0\le j\le c\) the part preceding the last sum in (6) lies in \([0,d_{c,n}]\) by (2) and the nonnegative quotient dimension.
Both this part and \(d_{j,n}-\delta_j h_n\) lie in \([0,(c+1)\Delta]\), so their difference in absolute value costs only one interval length.
Here \(\Delta/h_n=4/(n+1)\), and for \(j>c\) the error vanishes.
In particular \(0\le r_n-\sum_i e_i(n)\le d_{c,n}\) has normalized limit zero.
Subtracting (3) at zero and one counts exactly the positive indices.
For \(c>0\) their limiting proportion is at least \(\delta_0/c\), while \(c=0\) gives \(\delta_0=0\).
C1112 identifies a defect at zero with either polynomial kernel and gives injectivity of polynomial evaluation.
Under C1102 reversal, left coefficients become adjoint right coefficients, the conjugate scalar letters commute, and taking adjoints on the sphere also reverses the affiliated equations.

In the five-variable linear examples of C430, the repeated scalar multiples of the matrix retain its column space over the fraction field because each scalar monomial is invertible there.
The strictly positive limiting normalized deficiency therefore persists at every fixed length.
This comparison depends on central scalar directions and supplies no twisted counterexample.

### Sources and limits

I checked the relevant arguments and selections of C1102, C1112 and C1138 against [R1060](Yin_R_A1060_v1.md#finding), [R1069](Yin_R_A1069_v1.md#finding) and [R1091](Yin_R_A1091_v1.md#finding).
Reconstructing the initial assessment text in memory while keeping the mathematics unchanged recovers the three reviewed input hashes.
For C430 I checked the first construction and its use against [R372](Yin_R_A0372_v1.md#graded-rank-tests).
I used those results at the scopes below without repeating their underlying literature audits.

I checked the [author copy of DDV15, Theorem 3.1, pp. 8–9](../../literature/pdf/DDV15--author.pdf#page=8) and the [journal copy of HSWY16, Lemma 3.3, p. 212](../../literature/pdf/HSWY16.pdf#page=4).
The field identity includes the indices on both sides and the finite and infinite contributions.
The invariant projection lemma assumes a bounded normal operator and uses the complementary projection for the orientation here.
Both serve as comparisons only.
The proof supplies its own division ring estimate and unbounded commutation argument.
I found no unresolved source use at this scope and made no full proof audit of either paper or priority determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1143_v1.md#statement) | Both orientations, affiliated and polynomial tests, finite computation, bounds, limiting formula and uniform error. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1143_v1.md#argument) | Whole argument through (1)–(7), including generation, stabilization, the subgroup and radius change, and the scope of the comparison. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Conjugate reversal of products, letters and coefficients over the division ring. |
| [Finding](#finding) | [C1112](../../claims/Yin_C_A1112_v1.md#decision-reviewed-sphere-sections) | Sphere algebra, affiliated rank and supports, homogeneous rectangular section bounds and both kernel criteria. |
| [Finding](#finding) | [C1138](../../claims/Yin_C_A1138_v1.md#decision-reviewed-two-forms) | Relation entry degrees and both quotient bounds for a generic independent pair over the original division ring. |
| [Finding](#finding) | [C430](../../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Positive limiting normalized rank defect of ordinary five-variable linear matrices under central scalar multiplication. |
| [Finding](#finding) | [DDV15](../literature/DDV15/readme.md#yin) | Field index sum in Theorem 3.1 for comparison. |
| [Finding](#finding) | [HSWY16](../literature/HSWY16/readme.md#yin) | Bounded normal case and projection orientation in Lemma 3.3 for comparison. |
