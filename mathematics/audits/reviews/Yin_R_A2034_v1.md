---
author: Yin
---

# Uniform recovery of a fractional row from an affiliated approximation

## Finding

At 2026-12-27T10:36 UTC I independently reviewed for Yin the entire statement and argument of [C2067 v1](../../claims/Yin_C_A2067_v1.md#decision-initial), fixed at 2026-12-27T10:33 UTC.
I worked in an isolated agent context and took no part in the proof development.
I formed my findings from the fixed mathematics, the relevant Task contracts and the necessary passages of the six direct inputs before checking their selected decisions and review coverage.
I received no prior verdict on C2067, development discussion or defense.

The proof establishes (1) and (2), recovery on every sufficiently late list, the stated applications and the two gaps for fractional sums.
The only coefficient dependence in the tests for complex data occurs in the positive height.
The results give sufficient hypotheses for [A0001](../../tasks/Yin_T_A0001_v1.md#contract), [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) and [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).
The three unrestricted questions remain open here.

### Transfer and elimination

A nonzero abelian denominator is supported on a finitely generated free abelian subgroup.
The zero set of its Laurent polynomial has Haar measure zero by induction in the number of variables, writing it in the last variable and excluding the zeros of one nonzero coefficient polynomial.
Taking the reciprocal almost everywhere in the Fourier representation and using the copies of the regular action on right cosets give an inverse in the ambient affiliated algebra.
Uniqueness of the inverse makes all inclusions of the fields consistent.

Writing each matrix entry as a sum of the \(m\) indicated translates gives (4) with at most \(dam\) scalar variables and \(dc\) equations.
Each variable has one right coefficient per equation, either zero or a translate of an entry of \(L\).
Combining all contributions of the chosen subgroup \(H\) on a given coset before using [C2066 (6)](../../claims/Yin_C_A2066_v1.md#a-term-on-one-abelian-coset) is essential.
At a common point \(z\) of \(Hx\) and \(Jy\), their left coset descriptions are \(z(z^{-1}Hz)\) and \(z(z^{-1}Jz)\).
Thus the intersection term lies in \(zU_{z^{-1}(H\cap J)z}=U_{H\cap J}z\).
The estimate applies to the actual sum \(M_j\), with the negative right side split into singletons.
It gives one replacement at all heights including zero, independently of the sizes of the other terms.
With no other term the empty replacement works directly.
Distinct cosets of \(H\) are disjoint, and \(H\cap J=H\) with \(J\ne H\) would contradict maximality.
For nontrivial \(H\) every new group is therefore proper in \(H\).

Denote the replacement error after right translation by \(r=v-uM\) and put \(N=M_{I,J}\).
The rows selected by \(I\) span the row space, so \(M_{*,J}\operatorname{adj}(N)M_{I,*}=\lambda M\) in the group ring of \(H\).
Consequently the residual of (6) is exactly
\[
                       r_J\operatorname{adj}(N)M_{I,*}-r\lambda .
\]
This follows by multiplication of the identity by \(u\) in the affiliated algebra, with no division in the error estimate.
The other residuals are the old ones plus the corresponding errors translated back, since the same replacement variables occur in both sets of equations.
On lifting, all entries of \(v\) lie in the field of \(H\) because \(zx^{-1}\in H\) and the new coefficients are fractions on subgroups of \(H\).
Division by \(\lambda\) now solves all columns at once by (6).
If the rank is zero then \(M=0\) and the constraint is \(v=0\).
An unconstrained row can be set to zero.
Every future group is contained in some remaining group, so an eliminated maximal group cannot return.

### Uniform constants and terminal detection

For a bound \(D\) as in (8), the number of new unknowns is at most \(D D^2(D^2+D)<2D^5\).
There are at most \(D^3\) supplementary columns, and the final scalar split uses at most \(D(D^2+D)\) labels across equations.
For a minor of order \(e\le D\), the determinant and each cofactor times an entry have at most \(D!D^D\le D^{2D}\) terms.
Even the product of this bound with \(2D^5(D^3+D^2)2D\) fits in (8).
The nonempty index intersections and the trivial subgroup give at most \(2^m\) stages, including the scalar step.
The same reasoning applies to a shorter list by padding with zero terms on repeated cosets.

At each stage only finite sums and products of bounded length in the old scalars enter the next system or the error multipliers.
A label collision only selects a subsum.
The minor chosen may vary, but its expansion always has this bound.
Thus a fixed scalar input yields a finite set of possible output coefficients and a uniform bound on the sums of moduli of the multipliers.
For integral inputs each step raises the previous height bound to at most \(D+1\) and multiplies by at most (8).
This gives a power of \(2+K\) for the product of the successive multiplier norm bounds as well.

With the summed trace convention, compression to an entry costs at most the initial matrix cost and translation preserves the cost.
For \(\|T\|\le M'\), \(M'\ge1\), contraction after rescaling gives \(D_t(XT)\le D_{t/M'}(X)\).
For a sum of \(n\) terms the low spectral subspaces at cutoff \(s\) intersect in codimension at most the sum of their codimensions, with sum bounded there by \(ns\).
Integrating tails gives the factor \(n^2\) in front of the sum of costs.
These bounds pass to rank as \(t\downarrow0\).
Together with (5) they give (9) with scalar dependence confined to \(M_0\).

Let \(P\ge1\) bound the number of labels of a terminal group polynomial \(Z=\sum_g a_g g\) and put \(q=\sum_g|a_g|^2=\mathrm t(|Z|^2)\).
For \(Z\ne0\) the norm squared is at most \(Pq\), and for \(t>0\)
\[
                 D_t(Z)\ge\frac{q}{\max(t^2,\|Z\|^2)}
                       \ge\frac1P\min(1,|a_g|^2/t^2).
\]
This proves (7) also for splitting the residuals with scalar trial unknowns before the last minor calculation.
After that calculation only input scalars enter the terminal numbers.
If unknowns run out earlier the same inequality applies to the remaining polynomials.
A nonzero residual therefore costs at least \(1/P\) at zero and at the common minimum nonzero coefficient modulus capped at one.
For integral data use one.
With \(\delta=1/(2PC_0)\), (9) precludes this at the tested height.
Taking a smaller input height only increases the input cost, which justifies (2).
Reverse lifting gives the required row on the original list, and using the exact row gives zero error.

### Applications and scope

For \(E_n=L_n+R_n\) with \(L_n\to0\) in measure, intersection with \(\ker R_n\) gives \(D_{t_0}(E_n)\le D_{t_0}(L_n)+\operatorname{rk}R_n\).
The first term tends to zero at the same fixed height for all lists.
A strict upper limit below \(\delta\) for the ranks suffices on every sufficiently late list.
Taking adjoints in [C2062 (6)](../../claims/Yin_C_A2062_v1.md#passing-to-a-finite-index-subgroup-and-eliminating-the-positions) gives the right coset refinement, with the index counted in the new length.

For the compatible system, \(Y'\beta=Y'Lx=\gamma x\) uses only the recovered row and the given column.
The fields and their right translates lie in the division closure by invertibility of each nonzero denominator.
Testing the adjoint column gives the translated fraction expression for \(u^*\).
Returning to \(u\) preserves division closure and may conjugate the abelian subgroups.

For (3) the labels of \(AA^*\) are among at most \(s^2\) products, and the dimensions are \(a=c=l,\ d=k\).
The identity \(A^\dagger AA^*=A^*\) follows from the initial support of \(A\).
Multiplication of the error by \(AA^*\) contracts rank and preserves convergence to zero in measure by the scale bound above.
An exact fractional solution \(C\) meets [C2045 (4)](../../claims/Yin_C_A2045_v1.md#applications) on the same list.
In particular \(CA\) kills the kernel and acts as the identity on the initial support by right multiplication of (3) by \((A^\dagger)^*\).
The formal lift uses the additive relation result in C2045, and \(CQ=A^\dagger\) for \(Q=AA^\dagger\).
C2045 provides the controlled choice of fractions for integral data.
Its bound on \((0,t]\) up to \(1/(2H)\), with \(H\) polynomial in \(2+\|A\|_{\ell^1}\), contributes at most \(C_0'/\alpha\) to the negative logarithmic part.
The remaining interval up to one contributes at most \(k\log(2H)\), with zero excluded even for singular matrices.
Under the additional hypotheses of [C2049 (1)](../../claims/Yin_C_A2049_v1.md#statement), fractions on the tested subgroups belong to the indicated affiliated spaces on \(Z\) or the \(J_i\).
This gives (2) there and hence integer rank, with kernel dimension \(k-\operatorname{rk}_G A\).

Finally the \(m\) denominator equations and one sum equation have bounded sizes in terms of \(m,s\).
The trial tuple has only the last residual \(z\), and each denominator equation has a unique solution in \(U_G\).
Thus either successful test forces \(z=0\).
The contrapositive gives both gaps without any assertion about the negative logarithm of \(z\).

### Sources

The selected direct decisions and the independent findings [R2033](Yin_R_A2033_v1.md#finding), [R2029](Yin_R_A2029_v1.md#finding), [R2009](Yin_R_A2009_v1.md#finding), [R1894](Yin_R_A1894_v1.md#finding), [R2012](Yin_R_A2012_v1.md#finding) and [R2016](Yin_R_A2016_v1.md#finding) cover the inputs below at their actual uses.
I checked the interfaces and used the existing coverage of the underlying results without a fresh audit of their transitive literature.
C2045 supplies the consequences of an exact row, independently of its introductory comparison with the finite ball test.
I found no missing mathematical or source input at this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2067 v1 statement](../../claims/Yin_C_A2067_v1.md#statement) | All quantifiers in (1)–(2), varying lists, compatible systems, (3), conditional integrality, spectral estimates and fractional gaps. |
| [Finding](#finding) | [C2067 v1 argument](../../claims/Yin_C_A2067_v1.md#argument) | Whole proof through (4)–(9), all scale and count bounds, terminal tests, lifting and applications. |
| [Finding](#finding) | [C2066 v1](../../claims/Yin_C_A2066_v1.md#decision-reviewed-ambient-correction) | Estimate (6) for one abelian coset, all heights including rank, arbitrary remaining coefficients and the right coset convention. |
| [Finding](#finding) | [C2062 v1](../../claims/Yin_C_A2062_v1.md#decision-reviewed-measurable-cosets) | Identity (6) by adjoints for right translates at finite index. |
| [Finding](#finding) | [C2042 v1](../../claims/Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Cleared minor identity (5) over an abelian group ring, its rank zero case and lift. |
| [Finding](#finding) | [C1928 v1](../../claims/Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Scale comparisons (3), rank perturbations, rectangular contractions and convergence in measure. |
| [Finding](#finding) | [C2045 v1](../../claims/Yin_C_A2045_v1.md#decision-reviewed-local-fractions) | Exact fractional row in (4), formal kernel projection, supported inverse, uniform integral heights, positive spectral mass and omitted-zero logarithm. |
| [Finding](#finding) | [C2049 v1](../../claims/Yin_C_A2049_v1.md#decision-reviewed-virtually-abelian-entries) | Membership required by (2) and integer rank under the full family hypotheses in (1). |
