---
author: Yin
---

# Singular input matrices with relative inverse approximable on double cosets

The logarithmic height and power bounds of [C2161](Yin_C_A2161_v1.md#statement) and [C2162](Yin_C_A2162_v1.md#statement) extend to **arbitrary rectangular matrices** when the measure approximation holds for the relative inverse.
The right hand side in the inverse equation is now an unknown projection.
It gives a term of bounded trace Hilbert norm.
The finite equations on the second subgroup can have many solutions, but changing the solution along their kernel changes the recovered columns only inside the kernel of the original matrix.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The use of trace Hilbert norm leaves the coloring constants out of the bounds.

## Statement

Let \(H,K\) be subgroups of a discrete group \(G\), and \(\Omega\) a union of double cosets \(HgK\).
Assume just the three graph hypotheses of [C2161](Yin_C_A2161_v1.md#statement), including the bound \(b\) on common neighbors.
Use \(M_H,U_H\) for the left regular von Neumann algebra and affiliated ring of \(H\), and likewise on the other groups.
Write \(\mathrm t\) for the summed regular trace, \(\|X\|_2^2=\mathrm t(X^*X)\),
\(b_X(t)=\mathrm t\mathbf1_{(0,t]}(|X|)\), and \(\mathcal P\) for the integral of the logarithm on this positive singular spectrum only.

Take \(A\in M_{m,n}(\mathbb ZG)\) with at most \(s\) occupied pairs of matrix position and group label, put \(B=2+|A|_1\) using the absolute coefficient sum, and assume
\[
                        T=A^\dagger\in M_{n,m}(\mathcal V_\Omega),  \tag{1}
\]
where \(\mathcal V_\Omega\) is the measure closure of the finite complex group sums supported in \(\Omega\).
Use the relative inverse between supports extended by zero.

Fix \(m,n,s,b\).
Assume either of the following.

* \(H\) is torsion-free abelian.
* \(H\) has a locally indicable subgroup of index at most a fixed \(j\), and \(H\cap g K g^{-1}\) is finite for every \(g\in\Omega\).

There are integral matrices \(D\) on \(H\) and \(C_0\) on \(K\), both with bounded sizes and bounded numbers of occupied positions, and \(c\ge1\) depending only on the fixed parameters, with
\[
    |D|_1\le |A|_1,\qquad |C_0|_1\le B^c,\qquad
    \boxed{\quad b_A(t^3/B^c)\le b_D(t)+b_{C_0}(B^c t)+t^2
                                    \quad(0<t<1).\quad}             \tag{2}
\]
In particular, under (1), the individual and complexity-controlled lower bounds of A0006 transfer separately from \(K\).
If \(K\) has a locally indicable subgroup of bounded index, then \(\mathcal P_G(A)\ge-C\log B\) with \(C\) depending only on the fixed parameters and that index bound.
If \(H,K\) are torsion-free abelian, there is a uniform positive power bound at zero at fixed \(m,n,b,|A|_1\).
All assertions allow the ambient group to vary and require no lower bound for any general group-ring matrix outside the indicated subgroup inputs.

## Argument

### Bounded pieces and finitely many remaining cosets

We may assume \(A\ne0\).
Use the notation of [C2161 (6)](Yin_C_A2161_v1.md#separating-the-translates-in-the-inverse-equation) with rectangular blocks.
\[
 A=\sum_i a_i A_i=L D,\quad D=\operatorname{col}_i A_i,\quad
 L=[a_1 I_m,\ldots,a_h I_m],\qquad Z=D T .
\]
The cosets \(a_i H\) are distinct, \(h\le s\), \(A_i\) are over \(\mathbb ZH\).
Now \(LZ=F=A T\) is a projection.
By the same argument as in C2161 through boundedness of \(Z_i(I-q)\), we can take arbitrarily small trace projections \(q\) over \(K\) with each \(Z_i(I-q)\) bounded and supported in \(\Omega\).
Indeed the cuts of the measure limits give bounded compressions off small left projections over \(H\) and the common right projection \(q\).
The remaining left projections after translation by \(a_i\) have pairwise products small in norm by condition 3, so addition on their ranges has a bounded left inverse.
Their remaining pieces have bounded sum because \(F(I-q)\) is bounded.
This gives boundedness of each piece and then actual Fourier support by (5) there.
These steps use neither injectivity nor commutativity.

Let \(R_i\) be the Fourier restriction of \(a_i^{-1} F\) to \(\Omega\).
It is bounded by [C2159 (1)](Yin_C_A2159_v1.md#conditional-norms-and-the-converse), with
\[
                       \|R_i\|_2\le\|F\|_2\le\sqrt m .
\]
Restriction commutes with right multiplication over \(K\), by the coset blocks.
Thus \((Z_i-R_i)(I-q)\) is supported on
\[
                    \Omega\cap\bigcup_{l\ne i}a_i^{-1}a_l\Omega.
\]
Indeed after translation by \(a_i\), the difference on \(a_i\Omega\) must be supplied by the other translated summands of \(F(I-q)\).
As in [C2161 (7)–(8)](Yin_C_A2161_v1.md#separating-the-translates-in-the-inverse-equation), this set has at most \((h-1)b\) left \(K\)-cosets and the measure limit has coefficients over \(U_K\) on those cosets.
In stacked notation we have
\[
                   Z=R+JY,\qquad \|R\|_2\le\sqrt{hm},               \tag{3}
\]
where \(J\) inserts each representative times \(I_m\) into the corresponding row block and \(Y\) is over \(U_K\).
Its width as a map inserting these blocks, and hence \(\|J\|\), are bounded by the fixed parameters.
An empty list is allowed.

### A system with a controlled output

Use \(P=I-DD^\dagger\).
We will construct a rectangular matrix \(C\) over \(\mathbb CK\) of bounded size and term count with
\[
 \begin{split}
        &\|CY\|_2\le B^{O(1)},\\
        &C y=0\text{ on columns over }U_K
                        \ \Longrightarrow\ L J y=0,\quad P J y=0.   \tag{4}
 \end{split}
\]
First split \(LJ\) by left \(K\)-cosets as in [C2161 (9)–(10)](Yin_C_A2161_v1.md#equations-on-the-second-subgroup), stacking the coefficient matrices over \(K\) into the first rows of \(C\).
The output of \(LJ\) on \(Y\) is \(F-LR\), of bounded trace Hilbert norm.
This squared norm equals the sum of the squared norms of the separate coefficient outputs by coset orthogonality.
For unbounded unknowns first cut \(Y\) on the right at singular level \(N\), using \(\mathbf1_{[0,N]}(|Y|)\) over \(K\).
Each cut only decreases the total squared norm and the projections increase to the identity.
Uniform squared norm bounds pass to the limit by lower semicontinuity under convergence in measure, by the strict count comparison of [C2159](Yin_C_A2159_v1.md#closure-in-measure) and layer integration.
The kernel implication follows by the same cuts.

If \(H\) is torsion-free abelian, choose a nonzero polynomial \(p\in\mathbb ZH\) with \(p P\) an integral matrix, of bounded term count and coefficient sum \(B^{O(1)}\) for both.
Indeed take a maximal independent list of columns \(D'\) of \(D\) over the fraction field, and set
\[
              p=\det((D')^*D'),\qquad
       p P=p I-D'\operatorname{adj}((D')^*D')(D')^* .
\]
The selected columns span the image module over the affiliated ring since they already span the columns over the field.
Their Gram determinant is nonzero by the torus representation, and determinant expansion gives the claimed bounds.
The empty list gives \(p=1\).
Apply the same coset splitting to \(p P J\) to obtain the remaining rows of \(C\).
The output on \(Y\) equals \(-p P R\) since \(P Z=0\), hence has norm \(\|\cdot\|_2\le B^{O(1)}\).
The kernel implication in (4) follows by cancellation of \(p\).
Here \(C_0=C\) is already integral.

### The finite intersection case

Assume now the second set of hypotheses.
For \(P J\) take the coefficient equations of [C2162 (6)–(7)](Yin_C_A2162_v1.md#the-finite-equations) as the remaining rows of \(C\).
The construction and the algebraic degree and height bounds in [C2162 (5)](Yin_C_A2162_v1.md#bounding-the-coefficients-of-a-complex-linear-relation) used for these rows apply to arbitrary \(D\).
In particular they do not require \(D\) to be injective.
The intersection orders are at most \(j\) by the index bound.
The implication for \(P J\) in (4) follows from the same tensor expansion.

We need a quantitative estimate on that expansion since the right side is now \(-P R\).
For one double coset \(H g K\) the first factors are the bounded columns \(P v_a\ell\) of C2162, with \(\ell\in L_g=H\cap g K g^{-1}\) and \(v_a\) individual coordinate columns times group labels.
Take a basis among them in the trace Hilbert space.
The least eigenvalue of its scalar Gram matrix is at least \(B^{-O(1)}\) if the list is nonempty.

To prove this, take the alternating tensor \(w\) of the corresponding **unprojected** basis inputs, whose number is \(l>0\).
Use the integral block \(U\) of the maps applying \(D\) in one slot on \(H^l\) as in C2162 (5).
Then \(Q=P^{\otimes l}\) is the complementary projection to its closed image.
The rank increase from \(U\) to \([U,w]\) is at least \(j^{-l}\) since \(Qw\ne0\), by the same direct power rank calculation there.
Write \(\delta=\|Qw\|_2\).
The matrix \([U,(I-Q)w]\) has the rank of \(U\), while the difference from \([U,w]\) has squared trace Hilbert norm \(\delta^2\).
At level \(a=\sqrt{2j^l}\,\delta\) the difference has strict upper count at most \(1/(2j^l)\).
Dropping its part above \(a\) and the matrix of rank \(\operatorname{rk}U\) leaves norm at most \(a\).
Thus the integral matrix \([U,w]\) has at least \(1/(2j^l)\) trace of positive singular values at most \(a\).
It has bounded size and term count and coefficient sum \(B^{O(1)}\).
By [C1271 (3)](Yin_C_A1271_v1.md#statement) its negative logarithmic integral in absolute value is \(O(\log B)\), using also the norm bound for the positive part.
This forces \(\delta\ge B^{-O(1)}\).
By expansion of the alternating sum, \(\delta^2\) is \(l!\) times the determinant of the scalar Gram of the projected basis, since inner products of tensors are products of the individual inner products.
Every basis vector has norm at most one, so the determinant bound proves the least eigenvalue estimate.

Use bounded right cuts of \(Y\) as above.
The groups of output terms of \(P J Y\) on different double cosets are orthogonal after the cut.
On a single double coset the tensor array of C2162 before basis expansion repeats each output coefficient exactly \(|L_g|\) times when read on \(H\times K\), since each point has that many decompositions.
Thus its squared Hilbert norm is \(|L_g|\) times the squared trace Hilbert norm of that output.
After basis expansion the tensor is the sum of the basis columns tensored with the outputs of the corresponding equations over \(K\).
The Gram lower bound controls the sum of their squared norms by \(B^{O(1)}\) times the squared norm of the tensor, also for multiple columns by summation.
An empty basis contributes no equations.
Summing and using \(P J Y=-P R\) before the cuts proves (4) on passage to the limit.
Now [the integral realization of C2162](Yin_C_A2162_v1.md#replacing-the-numbers-by-integral-matrices) gives \(C_0\) with the required budgets and
\[
                            b_C(t)\le b_{C_0}(B^{O(1)}t).
\]
The construction preserves the positive count inequality for a singular complex block as well, since the total rank is preserved under invertible changes of coordinates in the direct sum.

### Removing the undetermined part

Let \(Q_0=I-\pi_{\ker A}\).
Every column \(y\) of \(Y-C^\dagger C Y\) is killed by \(C\), so \(D D^\dagger J y=J y\) and \(A D^\dagger J y=L J y=0\) by (4).
Also \(\ker D\subseteq\ker A\), and \(Q_0 T=T\).
In particular \(Q_0 D^\dagger D T=T\).
Formula (3) therefore gives the exact identity
\[
        T=Q_0 D^\dagger [\,I,\ J\,]
               \operatorname{diag}(I,C^\dagger)\binom{R}{CY}.        \tag{5}
\]
The last column has trace Hilbert norm bounded by \(B^{O(1)}\), and \([\,I,\ J\,]\) has bounded operator norm.
Cut each relative inverse at singular value \(1/t\) and the last column at \(B^{c'}/t\) for \(c'\) large enough to dominate its trace Hilbert norm by \(B^{c'}\).
The total rank discarded is at most \(b_D(t)+b_C(t)+t^2\), by telescoping in the affiliated ring and using the second moment for the column.
The retained product has norm at most \(B^c/t^3\) for a fixed sufficiently large \(c\).
By [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values), the strict upper count of \(T\) at this last level is at most the discarded rank.
Use the reciprocal law on the positive supports and approach \(t\) from above as in C2161 (3) to obtain (2) including its upper endpoint.

Integrating (2) against \(dt/t\) gives
\[
     \int_0^1 b_A(t)\,\frac{dt}{t}
       \le 3\int_0^1(b_D(t)+b_{C_0}(t))\,\frac{dt}{t}+O(\log B),
\]
since all ranks are bounded and the extra logarithmic lengths are at most \(c\log B\) on either axis.
The positive logarithmic parts are \(O(\log B)\) by the coefficient bounds.
Apply C1271 (3) to \(D\) and when applicable to \(C_0\), using local indicability of torsion-free abelian groups in the first case.
This proves the logarithmic assertions with the indicated dependence, including the transfers to general \(K\) by using its own lower bounds for \(C_0\).
In the abelian power assertion apply the [minor argument of C2161](Yin_C_A2161_v1.md#size-integer-coefficients-and-powers) at the generic rank of each subgroup matrix.
Indeed the generic rank is attained almost everywhere since a nonzero maximal minor vanishes only on a Haar null set.
The smallest positive singular value there dominates the smallest singular value of the selected square minor by compression on both sides at equal rank.
Rank zero is immediate.
Thus at fixed budgets both counts on the right of (2) have uniform positive power bounds, proving the last assertion.
No unconditional membership in (1) is inferred.

## Current assessment

[Selected decision](#decision-reviewed-relative-inverses)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:32 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both sets of hypotheses for rectangular inputs of any rank, the uniform estimate (2) and the transfers of logarithmic and power bounds. |
| argument | [Argument](#argument) | Bounded pieces of the range projection, remaining coset variables, the uniform basis Gram bound using direct products, control of the second output and the exact reconstruction after killing the undetermined part. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Cuts and separation (5)–(8), finite coset lists, abelian clearing and positive count arguments. |
| dependency | [C2162](Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Coordinate bound (5) for arbitrary D, the direct power rank gap, coefficient equations on one double coset, and integral realization allowing singular blocks. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Bounded Fourier restriction (1) on an arbitrary bounded matrix, and passage to the limit in measure. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Integral logarithmic bound (3) at fixed support and bounded index, including on the finite direct power. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm truncations and reciprocal law on the two supports. |

### Decision reviewed-relative-inverses

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:36 |
| status | proved |
| reason | I accept the transfer at arbitrary rectangular rank. The actual relative inverse must satisfy (1). The projection removes exactly the undetermined part, and the Gram lower bound controls the coefficient equations uniformly without using the coloring constants in (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both sets of hypotheses for rectangular inputs of any rank, the uniform estimate (2) and the transfers of logarithmic and power bounds. |
| argument | [Argument](#argument) | Bounded pieces of the range projection, remaining coset variables, the uniform basis Gram bound using direct products, control of the second output and the exact reconstruction after killing the undetermined part. |
| dependency | [C2161](Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Cuts and separation (5)–(8), finite coset lists, abelian clearing and positive count arguments. |
| dependency | [C2162](Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Coordinate bound (5) for arbitrary D, the direct power rank gap, coefficient equations on one double coset, and integral realization allowing singular blocks. |
| dependency | [C2159](Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Bounded Fourier restriction (1) on an arbitrary bounded matrix, and passage to the limit in measure. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Integral logarithmic bound (3) at fixed support and bounded index, including on the finite direct power. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Rank and norm truncations and reciprocal law on the two supports. |
| review | [R2133](../audits/reviews/Yin_R_A2133_v1.md#finding) | Independent verification of the full statement and proof, including both subgroup alternatives, the norm estimates over the tensor product, the kernel elimination and the logarithmic consequences. |
