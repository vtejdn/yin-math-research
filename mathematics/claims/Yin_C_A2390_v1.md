---
author: Yin
---

# The exponent of a sequence space from the ring of operators

On 29 December 2026 UTC I tested [the Banach space question of A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) along [S116](../strategies/Yin_S_A0116.md#route).
In general a Banach norm is additional information.
In the following family the existence of even one arrow between two base spectra forces the exponents to agree.
The proof also identifies the cost of representing finite matrices on a Hilbert space and gives all unital arrows up to conjugacy at finite exponents.

## Statement

Let \(X_p=\ell^p(\mathbb N,\mathbb C)\), \(1\le p\le\infty\), and \(B_p=\mathcal B(X_p)\), the ring of all bounded complex-linear operators.
Use \(1/\infty=0\).
Here a ring map need only be additive and multiplicative.
A base arrow in [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) still corresponds contravariantly to a **unital** ring map.
We use no marked norms, scalars or involutions on its two spectra.

1. Every ring map from \(B_p\) into any real or complex normed algebra with submultiplicative norm is bounded and real-linear.
   Every nonzero ring map \(B_p\to B_q\) is injective and forces \(p=q\).
   Thus between two of these base spectra there is an arrow exactly for equal exponents.
2. With the operator norm of \(\ell^p_n\) on \(M_n(\mathbb C)\), the least norm of a nonzero ring map to the operators on a complex Hilbert space, allowing the space to vary, is
   \[
                         n^{|1/p-1/2|}.
   \]
   Here we take the supremum of the image norms on the unit ball, possibly infinite.
   A nonzero ring map from \(B_p\) to Hilbert space operators exists exactly for \(p=2\), even allowing nonseparable target spaces.
   In particular the involutive Banach algebra \(B_p\oplus\overline{B_p}^{\,\mathrm{op}}\) with the maximum norm and exchange involution has no state for any \(p\), and has a bounded Krein representation exactly for \(p=2\).
   The bar denotes conjugate scalars.
3. For \(p<\infty\) the unital ring endomorphisms of \(B_p\) up to conjugacy by invertible operators on \(X_p\) correspond bijectively to pairs
   \[
        (m_+,m_-)\in(\mathbb N_0\cup\{\aleph_0\})^2
                      \setminus\{(0,0)\}.
   \]
   The model acts by \(T\) on \(m_+\) copies of \(X_p\) and by \(\bar T\) on \(m_-\) copies, in their \(\ell^p\) sum.
   Here \(\bar T\) is conjugation by coordinatewise complex conjugation.
   Composition multiplies multiplicities by counting ordered pairs of copies and multiplying signs.
4. For every \(p\), including \(\infty\), the ring automorphisms up to the same conjugacy are the identity and \(T\mapsto\bar T\).

## Argument

### Automatic real-linearity

Fix pairwise disjoint infinite coordinate sets and choose the coordinate insertions \(U_j:X_p\to X_p\) and corresponding restrictions \(V_j\), so \(V_jU_j=I\).
For any contractions \(T_j\) on \(X_p\) there is one contraction \(T\) acting blockwise by these operators, with \(V_jTU_j=T_j\).
This formula also works at infinity, defining the output separately on each block.
For a ring map \(\rho\) unbounded on the unit ball, we could choose the \(T_j\) with
\[
             \|\rho(T_j)\|>
                   j\max(1,\|\rho(V_j)\|\|\rho(U_j)\|).
\]
The corresponding \(T\) would satisfy \(\|\rho(T)\|>j\) for all \(j\).
Boundedness on the ball and additivity imply continuity at zero by integer scaling, and rational linearity extends to real linearity.
For comparison, [Laustsen, slides 14–15](../audits/literature/Lau22/readme.md#yin) states Johnson's automatic continuity result for algebra homomorphisms from operators on a space isomorphic to its square.

### A bound for signed sums

For complex numbers \(b_j\) and independent equiprobable signs \(\varepsilon_j\) put \(Z=\sum_j\varepsilon_j b_j\) and \(d=(\sum_j|b_j|^2)^{1/2}\), with finite sums.
Expansion gives \(\mathbb E|Z|^2=d^2\) and \(\mathbb E|Z|^4\le 3d^4\) by the three pairings of four positions.
Hölder's inequality applied to \(|Z|^{2/3}|Z|^{4/3}\) gives
\[
                        \mathbb E|Z|\ge d/\sqrt3 .
 \tag{1}
\]
Consequently if \(f_j\in X_\infty^*\) satisfy \(\|\sum_j\varepsilon_j f_j\|\le C\) for all signs, then
\[
                       \sum_j\|f_j\|^2\le3 C^2 .
 \tag{2}
\]
Indeed on every finite partition \(\mathcal P\) of \(\mathbb N\) one has \(\sum_{D\in\mathcal P}|f(1_D)|\le\|f\|\) by choosing phases.
One common partition approximates the norms of any finite list of functionals from below by these sums to any given accuracy.
Approximate a near norming vector for each functional uniformly by a finite-valued vector in the unit ball and refine their partitions.
Now
\[
 \left(\sum_j\left(\sum_D |f_j(1_D)|\right)^2\right)^{1/2}
 \le\sum_D\left(\sum_j |f_j(1_D)|^2\right)^{1/2}
 \le \sqrt3\,\mathbb E\sum_D
                      \left|\sum_j\varepsilon_j f_j(1_D)\right|
 \le\sqrt3\,C .
\]
This proves (2) without countable additivity assumptions.
In particular a family with the bound on all finite signed sums has at most countably many nonzero members.

### The kernel dichotomy

For a nonzero ring map \(\rho:B_p\to\mathcal B(Y)\) with a nonzero kernel, every finite rank operator belongs to the kernel.
Indeed by sandwiching one nonzero member of the ideal between rank-one operators one gets any rank-one operator.
Choose an uncountable family of infinite subsets \(A\subseteq\mathbb N\) with pairwise finite intersections, using the sets of finite prefixes of distinct infinite binary strings under some enumeration of finite strings.
Write \(P_A\) for the corresponding coordinate projection.
Then \(Q_A=\rho(P_A)\) is a nonzero idempotent since \(V_A P_A U_A=I\) for the associated coordinate maps, and \(\rho(I)\ne0\).
Two distinct \(Q_A\) annihilate each other.
Every finite signed sum has norm bounded by \(\|\rho\|\) because we can delete all overlaps in the finite family without changing the images.

If \(Y\) is separable this is impossible.
Choose one unit vector in each range.
Two such vectors are at distance at least \(1/\|\rho\|\) by applying the first projection.
Compare [Horváth and Tarcsay, Propositions 3.5 and 3.8](../audits/literature/HT20/readme.md#yin), for the almost disjoint argument for continuous algebra representations on separable spaces.
If \(Y=X_\infty\), apply (2) to \(f_A=\delta_k Q_A\) with each coordinate functional \(\delta_k\).
For every \(k\) only countably many can be nonzero.
The countably many coordinates separate vectors, again a contradiction.
This proves injectivity for \(Y=X_q\) at every \(q\).

### Recovering the exponent

Let \(\rho:B_p\to B_q\) be nonzero.
Write \(E_{ij}=e_i\otimes\delta_j\) for the matrix units, and take a unit vector \(v\) fixed by \(\rho(E_{11})\).
Use a bounded real-linear functional \(F\) on \(X_q\) with \(F(v)=1\).
We obtain a bounded real-linear embedding with bounded left inverse
\[
  S:\ell^p(\mathbb N,\mathbb R)\longrightarrow X_q,\qquad
  S(x)=\rho(x\otimes\delta_1)v,\qquad
  R(y)_i=F(\rho(E_{1i})y).
\]
In fact \(RS=I\) by the matrix relations and real-linearity.
For a real finitely supported row \(a\),
\[
             \Big|\sum_i a_i R(y)_i\Big|
          \le\|F\|\,\|\rho\|\,\|a\|_{p'}\|y\|,
\]
where \(1/p+1/p'=1\).
Testing finite initial segments gives the claimed boundedness even at both endpoints.

For \(q<\infty\), separability excludes \(p=\infty\).
For finite \(p\) take a coordinatewise convergent subsequence of the bounded sequence \(S(e_i)\), by diagonal selection.
Differences of successive disjoint pairs converge coordinatewise to zero and their norms are uniformly bounded above and away from zero.
Select a further subsequence approximated by vectors on disjoint finite intervals, with errors summable and individually less than half the lower bound.
Indeed after choosing an interval endpoint take the next difference small on the preceding coordinates and then cut off its tail.
The first \(n\) selected differences have sum of norm comparable to \(n^{1/q}\) for large \(n\), by the disjoint approximation and the summable error.
The embedding makes the norm comparable to \((2n)^{1/p}\).
This gives \(p=q\).

Suppose instead \(q=\infty\) and \(p<\infty\).
Real and imaginary parts identify \(X_\infty\) over the reals with a real sequence sup space up to a factor \(\sqrt2\).
Restriction and projection onto the first \(n\) coordinates give factorizations of the real identity on \(\ell^p_n\) through this sup space with uniformly bounded factors.
The rows of the first factor lie in a bounded subset of the finite-dimensional dual.
Replace each row by a representative within \(\eta\) from a finite net, so the operator error is at most \(\eta\).
Repeated identical rows factor through a finite sup space by an isometric repetition map, discarding unused rows.
Choosing \(\eta\) sufficiently small we thus obtain
\[
 U:\ell^p_n\to\ell^\infty_m,\qquad
 V:\ell^\infty_m\to\ell^p_n,\qquad
 \|VU-I\|\le1/2
\]
over the reals with uniformly bounded norms.

For columns \(z_j=Ve_j\), sign averaging over \(\varepsilon\in\{-1,1\}^n\) gives
\[
  \sum_j\|z_j\|_2\le\sqrt3\,\mathbb E\|V'\varepsilon\|_1
                          \le\sqrt3\,\|V\|n^{1/p'}
\]
by (1), with \(V'\) the transpose.
Testing the diagonal and using the rows of \(U\) gives
\[
 \frac n2\le\operatorname{tr}(VU)
       \le\|U\|\sum_j\|z_j\|_p
       \le\sqrt3\,\|U\|\|V\| n^{1/p'+\max(1/p-1/2,0)} .
\]
This would bound \(n^{\min(1/p,1/2)}\) uniformly.
It finishes the separation, and the identity supplies the equal-exponent arrow.

### Sharp Hilbert space cost

Any nonzero ring map \(\sigma:M_n(\mathbb C)\to\mathcal B(H)\) is injective by simplicity.
We may suppose its norm \(K\) is finite, hence it is real-linear by the first continuity argument after the blocking step.
Take a nonzero \(v=\sigma(E_{11})v\) and put \(v_i=\sigma(E_{i1})v\).
None vanishes.
The mean of \(\|\sum_i\varepsilon_i v_i\|^2\) is \(\sum_i\|v_i\|^2\).

For \(p\le2\) choose \(j\) maximizing \(\|v_j\|\) and signs giving a norm at most \(\sqrt n\|v_j\|\).
The row \(\sum_i\varepsilon_i E_{ji}\) of norm \(n^{1-1/p}\) sends this signed sum under \(\sigma\) to \(n v_j\).
This gives \(K\ge n^{1/p-1/2}\).
For \(p\ge2\) take \(j\) minimizing \(\|v_j\|\) and signs giving a norm at least \(\sqrt n\|v_j\|\).
The column \(\sum_i\varepsilon_i E_{ij}\) of norm \(n^{1/p}\) sends \(v_j\) to that signed sum, giving \(K\ge n^{1/2-1/p}\).
Ordinary action on \(\ell^2_n\) has at most the claimed norm by comparing the two vector norms in both directions.
For every \(n\), \(B_p\) contains a unital isometric copy of this \(p\)-normed matrix algebra by acting identically on each of countably many \(n\)-element blocks.
A nonzero ring map on \(B_p\) has nonzero restriction to each such algebra.
The uniform bound from automatic continuity proves the Hilbert space assertion.

In the algebra with exchange involution \((a,\bar b)^*=(b,\bar a)\) the square of \((I,\overline{-I})\) in the sense \(x^*x\) is \(-1\), excluding a state.
Any nonzero Hilbert space representation of the underlying algebra gives a nonzero ring map from \(B_p\), using the first summand or taking the Hilbert space adjoint on the second summand after \(b\mapsto(0,\bar b)\).
Conversely at \(p=2\) the action \((a,\bar b)\mapsto a\oplus b^\dagger\) with the exchange symmetry is a faithful bounded Krein representation in the sense of [C2388](Yin_C_A2388_v1.md#decision-reviewed-bounded-krein).

### Multiplicities at finite exponents

For a unital endomorphism \(\rho\), the operator \(\rho(\mathrm i I)\) commutes with the image and has square \(-I\).
Its spectral idempotents \((I\mp\mathrm i\rho(\mathrm i I))/2\) give complementary closed complex subspaces.
On the plus part the action is complex-linear in \(T\), on the minus part conjugate-linear.
On the latter replace \(T\) by \(\bar T\) to obtain a complex-linear representation.
The splitting works for all \(p\).
For \(p<\infty\), let \(Y\subseteq X_p\) be either nonzero summand and \(\pi\) its resulting complex-linear unital representation of norm \(C\).
Let \(Z=\pi(E_{11})Y\), a nonzero complemented subspace of \(X_p\).

The closed linear span of \(\pi(F)Y\) over finite rank \(F\) equals \(Y\).
It is invariant, and the quotient would otherwise be a nonzero separable unital representation killing the finite ranks, excluded by the kernel argument.
Write \(U_i=\pi(E_{i1})|_Z\).
The finite sums \(W(z)=\sum_i U_i z_i\), \(z_i\in Z\), are dense in \(Y\).
Indeed approximate \(x\) in each rank-one operator \(x\otimes f\) by finite support.
The operator \(e_i\otimes f\) is \(E_{i1}(e_1\otimes f)\), with the second factor fixed on the left by \(E_{11}\).
This argument includes \(p=1\).

We show
\[
  \frac1{2C^2}\left(\sum_i\|z_i\|^p\right)^{1/p}
   \le \|W(z)\| \le 2C^2\left(\sum_i\|z_i\|^p\right)^{1/p}
 \tag{3}
\]
for each finite list.
For fixed \(i\) the sequence \(U_j z_i\) is bounded in \(X_p\).
For distinct \(j,k\) its difference has norm at most \(2C\|z_i\|\) and at least \(\|z_i\|/C\) by applying \(\pi(E_{1j})\).
Given any \(\eta>0\), for each \(i\) in turn choose two new indices \(j_i,k_i\) so that the differences
\[
               d_i=(U_{j_i}-U_{k_i})z_i
\]
are within errors summing to less than \(\eta\) of vectors supported on mutually disjoint intervals.
At each step the old initial coordinates admit arbitrarily close pairs by finite-dimensional boundedness.
After choosing a pair truncate its tail and continue past that endpoint.
Thus \(\|\sum d_i\|\) differs from \((\sum\|d_i\|^p)^{1/p}\) by at most \(2\eta\).

On \(X_p\) take the operator sending the listed \(e_i\) to \(e_{j_i}-e_{k_i}\), zero elsewhere, of norm at most two.
The reverse coordinate selection sending \(e_{j_i}\) to \(e_i\) and killing the other coordinates has norm one.
Their images send \(W(z)\) to the sum of the \(d_i\) and that sum back to \(W(z)\), respectively.
Let \(\eta\) tend to zero to obtain (3).
Thus \(W:\ell^p(Z)\to Y\) is a bounded isomorphism by completeness and density.
Under \(W\) the action of \(T\) on a vector supported at coordinate \(i\) with entry \(z\) gives the sequence \(((T e_i)_j z)_j\).
Indeed \(TE_{i1}=(Te_i)\otimes\delta_1\) is approximated in operator norm by truncating \(Te_i\).

If \(Z\) is finite-dimensional, identify it with \(\ell^p_m\) by a bounded isomorphism.
Otherwise \(Z\simeq X_p\).
For this classical decomposition compare [Schlumprecht, §5.4](../audits/literature/Sch23/readme.md#yin), Theorem 5.4.2 and pp. 130–133, using **infinite-dimensional** complemented subspaces throughout the primeness assertion.
Without that qualification in Definition 5.4.1 on p. 130 the first coordinate alone would refute it.
Here are the details we need.

Choose unit vectors \(x_j\in Z\) vanishing up to the preceding endpoint and approximate each by a normalized finite block \(u_j\) on the next interval with \(\sum_j\|x_j-u_j\|<1/2\).
Infinite dimension supplies a nonzero vector in every kernel of an initial restriction.
The closed block span is an isometric complemented \(X_p\), by the norm-one projections on each block using norming functionals \(h_j\) supported there.
The operator \(I+\sum_j(x_j-u_j)\otimes h_j\) on \(X_p\) is invertible by the geometric series and sends \(u_j\) to \(x_j\).
Hence \(Z\simeq X_p\oplus L\) with \(L\) complemented in \(X_p\), by restricting the resulting projection to \(Z\).
If \(X_p\simeq L\oplus L'\), then
\[
             X_p\simeq\ell^p(X_p)\simeq\ell^p(L)\oplus\ell^p(L')
                         \simeq L\oplus X_p .
\]
This proves the assertion.

In both cases change coordinates in \(Z\) by the same isomorphism at every index and exchange the two countable or finite summation indices as appropriate.
The action computed above is exactly the claimed number of copies of \(T\), or of \(\bar T\) when the preliminary conjugation is undone.
Conversely all indicated sums are bounded representations on a space isometric to \(X_p\) by enumeration.
The two multiplicities are intrinsic as the dimensions of the two first matrix unit ranges, recording every infinite-dimensional range as countably many copies.
Conjugacy preserves these ranges up to isomorphism.
The composition rule follows by taking the outer copies of the inner action and observing that entrywise conjugation switches signs.
Conjugating either unital endomorphism only conjugates the composite, since invertibles map to invertibles.

### Automorphisms including the endpoint

For a ring automorphism the splitting by \(\rho(\mathrm i I)\) has just one nonzero part because only scalar operators commute with all the rank-one operators.
Reduce to a complex-linear automorphism by the same conjugation of the input if necessary.
The image \(P=\rho(E_{11})\) has rank one since \(P B_p P=\mathbb C P\), and every bounded operator on \(P X_p\) extends by first applying \(P\).
Choose \(v=Pv\ne0\).
The bounded linear operator
\[
                     D x=\rho(x\otimes\delta_1)v
\]
is injective since \(\rho(e_1\otimes f)Dx=f(x)v\) for all \(f\).
It is onto since each vector is \(T v\) for some \(T\) and \(\rho^{-1}(T)E_{11}\) has the required column form.
Its inverse is bounded, also seen by taking the supremum of the last row test over unit \(f\).
The identity \(DT=\rho(T)D\) proves the result.
The two possibilities differ on \(\mathrm i I\).

## Current assessment

[Selected decision](#decision-reviewed-sequence-space-arrows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:01 |
| status | open |
| reason | The sequence space tests for base arrows, including the endpoint estimates and the finite-exponent classification, await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Automatic boundedness, detection of the exponent, Hilbert norms, finite-exponent endomorphisms and all automorphisms. |
| argument | [Argument](#argument) | Blocking, separated idempotents, estimates at infinity, sign tests and multiplicity spaces. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Contravariant correspondence between unital ring maps and base arrows. |
| dependency | [C2388](Yin_C_A2388_v1.md#decision-reviewed-bounded-krein) | Bounded Krein representation convention for the algebra with exchange involution. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Basic bounded operators, completeness and norming functionals. |
| support | [Lau22](../audits/literature/Lau22/readme.md#yin) | Comparison to algebra homomorphisms in Johnson's theorem on slide 15. |
| support | [HT20](../audits/literature/HT20/readme.md#yin) | Separable version of the idempotent argument in Propositions 3.5 and 3.8. |
| support | [Sch23](../audits/literature/Sch23/readme.md#yin) | Theorem 5.4.2 with the necessary infinite dimension condition and the decomposition argument in Section 5.4. |

### Decision reviewed-sequence-space-arrows

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:07 |
| status | proved |
| reason | I accept the recovery of the exponent by base arrows, the exact finite Hilbert cost and the conjugacy classifications at their stated scopes. The endpoint arguments use finite partitions and finite rows without a density assertion for finitely supported vectors at infinity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Automatic boundedness, detection of the exponent, Hilbert norms, finite-exponent endomorphisms and all automorphisms. |
| argument | [Argument](#argument) | Blocking, separated idempotents, estimates at infinity, sign tests and multiplicity spaces. |
| dependency | [C2346](Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Contravariant correspondence between unital ring maps and base arrows. |
| dependency | [C2388](Yin_C_A2388_v1.md#decision-reviewed-bounded-krein) | Bounded Krein representation convention for the algebra with exchange involution. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Basic bounded operators, completeness and norming functionals. |
| support | [Lau22](../audits/literature/Lau22/readme.md#yin) | Comparison to algebra homomorphisms in Johnson's theorem on slide 15. |
| support | [HT20](../audits/literature/HT20/readme.md#yin) | Separable version of the idempotent argument in Propositions 3.5 and 3.8. |
| support | [Sch23](../audits/literature/Sch23/readme.md#yin) | Theorem 5.4.2 with the necessary infinite dimension condition and the decomposition argument in Section 5.4. |
| dependency | [C2351](Yin_C_A2351_v1.md#decision-reviewed-central-order-and-state-tests) | State convention in the exchange example. |
| review | [R2360](../audits/reviews/Yin_R_A2360_v1.md#finding) | Independent verification of all assertions, including the two endpoints, finite-exponent multiplicities, exchange involution and the additional comparisons to Sch23 Lemma 5.3.3 and HT20 Proposition 4.4. |
