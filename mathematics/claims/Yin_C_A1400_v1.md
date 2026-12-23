---
author: Yin
---
# A scalar rank dichotomy and scalar tests for logarithmic integrability

A single nonzero complex group-ring element with nontrivial regular kernel on a torsion-free group supplies a way to compress matrices of any size to single integral group-ring elements.
On one side of the dimension threshold the compression preserves ranks up to a known factor.
On the other side it preserves injectivity and retains nearly the full normalized lower spectral tail.

I developed this argument for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0002](../tasks/Yin_T_A0002_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Use the left regular representation, its group trace and the unnormalized matrix trace.
Write \(r(T)\) for rank and \(b_T(u)=\operatorname{Tr}\mathbf1_{(0,u]}(|T|)\).
Call a nonzero scalar \(x\in\mathbb CG\) with \(r(x)<1\) a scalar defect.
Throughout, \(G\) is torsion-free unless otherwise specified.
A scalar square means \(c^*c\) with a single integral group-ring element \(c\).

### The range of ranks

The ranks of all complex group-ring scalars over all torsion-free groups form either \(\{0,1\}\) or the entire interval \([0,1]\).
The same set is obtained using only integral scalar squares on two-generator groups without nontrivial finite-dimensional linear representations over any field.
If there is any scalar defect, the interval occurs and the following hold.

* For each \(0<\epsilon<1\) a single scalar square over the integral group ring of the free group on two letters, of augmentation zero, attains every rank in \(\{0\}\cup[\epsilon,1]\) on generating pairs of groups as above.
  The exclusion of a neighborhood of zero is necessary for any fixed expression.
* Every prescribed countable set of ranks in \([0,1]\) occurs on one such group, allowing the scalar square to vary.
* If the initial defect occurs on a finitely presented group, the ranks of scalar squares on finitely presented groups of the indicated kind are dense in \([0,1]\).

### A scalar with a divergent logarithm

Suppose there is any scalar defect.
For every \(0<\gamma<10^{-9}\) there is an injective scalar square \(B\) of augmentation zero on a two-generator group of the indicated kind satisfying
\[
                       b_B(e^{-t})\ge c t^{-1+\gamma}                \tag{1}
\]
for some \(c>0\) and all sufficiently large \(t\).
One can require finite presentation if the defect occurs on a finitely presented group.

Fix a finitely presented torsion-free group \(U\) containing all finitely presented torsion-free groups, as in [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group).
For any fixed \(p>1-10^{-9}\), suppose that each injective scalar square of augmentation zero on \(U\) satisfies
\[
               \int_{(0,1]}|\log t|^p\,d\sigma_B(t)<\infty,        \tag{2}
\]
where \(\sigma_B\) is the spectral measure.
Then there are no scalar defects on finitely presented torsion-free groups, and **every** torsion-free group has a complex group algebra without zero divisors.
This includes the amenable question A0002.
In particular one can take \(p=1\), the individual determinant-class test.

### A scalar quantile

Define
\[
    \kappa_s=\sup_{R\ge1}\lim_{u\downarrow0}\sup_B b_B(u),
\]
where \(B\) runs through the injective scalar squares of augmentation zero on \(U\) with sum of absolute coefficients at most \(R\).
An empty supremum here is zero.
Then \(\kappa_s\) is zero or one, and is zero exactly when every complex scalar word has continuous rank on the spaces of marked torsion-free groups.
If there is a scalar defect on a finitely presented group, this last continuity condition is equivalent to continuity for all complex matrices.
If \(\kappa_s=1\), then for every \(\alpha<1\) some fixed scalar square of augmentation zero has injective evaluations on tuples in \(U\) with more than mass \(\alpha\) arbitrarily close to zero.

Together, (2) and \(\kappa_s=0\) exclude scalar defects on all torsion-free groups.
In these consequences one may require of \(U\) the additional properties of the [two-generator universal group in C561](Yin_C_A0561_v1.md#the-two-universal-groups).
These statements leave open whether a matrix rank failure alone gives a scalar defect.

### The two determinant questions for scalars

For integral scalars, individual finiteness of the omitted-zero logarithm \(\mathcal P\) is equivalent to individual finiteness on injective scalar squares on the indicated two-generator groups.
This holds separately over the finitely presented class.
Uniform lower bounds on \(\mathcal P\) at each bounded sum of absolute coefficients over all torsion-free groups are equivalent to such bounds on injective scalar squares on \(U\).
Here one may impose augmentation zero in the restricted tests.

## Argument

### Small positive ranks

A defect already occurs on a finitely generated subgroup, by restricting to the support.
In the finitely presented case we keep the whole starting group.
All passages to overgroups preserve the full spectral measures by right coset decomposition.
If \(x\) has support \(g_1,\ldots,g_s\) and kernel projection \(e\), then the vectors \(g_i e\) in the group von Neumann algebra are linearly dependent.
As in [C96](Yin_C_A0096_v1.md#argument), alternate the tensor product of the \(g_i\) over all permutations with their signs.
The resulting \(a\in\mathbb Z[G^s]\) is nonzero by distinctness of the tuples and kills \(e^{\otimes s}\).
Here \(s\ge2\), so \(a\) has augmentation zero.
Thus \(a^*a\) has rank \(r_0\in(0,1)\).

Take the tensor power of \(a^*a\) of any order \(l\ge1\), on an ordinary direct power of the group.
Sum \(m\ge1\) copies on distinct factors of a free product.
This gives a positive integral scalar \(h\) of augmentation zero with
\[
                       r(h)=\min(1,m r_0^l).
\]
Indeed, ranks multiply on direct products and the kernel of a sum of positive elements is the meet of the kernels.
The free projection intersection formula gives the displayed rank, as in [C124](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators).
The possible ranks are dense in \([0,1]\).
Squaring \(h\) keeps the rank.
All the groups constructed so far are finitely generated and preserve finite presentability when available.
Free products preserve torsion-freeness by normal form.
We can always finish a construction by the [embedding of C561](Yin_C_A0561_v1.md#statement), which also preserves finite presentability and gives the asserted two-generator and representation properties.

### Compression on both sides of the threshold

Let \(\rho=r(h)\), \(P=\mathbf1_{(0,\infty)}(h)\), and let \(K\) be the group supporting \(h\).
In \(K*F_n\) with fresh free generators \(g_i\), take the integral \(n\)-by-one column \(Y\) with entries \(h g_i\).
Write \(Q\) for the projection onto its closed range.
Then
\[
        Q\le P^{\oplus n},\qquad \operatorname{Tr}Q=\min(1,n\rho)
\]
by applying the same free sum formula to \(Y^*Y\), since the conjugate groups generate their free product.
Given any integral square matrix \(T\) of size \(n\) on an independent group \(H\), form the direct product \((K*F_n)\times H\) and put
\[
                D=Y^*T^*T Y,\qquad B=D^*D .
\]
Thus \(B\) is a scalar square of augmentation zero, and \(r(B)=r(TY)\).

If \(n\rho\le1\), then \(Q=P^{\oplus n}\) by faithfulness of the trace.
The closure of the range of \(TY\) is the closure of the range of \(TQ\).
Since \(P\) belongs to the first factor and the entries of \(T\) belong to the second,
\[
                          r(B)=\rho\,r(T).                           \tag{3}
\]
If \(n\rho>1\), then \(Y\) is injective.
Set \(\delta=n\rho-1\).
Inside \(P\), let \(P_i\) project onto the space of vectors whose placement in coordinate \(i\), with other coordinates zero, belongs to the range of \(Q\).
The codimension in \(P\) is at most \(\delta\), by composing the placement with \(P^{\oplus n}-Q\).
Consequently \(P'=\bigwedge_{i=1}^nP_i\) satisfies
\[
                 (P')^{\oplus n}\le Q,\qquad
                 \tau(P')\ge\rho-n\delta.
\]
For \(n=1\) we can just use \(\rho=1\) and \(P'=1\).
In all sizes we can arrange \(n\tau(P')>1-\eta\) for any prescribed \(\eta>0\) by choosing \(\rho\) sufficiently close to \(1/n\).

For injective \(T\), the scalar \(B\) is injective.
Take \(E=P'\otimes\mathbf1_{(0,u]}(|T|)\le Q\).
The preimage of its range under \(Y\) has dimension \(\operatorname{Tr} E\), because the closed range of \((1-E)Y\) has projection \(Q-E\).
On this preimage the norm of \(TY\) is at most \(u\|Y\|\).
Intersecting with the spectral space of \(|TY|\) strictly above that number gives zero.
Rank-nullity, followed by \(B=|TY|^4\), therefore gives
\[
                   b_B(\|Y\|^4 u^4)\ge
                   \tau(P')b_T(u) \ge (1-\eta)b_T(u)/n.              \tag{4}
\]
The column \(Y\) can be kept fixed for all \(T\) of the given size.
In particular the coefficient bound on \(B\) is uniform when that on \(T\) is uniform.

### Realizing the entire interval

A scalar defect is already a complex matrix rank failure.
Use [C248 v2](Yin_C_A0248_v2.md#statement) to obtain a fixed integral square word matrix whose nullities on finitely generated torsion-free groups include \([0,1]\).
Pad by an identity if necessary so its size \(n\) is at least two.
Choose a single attainable \(\rho>0\) so small that \(n\rho\le1\) and \((n-1)^2\rho\le\epsilon\).
By (3) a fixed scalar square has ranks covering \([(n-1)\rho,n\rho]\).
For each integer \(m\ge n-1\), summing \(m\) positive free copies gives all ranks in
\[
          [m(n-1)\rho,mn\rho]\cap[0,1].
\]
Consecutive intervals overlap up to truncation since \(mn\ge(m+1)(n-1)\).
It suffices to include \(M=\lceil1/(n\rho)\rceil\) slots.
In each slot replace \(B\) by \((1-z)^*B(1-z)\) using a new independent direct cyclic factor before taking the free product of the slots.
An infinite-order \(z\) preserves the rank, since \(1-z\) is injective with dense range.
Putting \(z=1\) turns off the slot.
Square the sum to obtain one scalar square, allowing also the all-off choice.

The entire list of marked letters has fixed finite length and may include identities or repetitions.
The embedding of C561 expresses those letters by fixed words in the two new generators independently of the evaluations.
This proves the assertion about one fixed expression.
Conversely a nonzero scalar \(c\) of support size \(s\) satisfies
\[
           \|c\|_2^2\le r(c)\|c\|^2\le s\,r(c)\|c\|_2^2 ,
\]
using the trace norm of order two and the operator norm, so its rank is at least \(1/s\).
For a countable list of targets take the free product of the corresponding groups and use the [countable embedding in C124 v2](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group), then C561.
If there is no scalar defect the ranks zero and one are immediate.

### The logarithm

By [C1396](Yin_C_A1396_v1.md#statement) at \(k=1\), the rank failure gives an injective integral matrix with the lower bound (1), preserving finite presentation if available.
Apply (4) with \(\eta=1/2\), taking \(u=e^{-t/4}/\|Y\|\), and embed by C561.
This proves (1).
The layer integral for the moment in (2) is
\[
                   p\int_0^\infty t^{p-1}b_B(e^{-t})\,dt .
\]
Choose \(\gamma\) with \(\max(0,1-p)<\gamma<10^{-9}\).
The lower bound forces divergence.
A finitely presented example embeds in \(U\).

Finally a zero product of nonzero complex group-ring elements uses only a finite table of equalities and inequalities between words.
By the [finite pattern argument of C561](Yin_C_A0561_v1.md#the-two-universal-groups), that table occurs in \(U\).
Indeed the universal torsion-free quotient with the specified equalities is recursively presented and retains all inequalities witnessed by the original group.
It embeds in the universal finitely presented group of C413 and hence in \(U\).
The resulting left factor has a nonzero finitely supported kernel vector.
This proves the implication for algebraic zero divisors even from the test on \(U\).

### Continuity

Continuity of all complex scalar ranks implies \(\kappa_s=0\).
Otherwise take a sequence of the indicated bounded coefficient sum with a fixed positive mass approaching zero.
By listing each coefficient as a sum of signs, pass to one fixed word expression on a fixed number of letters and then to a marked limit of the subgroups generated by the tuples.
The limit is torsion-free.
The measures converge weakly by moments on a bounded interval and the limiting kernel is nonzero, contradicting continuity for these injective evaluations.

First suppose there is a scalar defect on a finitely presented group.
If matrix continuity fails, [C1398](Yin_C_A1398_v1.md#statement) gives, for any fraction below one, one fixed integral matrix word with injective evaluations on \(U\) having at least that fraction of the spectrum arbitrarily close to zero.
Use (4) with \(\eta\) arbitrarily small and a fixed finitely presented auxiliary group.
The product of that group with \(U\) embeds back into \(U\).
This gives the asserted scalar words for each \(\alpha<1\), and \(\kappa_s=1\).
Matrix continuity implies scalar continuity, giving the equivalence in this case.

Now suppose there is no scalar defect on any finitely presented group.
If there is a defect on a torsion-free group, take \(a^*a\) above and raise it to a fixed tensor power high enough that the nullity exceeds \(\alpha\).
Finite patterns in \(U\) approximate its marking, so the same integral scalar square of augmentation zero has evaluations on \(U\) converging in spectral measure to this example.
The evaluations are eventually nonzero by the finite support table, hence injective by assumption.
Every open neighborhood of zero therefore eventually has mass greater than \(\alpha\).
This again gives \(\kappa_s=1\).
If there is no defect anywhere, the rank of each fixed scalar expression is determined by the finite support table and hence locally constant.
This proves all the quantile assertions.

### Restricting the scalar tests

If the class under consideration contains a scalar defect, (1) already violates the restricted individual test.
Otherwise every nonzero scalar in that class is injective.
For the individual question one may restrict to the support subgroup in the unrestricted case, keeping the whole group in the finitely presented case, then use C561.
For the uniform question, a defect on a finitely presented group gives (1) on \(U\).
In its absence all nonzero scalars on \(U\) are injective.
The [template infimum in C561](Yin_C_A0561_v1.md#the-two-universal-groups) transfers uniform lower bounds from arbitrary integral scalars on \(U\) to all torsion-free groups, since \(U\) contains the universal finitely presented group used there.
A bound on the sum of absolute coefficients needs only finitely many signed templates.

In either use of injectivity the zero scalar has omitted-zero integral zero and can be dropped.
For an injective scalar \(x\), adjoin an infinite cyclic direct factor with generator \(z\) and use the scalar square of \(x(1-z)\).
It has augmentation zero, is injective and has coefficient sum at most \(4\|x\|_1^2\).
By product spectral measures its logarithmic integral is at most \(2\mathcal P(x)+2\log 2\).
In the universal case \(U\times\mathbb Z\) embeds in \(U\).
These operations justify all restrictions, with the reverse implications given by inclusion.

## Current assessment

[Selected decision](#decision-reviewed-scalar-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T10:57 |
| status | open |
| reason | The scalar constructions, quantifiers and comparisons with the matrix results await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full scalar rank range, individual heavy tails, the one-group implication for all zero products, quantile dichotomy and scalar determinant tests. |
| argument | [Argument](#argument) | Alternation, free sums, compression by an integral column on either side of the rank threshold, and the two marked-limit cases. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation of tensor factors, applied here to the regular kernel. |
| dependency | [C124 v1](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free positive sums and their kernel dimensions. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Embedding a countable torsion-free free product in a finitely generated torsion-free group. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The fixed integral matrix realizing an interval of nullities. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented torsion-free universal group and realization of recursive presentations. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Fixed word embeddings, finite tables, linear images and the unrestricted template infimum on a universal group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | An injective heavy logarithmic tail from matrix rank failure, with finite presentation when available. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | One injective integral matrix template on the universal group for each desired mass in the discontinuous case. |

### Decision reviewed-scalar-compression

| Field | Value |
| --- | --- |
| date | 2026-12-23T11:01 |
| status | proved |
| reason | I accept the scalar dichotomy and the tests on \(U\). Below the threshold the column has the full prescribed range. Above it the range still contains \(n\) copies of one large projection, and this gives (4) without a bounded inverse. The argument for scalar continuity uses the two separate cases of a finitely presented defect and its absence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full scalar rank range, individual heavy tails, the one-group implication for all zero products, quantile dichotomy and scalar determinant tests. |
| argument | [Argument](#argument) | Alternation, free sums, compression by an integral column on either side of the rank threshold, and the two marked-limit cases. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Alternation of tensor factors, applied here to the regular kernel. |
| dependency | [C124 v1](Yin_C_A0124_v1.md#free-conjugates-and-sums-of-positive-operators) | Free positive sums and their kernel dimensions. |
| dependency | [C124 v2](Yin_C_A0124_v2.md#two-generators-for-the-supplementary-group) | Embedding a countable torsion-free free product in a finitely generated torsion-free group. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The fixed integral matrix realizing an interval of nullities. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | A finitely presented torsion-free universal group and realization of recursive presentations. |
| dependency | [C561](Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Fixed word embeddings, finite tables, linear images and the unrestricted template infimum on a universal group. |
| dependency | [C1396](Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | An injective heavy logarithmic tail from matrix rank failure, with finite presentation when available. |
| dependency | [C1398](Yin_C_A1398_v1.md#decision-reviewed-quantile) | One injective integral matrix template on the universal group for each desired mass in the discontinuous case. |
| review | [R1356](../audits/reviews/Yin_R_A1356_v1.md#finding) | Independent inspection of both rank regimes, the countable and fixed expressions, logarithmic implications, marked limits and all cited interfaces. |
