---
author: Yin
---

# Independent review of the obstruction to additive length for Laurent series modules

## Finding

At 2026-12-14T06:55 UTC I independently reviewed for Yin the entire [C569 v1 candidate](../../claims/Yin_C_A0569_v1.md#decision-initial) dated 2026-12-14T06:50 UTC.
Its unfiltered Git blob hash was `9bb2acb375fdd5bda4ce3a1bd9061e081a3bd47e`.
I worked in a separate agent context and took no part in developing the proof.
I received the locator, hash and scope without development dialogue, author defenses or prior findings on the candidate.
I formed my findings from the candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the mathematical inputs and the two cited passages on category and successive approximation before consulting supporting project reviews and a format example.

All three parts follow, including the case of an arbitrary subset of the permitted denominators.
The obstruction to a finite positive weight on \(M\) uses only two short exact sequences of finitely presented right modules killed by \(P\).
Both injections in (3) have nonclosed image by the rank bound in part 3.
For the first one the proof also exhibits a specific point of the closure outside the image.

### Fractions, reduction and separation

Projection to \(\mathbb Q\times\mathbb Z\) puts any torsion element in the free abelian kernel.
Integral translations act trivially on \(D\), so \(t_1\) and \(P\) are central.
The least degree of a product in \(S\) has a single contribution with nonzero coefficient, since the twist is an automorphism of \(D\).
The lifts \(2^rt_r\) respect addition, and reduction sends the carry \(U_1\) to one.
Evaluation at \(t_1=1/2\) on each right coefficient therefore gives kernel \(PS_m\) and quotient \(A_m\).
On the finite right \(D\)-space \(A_m\), left multiplication either has an inverse or has a nonzero kernel vector which persists at all larger stages.
This tests units even in the union.

The ring \(C\) is commutative and need not be central in \(S_m\).
Left multiplication is right \(C\)-linear, and a nonzero kernel column over its fraction field would yield one over \(C\) by clearing on the right.
The same multiplication matrices work over the fraction field because each twist extends and the total exponent of \(U_1\) in a triple product is independent of the grouping.
Clearing the right coefficients writes each nonzero element of \(F_m\) as \(ac^{-1}\) with \(a\in S_m\) and \(c\in C\) both nonzero.
Invertibility of \(L_a\) over the fraction field gives a right inverse to \(a\), which is also a left inverse by injectivity.
The inclusions preserve the products, so the union is a division ring of right fractions.

For \(m\mid n\) the block \(S_mU_r\) moves each matrix entry \(d\) to \(U_r^{-1}dU_r\), fixing the prime \(P\).
Thus the order of the determinant scales by \(n/m\), and \(L_P=PI_m\) gives the normalization in (5).
Reduction of \(L_s\) gives exactly the unit test above.
The inverse image \(\Delta\) of the unit group is multiplicatively closed and excludes zero.
For \(b\in\Delta\), the adjugate gives \(bx=a\det L_b\), with the determinant on the right and outside \(PC\).
Together with the domain property this proves the right denominator assertion.

All twists preserve \(C_{(P)}\), and the adjugate expresses each permitted inverse in the stage basis with coefficients in this local ring.
Conversely a common denominator of finitely many such coefficients can be taken in \(C\setminus PC\).
For any chosen subset of inverses the two maps
\[
                    S/PS\longrightarrow S'/PS'\longrightarrow A
\]
compose to the original isomorphism.
The first is onto because \(ba=1-Px\) gives \(b^{-1}=a+Pb^{-1}x\) for each adjoined inverse.
This also covers the empty subset and requires no Ore condition on the subset itself.
Coefficientwise lifting and division of kernel coefficients by \(P\) give the asserted series quotient.
For any one nonzero series coefficient, the minimum \(P\)-order in the localized basis is finite and unchanged on passage to a common higher stage, where the old basis vectors are still present.
Membership in \(P^jR\) forces this minimum to be at least \(j\), proving (6) without a common stage for the entire series.

### The counts and the ordinary logarithm

Translation by \(g\) of the distinct monomials in \(b_\lambda\) multiplies the sum by \(\lambda(g)\).
Consequently conjugation by \(b_\lambda\) multiplies \(U_{1/m}\) by \(\lambda(1/m+\mathbb Z)^{-1}\), permuting the linear factors of \(P\) transitively.
Their common value is \(v(P)/m\) because \(v\) vanishes on units.
For large \(m\) this lies strictly between zero and one.
For a nonunit residue, multiplying a nonzero right annihilator on the right by a suitable \(e_\chi\) leaves exactly \(a_\chi e_\chi\) in its left coefficient expansion.
The indicated lift satisfies \(h(1-zU)=a_\chi P/m\), also for \(m=1\).
Since \(sh\) is a nonzero multiple of \(P\), additivity and nonnegativity give \(v(s)\ge v(P)/m\).
This proves the inclusion (1) without imposing a condition on sums.

The numerator and denominator of each element of \(D^\times\) use a common free abelian subgroup of finite rank.
The Fourier symbol of Den09 differs from the left convolution symbol by inversion of characters, which preserves Haar probability.
The integrable logarithms of the two Laurent polynomials thus put the fraction and its reciprocal in the logarithmic ring.
Right multiplication by \(t_{-r_0}\) at the least degree \(r_0\) removes the group unit from the entire initial term and gives a polynomial in \(t_{1/m}\) with invertible constant.
C513 (2) applies with kernel \(K\), and the right cosets preserve the spectral law and trace in \(H\).
Both ordinary logarithms are finite, and their difference is nonnegative and additive because the entire initial terms multiply.
The polynomial \(1-2z\) has root \(1/2\) and leading coefficient of modulus two, giving \(\log 2\) with zero logarithm for the initial term.

### The two injections and the missing limit

With right coefficients, multiplication by \(\pi_i\) reads every Fourier coordinate on \(T_{n_i}\) once.
The complex Fourier matrix is invertible over \(D\), so each nonzero coefficient of a series is detected at some stage since every positive integer divides some factorial.
Character restriction in (7) refines one idempotent into \(m_i/m_j\) orthogonal ones for \(j\le i\).
The fractions occupied by all earlier output sets and the two new sets sum to at most \(1/4\).
The eigenvector identity gives \(b_\lambda e_\chi=e_{\lambda\chi}b_\lambda\), so each output projection isolates its designated summand with an invertible coefficient on the left.
This proves (8) even on elements outside the stage defining the operators.
Applying \(p_i,q_i\) separately to a relation of series now tests each coefficient against all \(\pi_i\), proving injectivity on \(M^2\).

Any relation between the two lifts reduces to zero in both input coordinates modulo \(P\).
Centrality and cancellation in the domain \(R\) give a new relation after division by \(P\), and iteration gives zero by (6).
The two nonzero lifts therefore have disjoint principal right ideals apart from zero, excluding the right Ore condition.
The cokernel of the first injection has one generator and the three relations \(P,\widetilde Y,\widetilde Z\) over \(R\).
Since \(P\) is central it kills the entire quotient.
The split sequence for \(M^2\) and the injection with this cokernel force \(2w(M)\le w(M)\), excluding finite strictly positive weight.

For the closure witness only input characters are excluded, occupying at most \(1/8\) of the stage \(m_{l^2}\).
The summands of \(w\) start at order at least \(l^2+1-l\), so the sum exists coefficientwise and is a limit of image points.
After multiplication by \(p_i\) and cancellation of \(u^i\), only \(l^2<i\) can contribute and their exponents \(-l\) are distinct.
For each \(l\) some \(V_i a_l\) is nonzero.
The corresponding coefficient would force \(x_{-l}\ne0\) in any preimage, contradicting the lower bound on its exponents.

### Closed images and finite truncations

For either coefficient ring, Cauchy sequences eventually agree below zero and stabilize below any fixed cutoff, giving completeness.
Surjectivity of \(R\to M\) makes right \(R\)-linear maps between powers of \(M\) right \(M\)-linear.
In both cases the finite matrix of a map has a common lower bound on its entry orders and is continuous.
Under (4) differences of image points tending to zero have preimage differences tending to zero, proving closedness by completeness.

For closed image \(I\) the relative closures of the shifted images of \(N_+^a\) cover the nonempty complete space \(I\).
The nested balls argument gives interior to one of them.
Shifting back and translating inside the additive subgroup puts \(I\cap u^cN_+^b\) in the closure of \(F(N_+^a)\).
At each step the error belongs to \(I\) and division by \(u\) returns it to this same neighborhood.
After \(j\) corrections the unscaled error lies in \(u^{c+j}N_+^b\), so the sum of corrections converges in \(N_+^a\) to an exact preimage.
For \(d=\operatorname{ord}_u(Fx)\), uniqueness then gives \(u^{c-d}x\in N_+^a\), exactly (4).

Replacing \(F\) by \(u^hF\) increases the allowed constant by \(h\), so we can take all entries in \(N_+\) and \(c\ge0\).
For an input polynomial of degree less than \(l\), vanishing through output degree \(l+c-1\) forces input order at least \(l\), hence zero input.
Only finitely many coefficients of the map occur in this test.
Over \(M\) restriction to one \(A_m\) compares right \(D\)-dimensions \(alm\) and \(b(l+c)m\).
For \(R\) take \(F_m\) containing all the coefficients of the truncation.
A nonzero kernel column over \(F_m\) could be cleared by a single nonzero right multiplier in \(C\), giving a forbidden nonzero kernel column with entries in \(S_m\subseteq S'\).
Thus \(al\le b(l+c)\) even though \(m\) may vary with \(l\), proving \(a\le b\).

### Scope and sources

The rational jump is convex for the specified order and the abelian quotient acts trivially on its degrees.
Divisibility excludes any nonzero homomorphism to \(\mathbb Z\).
All translations still act periodically on any equivariant quotient of \(K\).
A common exponent \(m\) forces each translation to act trivially by writing \(t_r=t_{r/m}^m\), so even two distinct basis elements cannot be separated this way.
For any finite input the inverse image of \(m^{-1}\mathbb Z\times\mathbb Z\) for a suitable \(m\) has only cyclic jumps in its quotient.
C568 therefore supplies the determinant bound there, and right cosets preserve the group trace and the omitted-zero logarithm in \(G\).
The failure concerns the unrestricted additive weight used in subquotient comparisons.
The argument leaves comparisons restricted by (4) and the general lower bounds of A0006 open.

I checked the project inputs at these uses and relied on the earlier findings below for their unchanged proofs.
I used the recorded Den09 and HS07 source inspections without a new audit of the originals.
I checked BHK18, arXiv v2, Theorem 1.1 on p. 2 and the proof of Hörmander's Theorem 2.4.1 on pp. 41–42 directly.
The former identifies the complete metric space argument given locally.
The latter supplies the successive approximation method, with additive subgroups and powers of \(u\) here supplying the required neighborhoods and dilations.
No Fréchet space hypothesis is used.
I found no unresolved dependency or attribution issue within this scope.
I did not assess novelty or review completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0569_v1.md#decision-initial) | The open decision of 2026-12-14T06:50 UTC and all selected inputs at their actual uses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0569_v1.md#statement) | All three parts, including the quantifiers on counts, subsets of denominators, weights and injective maps. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0569_v1.md#argument) | Whole proof of (1)–(8), the explicit closure witness, both finite truncations and the scope of the example. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Ordinary logarithms, subgroup inclusions and (2) there as in [R456](Yin_R_A0456_v1.md#finding). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, inversion and multiplicativity for the group trace in C513. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Laurent polynomial integrability, one-variable evaluation and [Fourier conventions](../literature/Den09/Yin_U001.md#group-fourier-convention). |
| [Finding](#finding) | [C568](../../claims/Yin_C_A0568_v1.md#decision-reviewed-abelian-kernel) | The alternatives at each jump and the determinant bound on the subgroup with cyclic jumps as in [R513](Yin_R_A0513_v1.md#finding). |
| [Finding](#finding) | [C568 example](../../claims/Yin_C_A0568_v1.md#scope-of-the-action-hypothesis) | Translation eigenvectors, conjugation sign and the change of central factor. |
| [Finding](#finding) | [C549](../../claims/Yin_C_A0549_v1.md#use-in-ordered-series) | Comparison with the weight from the integer counts under its own hypotheses. |
| [Finding](#finding) | [C525](../../claims/Yin_C_A0525_v1.md#the-relative-index-of-a-full-matrix) | Use of subquotients in the relative index argument as motivation. |
| [Finding](#finding) | [BHK18](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) | Theorem 1.1 for the countable closed cover of the complete image. |
| [Finding](#finding) | [Hörmander](../../literature/pdf/Hor89.pdf#page=49) | Proof of Theorem 2.4.1 on pp. 41–42 for the method of successive approximation. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the obstruction for the lower-bound questions. |
