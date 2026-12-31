---
author: Yin
---

# One positive integral word polynomial with divergent logarithm at arbitrarily large prime orders

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I ask if the matrix construction of C2179 still works for just one integral group ring element.
The scalar step in C1114 uses involutions.
Here the same word works at every prime and the auxiliary column involves only two differences.
This also gives examples with no involutions for testing how much the multiplication of labels matters in C2629.

## Statement

Use left convolution, regular trace summed on matrix diagonals, \(b_T(u)\) for the trace on \(0<|T|\le u\), and \(\mathcal P\) for the logarithmic integral on those positive singular values, with no upper cutoff.
Fix \(0<\gamma<10^{-9}\).
There exist a single selfadjoint integral group ring element \(P\) on two formal generators and two-generated marked groups \(H_p\) for all primes \(p\) and \(H_\infty\), with the following properties.

* The marked groups converge to \(H_\infty\) as \(p\to\infty\).
  All finite subgroups of \(H_p\) are elementary abelian \(p\)-groups and \(H_p\) has an element of order \(p\).
  The limit is solvable and admits a two-sided invariant total order.
* Every evaluation \(P_p\), including \(P_\infty\), is positive and injective.
  For some fixed \(C,\alpha>0\) and \(c_p>0\) for each finite stage,
  \[
    \begin{split}
         b_{P_\infty}(u)&\le C u^\alpha,\\
         b_{P_p}(u)&\le C u^\alpha+C p^{-p-2}
                                     &&(0<u\le1),\\
         b_{P_p}(e^{-t})&\ge c_p t^{-1+\gamma}
                                     &&(t\text{ sufficiently large for }p).
    \end{split}                                                       \tag{1}
  \]
  Thus \(\mathcal P(P_p)=-\infty\) at every finite stage whereas \(\mathcal P(P_\infty)\ge0\).

* For **all** complex word matrices of given dimensions on a fixed word list, the full singular value distribution functions converge in supremum norm, uniformly over the coefficients.
  For every prime \(q\ne p\), integer \(j\ge1\) and square integral matrix \(A\) over \(H_p\),
  \[
               \mathrm t(A^{qj})\equiv\mathrm t(A^j)
                                         \pmod{q^{1+v_q(j)}} .         \tag{2}
  \]
  The limit has this property for every prime.
* One may instead choose a single **selfadjoint** integral polynomial \(Q\) on two generators with all collected support elements of infinite order at every stage, including the limit.
  It has all the conclusions except positivity, with possibly different constants in (1).

The scalar step applies to any positive injective integral matrix \(B\) of fixed order on an independent group.
For a padding to \(2^d\), \(d\ge1\), it produces a single positive injective integral element \(T\) over a direct product with \(d\) fixed auxiliary factors of the same type at each prime.
For the same words defining the construction at every prime we have
\[
                        b_T(8^d u)\ge p^{-d} b_B(u)
                                    \qquad(u>0).                     \tag{3}
\]
The lower comparison does not presuppose a spectral gap on any of the auxiliary spaces.

## Argument

### Two copies of the same output in separate coordinates

Use the group \(K_p=L_p\rtimes\langle g\rangle\) of C2179, where \(L_p=\mathbb Z^p/\mathbb Z(1,\ldots,1)\) with generators \(e_i\) written multiplicatively, and \(g\) has order \(p\) and shifts the indices by one.
Put \(h=e_0g\).
Both \(g,h\) have order \(p\), and \(g^{-1}h=e_{-1}\) has infinite order.
At infinity use the restricted free abelian lamp group over \(\mathbb Z\), with the infinite shift \(g\) and the same formula for \(h\).
The markings converge by C2179, since each fixed word eventually uses only a proper subset of the cyclic lamp positions and sees no wrapping of the interval of indices.

At each stage extend \(K_p\) by an infinite cyclic generator \(s\) satisfying \(s^{-1}a s=\alpha(a)\), where
\[
                        \alpha(g)=h,\qquad \alpha(e_i)=e_{i-1}.
\]
This respects the shift action since \(h\) acts on the lamps as \(g\) does, and respects the finite-stage order relation since \(h^p=1\).
It induces isomorphisms on the lamp subgroup and the quotient, hence is an automorphism.
Write \(J_p\) for the extension, also using \(p=\infty\).
It is marked by \(g,s\), since \(e_0=h g^{-1}\).
We have
\[
               \alpha(h)=e_{-1}h=g^{-1}h^2 .
\]
The extensions still converge in the marked sense.
Moving powers of \(s\) to one side only needs finitely many substitutions for each fixed word, and the inverse automorphism sends \(e_i\) to \(e_{i+1}\) and \(g\) to \(e_1^{-1}g\).
Every finite subgroup at a finite stage lies in \(K_p\) and embeds into its cyclic quotient, since \(L_p\) is torsion-free.
At infinity order the lamps by the first differing index, then order \(K_\infty\) using the shift exponent first and the lamps to break ties.
The order is invariant on both sides as shifting preserves the lamp order.
Since \(\alpha\) fixes the shift exponent and preserves the lamp order, extending by the exponent of \(s\) first preserves two-sided invariance.
This limit is solvable by the abelian successive quotients.

Over \(J_p\) use the column
\[
                    F_1=\binom{X}{Y},\qquad
                    X=1-g,\qquad Y=-g s^{-1}(1-h).
\]
Its kernel is zero since \(g^{-1}h\) has infinite order.
In fact
\[
                F_1^*F_1=|1-g|^2+|1-h|^2\ge\tfrac12 |1-g^{-1}h|^2.   \tag{4}
\]
The right side has the distribution of \(1-\cos t\) under uniform angle \(t\), by restriction to the infinite cyclic subgroup.
Hence \(b_{F_1^*F_1}(u)\le C_1\sqrt u\) for \(0<u\le1\), by spectral subspace comparison.

At finite \(p\) let \(E\) be the space fixed by \(h\), with trace dimension \(1/p\) by averaging over its cyclic subgroup.
For \(\xi\in E\),
\[
                  F_1\xi=\binom{X\xi}{0},\qquad
                  F_1 s\xi=\binom{0}{X\xi}.                          \tag{5}
\]
Indeed \(gs=sh\) and \(Y s=-g(1-g^{-1}h^2)=h^2-g\).
The map \(X\) is injective on \(E\) by (4).
We do not require \(E\) and \(sE\) to be orthogonal.

### The two spectral estimates for a scalar

Let \(B\) act on another group \(G\).
Pad by identities to \(\widetilde B\) of size \(2^d\), where \(d\ge1\).
Over \(G\times J_p^d\) put \(F=F_1^{\otimes d}\), using a separate direct factor for each column and the identity on the original group.
Use
\[
                               T=F^*\widetilde B F .
\]
This is one integral group ring element if \(B\) is integral.
It is positive injective for every positive injective \(B\), since \(F^*F\) is the tensor product of the positive injective factors in (4).
Also \(\|F\|^2\le8^d\).

At a finite prime let \(V\) be the spectral subspace of \(B\) for \((0,u]\), included with the padding coordinates zero.
Take vectors in \(V\otimes E^{\otimes d}\).
For address \(\omega\in\{0,1\}^d\), translate that component by \(\prod_i s_i^{\omega_i}\) in the auxiliary coordinates and sum into a single input.
Call this bounded map \(W\).
By (5), \(FW\) on this space acts by \(X^{\otimes d}\) on the auxiliary part and the identity on each address.
It is injective because the restrictions in each factor have zero kernel, as follows also by taking spectral cutoffs on their absolute values.
Thus the closure of the range of \(W\) on this subspace has trace dimension \(p^{-d}b_B(u)\) by polar decomposition, with all maps commuting with the right regular action.

For every \(v\) in this closure \(Fv\) still lies in \(V\) tensored with the auxiliary space.
Thus
\[
                        \langle Tv,v\rangle\le u\|Fv\|^2
                                              \le8^d u\|v\|^2 .
\]
This space has trivial intersection with the spectral space of \(T\) for \((8^du,\infty)\), proving (3).

For the upper estimate use \(0<u<v<1\).
On the spectral space of \(T\) for \((0,u]\), impose membership in the space of \(F^*F\) for \((v,\infty)\) and require the component of \(F\) in the spectral space of \(\widetilde B\) for \((0,u/v]\) to be zero.
The dimensions lost are at most \(b_{F^*F}(v)\) and \(b_B(u/v)\) respectively by the trace dimension inequality and polar decomposition, with no contribution from identity padding.
No nonzero vector remains, since the quadratic form would then be strictly above \(u\) times the squared input norm.
In the product distribution of \(F^*F\), a product at most \(v\) requires a factor at most \(v^{1/d}\).
Thus at all stages by (4),
\[
                 b_T(u)\le b_B(u/v)+ C_1 d\, v^{1/(2d)} .             \tag{6}
\]

### The same scalar words at every prime

Take the positive integral Gram matrix \(B\) of C2179 at distance \(N=p\) and its limit.
That construction uses six marks, one fixed order and word list for the prescribed \(\gamma\), finite subgroups elementary abelian of exponent dividing \(p\), and a solvable limit with a two-sided invariant order.
Indeed the limit is the indicated product of iterated restricted wreath products of free abelian groups by infinite cyclic groups, with the shift-first order used above.
It has the power estimate of C2179 (2) with no additive defect.
The corresponding upper estimate at a finite stage has the additive defect \(C_2 p^{-p-2}\), and the lower estimate of C2179 (1) holds with a positive constant allowed to depend on \(p\).

Use \(v=u^{d/(d+8)}\) in (6), giving exponent \(1/(2d+16)\) for \(0<u<1\).
At one use the unit trace.
For the lower estimate use (3) at \(u=e^{-t}8^{-d}\), replacing \(t\) by \(t+d\log 8\) in the matrix bound.
This proves (1) before the passage to two letters.
The fixed scalar word is a sum of squares in the integral group ring by the Gram construction.
The divergence of the logarithm follows by integrating the lower bound in \(t\), and the positive part is bounded by the fixed operator norm bound.

For the other assertion, first adjoin an independent infinite cyclic generator \(z\) and use
\[
                                     (z+z^{-1})T .
\]
This is selfadjoint and every support element has nonzero \(z\)-exponent.
The factor has absolute value \(2|\cos t|\) for an independent uniform angle and is injective.
Thus the positive singular mass at \(u\) is at least \(b_T(u/2)\) and at most \(b_T(\sqrt u)+C_3\sqrt u\) for \(0<u\le1\), by the two factors in the product distribution.
This gives the variant of (1) with a common smaller exponent for the two assertions.

### Two generators and all word lists

Use the finite-list construction of C2274 with the six marks replaced by the entire fixed list of marks of the direct product, including \(z\) for both assertions.
Its argument works for each fixed number of marks.
Here are the details to verify simultaneous realization and the order on the limit.
Let \(K\) be that direct product, with marks \(z_1,\ldots,z_l\).
Inside \(K^{\mathbb Z}\rtimes\langle a\rangle\) with \(a\) shifting sites up by one, take \(\Lambda\) generated by \(a\) and the step functions \(f_i\) equal to \(z_i\) at all nonnegative positions and trivial elsewhere.
In \(\Lambda^{(\mathbb Z)}\rtimes\langle b\rangle\) with the same shift convention let \(f\) take the value \(a\) at one and \(f_i\) at \(2^i\), with identity elsewhere.
Take the subgroup generated by \(b,f\).

With \([u,v]=uvu^{-1}v^{-1}\), each word
\[
                        [b^{-2^i} f b^{2^i}, b^{-1} f b]
\]
is supported at zero with entry \([f_i,a]\), itself supported at zero with entry \(z_i\).
This is because the positive differences of distinct powers of two including \(2^0\) are distinct by their powers of two and odd parts.
Hence the words recover the entire direct product in one coordinate and preserve the group trace by restriction to its right cosets.
In particular \(P\) and \(Q\) are fixed polynomials in the pair, independent of \(p\), and their spectral laws are preserved.
The torsion description follows since a finite subgroup projects trivially to the infinite cyclic shift at each step, and subgroups of products of elementary abelian \(p\)-groups are abelian of exponent dividing \(p\).
Existence of order \(p\) follows from the recovered copy.

For a fixed word in \(b,f\), move all shifts to the right in each of the two constructions.
At the outer level only a fixed finite set of coordinates is involved.
At the inner level a product of finitely many translated step functions is constant on the pieces cut out by their finitely many jumps.
Hence the test needs only finitely many word tests on the input marking and this list is independent of \(p\).
This proves marked convergence.
At infinity both steps preserve solvability and the two-sided order, since at each step the functions used have support bounded below and the order by the first differing entry is shift invariant.
Therefore the limit admits left Følner sets by the extension argument of C2274, and its complex group ring is a domain by the unique extreme product for two ordered supports.
Apply C2273 (1) and its singular and integral assertions for uniform convergence and nonnegativity in the limit.
The congruences (2) follow from the cyclic word proof of C2274 (2), which only needs absence of elements of order \(q\).

### Why the separate inputs matter

For an injective two-entry column \(F_1=(X,Y)^{\mathsf T}\), the two input spaces for outputs on the first and second axes are \(\ker Y\) and \(\ker X\).
Their intersection is zero, so if both have positive trace dimension each has dimension strictly between zero and one.
For a column of integral group ring elements on a torsion-free group this would already violate complex strong Atiyah, and C1114 would give a torsion-free integral matrix with divergent logarithm.
In the present construction \(X,Y\) have nullity \(1/p\) at the finite stages and zero in the limit.
The exact axis comparison therefore loses its input spaces in the limit.
Although \(Q_p\) uses only infinite-order elements in its support, the group can have torsion in products.
These examples settle neither torsion-free question.

## Current assessment

[Selected decision](#decision-reviewed-prime-scalars)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:18 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One positive scalar integral polynomial and an infinite-order support variant on two generators, prime-order torsion, marked convergence, uniform spectral cuts, congruences, logarithmic divergence and the general scalar estimate. |
| argument | [Argument](#argument) | Two translated subspaces of an injective column, the shared image on tensor powers, upper and lower spectral comparisons, solvable ordered limit and two-generator encoding. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Positive Gram template with (1) and (2) at N equal to the prime, endpoint groups and marked convergence. |
| dependency | [C2274](Yin_C_A2274_v1.md#passing-to-two-letters) | Two-generator placement, the extension argument for left Følner sets, limit order and cyclic word proof of the congruence. |
| dependency | [C2273](Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) | Uniform singular cuts and sign conclusion at the ordered amenable limit. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah implies the torsion-free matrix counterexample, and the earlier scalar step uses involutions. |
| support | [C2629](Yin_C_A2629_v1.md#decision-reviewed-cyclic-window) | Role of scalar inputs in the cyclic maximum test. |

### Decision reviewed-prime-scalars

| Field | Value |
| --- | --- |
| date | 2026-12-31T00:22 |
| status | proved |
| reason | The two axis outputs coincide on the required subspace, even though its translates need not be orthogonal. The independent check verified the lower and upper estimates, the limit and the two-generator realization. In the formal words take the Gram representative for \(P\) and \(zT+(zT)^*\) for \(Q\), equal to the displayed product on each direct product group. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | One positive scalar integral polynomial and an infinite-order support variant on two generators, prime-order torsion, marked convergence, uniform spectral cuts, congruences, logarithmic divergence and the general scalar estimate. |
| argument | [Argument](#argument) | Two translated subspaces of an injective column, the shared image on tensor powers, upper and lower spectral comparisons, solvable ordered limit and two-generator encoding. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Positive Gram template with (1) and (2) at N equal to the prime, endpoint groups and marked convergence. |
| dependency | [C2274](Yin_C_A2274_v1.md#passing-to-two-letters) | Two-generator placement, the extension argument for left Følner sets, limit order and cyclic word proof of the congruence. |
| dependency | [C2273](Yin_C_A2273_v1.md#decision-reviewed-uniform-cuts) | Uniform singular cuts and sign conclusion at the ordered amenable limit. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Failure of complex strong Atiyah implies the torsion-free matrix counterexample, and the earlier scalar step uses involutions. |
| support | [C2629](Yin_C_A2629_v1.md#decision-reviewed-cyclic-window) | Role of scalar inputs in the cyclic maximum test. |
| review | [R2618](../audits/reviews/Yin_R_A2618_v1.md#finding) | Both scalar polynomials, translation and tensor proof, spectral rates, ordered limit and two-generator construction, congruences and scope of the torsion-free consequence. |
