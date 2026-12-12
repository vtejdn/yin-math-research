---
author: Yin
---

# Trace identities with a fixed number of group coefficients and an obstruction at prime index

## Statement

### Noncommutative coefficients

Let \(G\) be any discrete group and \(B\) any unital associative complex algebra, with no topology required.
In \(B[G]\) the group commutes with the coefficients.
Write \([B,B]_{\rm add}\) for the complex linear span of \(xy-yx\), and \([x]\) for the image of \(x\) in the **vector space** \(B/[B,B]_{\rm add}\).
For an idempotent \(E=\sum_{g\in S} A_g g\in B[G]\) with finite support \(S\), each conjugacy class \(C\) of elements of infinite order satisfies
\[
                        \sum_{g\in C\cap S}[A_g]=0 .                \tag{1}
\]
One may take \(B\) itself to be a matrix algebra.
In particular, for a torsion-free \(G\) one has \([A_1]=[\varepsilon E]\), where \(\varepsilon E=\sum_g A_g\) and a missing coefficient means zero.
For an algebra graded by \(G\), any idempotent is therefore equal modulo additive commutators in that algebra to the sum of its components in degrees of finite order.

The input for (1) is the sparse-chain theorem of the [OpenAI preprint of 24 September 2026](../literature/pdf/Ope26g.pdf#page=6).
We verify why its path argument works with every linear trace on \(B\).
The following uniform identity and its estimates use this coefficient version.

### A finite identity and a matrix estimate

For every integer \(s\ge1\) there are computable positive integers \(C_s,b_s\) with the following properties.
Let \(G\) be torsion-free, let \(g_1,\ldots,g_r\) be distinct with \(1\le r\le s\), and let \(A_i\in B\) be arbitrary.
Put
\[
    X=\sum_{i=1}^r A_i g_i,\qquad
    F_h=\sum_{g_i g_j=h}A_i A_j-\sum_{g_i=h}A_i,
           \qquad X^2-X=\sum_h F_h h .
\]
Then there is an identity
\[
                 \sum_{g_i\ne1}[A_i]
                         =\sum_{h,w} c_{h,w}[w(A)F_h]              \tag{2}
\]
with rational coefficients, where \(h\) ranges over the labels \(g_i\) and \(g_i g_j\), \(w\) ranges over words of length at most \(b_s\) in \(r\) noncommuting variables including the empty word, and \(\sum |c_{h,w}|\le C_s\).
One can choose the coefficients from the equality pattern of the labels \(1,g_i,g_i g_j\) alone, using an algorithm that halts on all such patterns.
No word problem oracle beyond the pattern is required.

Suppose \(B=M_n(\mathcal M)\) over a finite von Neumann algebra with a faithful normal tracial state.
Use the unnormalized matrix trace, writing \(\operatorname{tr}\) also for its extension using the canonical group trace to \(M_n(\mathcal M\overline\otimes\mathcal N(G))\).
Use the operator norm and \(\|a\|_1=\operatorname{tr}(|a|)\).
Then
\[
    |\operatorname{tr}X-\operatorname{tr}(\varepsilon X)|
              \le C_s\max(1,\|X\|)^{b_s}\|X^2-X\|_1 .             \tag{3}
\]
If \(\mathcal M=\mathbb C\), by increasing the computable \(C_s\) once for all we also have
\[
  \operatorname{dist}\big(\operatorname{tr}X,\{0,\ldots,n\}\big)
              \le C_s\max(1,\|X\|)^{b_s}\|X^2-X\|_1 .             \tag{4}
\]
These estimates allow nonselfadjoint matrices and are uniform in \(n\), the group and the lengths of its labels.

### A prime-order relation

Let \(p\) be prime and \(\chi:G\to\mathbb Z/p\mathbb Z\) a homomorphism on a torsion-free group.
Suppose \(U\in M_n(\mathbb CG)\) is supported on at most \(s\) group elements, all of grade \(1\) under \(\chi\).
Write
\[
   S=1+s+\cdots+s^{p-1},\qquad M=\max(1,\|U\|).
\]
Then
\[
              \operatorname{dist}(n/p,\mathbb Z)
                \le C_S M^{(p-1)b_S+p-2}\|U^p-I_n\|_1.           \tag{5}
\]
In particular, if \(p\nmid n\), the rightmost norm has a positive lower bound at fixed \(s,p,M\), even when \(n\) and the marked group vary.
One can replace that norm in the upper bound by
\((M^p+1)\operatorname{rk}_G(U^p-I_n)\), with the same unnormalized trace.

For the [prime-index test](Yin_C_A0036_v1.md#statement), a failure over a torsion-free \(G\) with complex strong Atiyah on \(\ker\chi\) gives a **unitary** \(V\in\mathcal N(G)\) of the same grade with \(V^p=1\).
Here \(\chi\) is onto.
For any \(s\)-term approximation \(U\) of this grade to \(I_n\otimes V\) with \(p\nmid n\),
\[
 \big\|U-I_n\otimes V\big\|_1
                 \ \ge\
   \big(p^2 C_S M^{(p-1)b_S+2p-3}\big)^{-1}.                    \tag{6}
\]
The construction makes no assertion that the resulting unitary belongs to the division closure.
Formula (6) does not give a lower bound uniform in \(s\).

### Kernel projections of finite support in one direct factor

Let \(J\) be any discrete group, \(G\) torsion-free, and \(R_J\) the \(*\)-regular closure of \(\mathbb CJ\) in the affiliated algebra \(U_J=L^0(\mathcal N(J))\).
Use the actual matrix ranks over \(J\) and \(J\times G\) in the regular representations.
Let \(Y\in M_{m,n}(R_J[G])\), where the possibly unbounded coefficients are interpreted in \(U_{J\times G}\).
Suppose the orthogonal projection \(P\) onto its kernel has finite support in the second factor, so
\[
                         P=\sum_{g\in S} P_g\otimes g             \tag{7}
\]
with \(S\) finite and \(P_g\in M_n(\mathcal N(J))\).
Then \(P_g\in M_n(R_J)\) and
\[
     \nu_{J\times G}(Y)
            =\operatorname{tr}_{J}\left(\sum_{g\in S}P_g\right)
            \in\Lambda(J),                                       \tag{8}
\]
where \(\Lambda(J)\) is the [additive group generated by complex group-ring matrix nullities](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations).
In particular, if \(J\) is torsion-free with complex strong Atiyah, (8) is an integer for every such \(Y\).
In the scalar case with that hypothesis and \(Y\ne0\), (7) forces injectivity.

For a general projection \(P\in M_n(R_{J\times G})\) satisfying (7), the equality of traces in (8) always holds with \(\operatorname{tr}_{J\times G}P\) on the left.
Membership in \(\Lambda(J)\) can fail without the group-ring kernel hypothesis, even at support \(\{1\}\) in the second coordinate.
A failure for a torsion-free \(J\) would refute [A0001](../tasks/Yin_T_A0001_v1.md#contract), and if A0001 fails such an example exists with \(J\) torsion-free.

## Argument

### The path argument with an arbitrary linear trace

We use [Theorem 2.1 of the OpenAI preprint](../literature/pdf/Ope26g.pdf#page=6), with the [independent verification of its proof and the subsequent detector](../audits/reviews/Yin_R_A0308_v1.md#support-theorem).
The theorem gives the following vanishing for all sufficiently large dimensions \(n\) depending only on the degree bound \(D\).
Take a countable connected graph of degree at most \(D\), a countable group acting by graph automorphisms freely on its vertices, and an invariant simplicial complex generated by \(n\)-simplices with finitely many orbits of those simplices.
The vertices of each top simplex must span a connected subgraph.
Every invariant cocycle on the exterior simplex chains of the whole vertex set then evaluates to zero on cycles from the coinvariant chains of this complex.
We recall the needed steps from [Sections 7–9, pp. 22–28](../literature/pdf/Ope26g.pdf#page=22) to check the change of coefficients.

Take any complex linear functional \(\ell:B\to\mathbb C\) satisfying \(\ell(ab)=\ell(ba)\).
The algebraic dual separates the vectors of \(B/[B,B]_{\rm add}\), so it suffices to prove (1) after applying each such \(\ell\).
We may restrict to the subgroup generated by the support of \(E\).
Indeed an ambient conjugacy class can split into subgroup classes but each element in question still has infinite order, and only finitely many classes have to be summed.
Use this finitely generated group as \(G\) below.

Fix an infinite-order element \(g\), put \(J=C_G(g)\), \(H=J/\langle g\rangle\) and \(Y=\langle g\rangle\backslash G\).
Join the vertices \(\bar h,\overline{hs}\) using a finite symmetric generating set containing the nonidentity coefficient support.
Omit loops and repetitions.
This gives a connected graph of bounded degree independent of the dimension used below.
The left action of \(H\) is free on vertices since \(ch=g^a h\) implies \(c=g^a\).
For \(k\ge1\) weight the simultaneous \(J\)-orbits of lists \((h_0,\ldots,h_{k-1})\) by
\[
           \ell\!\left(\prod_{i=0}^{k-1} A_{h_i^{-1}h_{i+1}}\right),
                       \qquad h_k=gh_0 ,
\]
using increasing order of \(i\) and the coefficients of \(E\) labeled by group elements.
Call the resulting formal sum \(v_k\).
Each list of steps in the support determines at most one orbit since their product must be \(h_0^{-1}g h_0\).
Thus these are finite sums.

Twisted rotation to \((h_1,\ldots,h_{k-1},gh_0)\) preserves the weights by cyclicity.
Deleting any one entry for \(k\ge2\) sends \(v_k\) to \(v_{k-1}\).
For an interior entry this follows by summing the two consecutive factors using
\(\sum_{ab=c}A_a A_b=A_c\).
For the last entry use \(gh_0\) as endpoint, and deletion of the first entry follows by twisted rotation.
There is no orbit multiplier since the retained nonempty list has trivial stabilizer under simultaneous translation by \(J\).
Hence all total weights equal \(\lambda=\sum_{s\sim g}\ell(A_s)\).

Project a list to \(\bar h_0\wedge\cdots\wedge\bar h_{k-1}\) in the \(H\)-coinvariants.
For even \(k\) twisting rotates these wedge factors with sign \(-1\), so the image of \(v_k\) vanishes.
The alternating deletion formula now shows that the image \(z_{2m}\) of \(v_{2m+1}\) is a cycle.
All distinct-vertex terms span connected vertex sets by the consecutive steps.
Use their translates to generate a complex with finitely many orbits of top simplices.
The inclusion of the simplex span of this complex has an invariant splitting in each degree by the span of the other simplices, so the boundary vanishes already in its coinvariants.
An empty support just gives the zero chain.

The [Pfaffian calculation of Section 8](../literature/pdf/Ope26g.pdf#page=25) uses only the twisted rotation and deletion identities just verified.
In detail, choose an antisymmetric real function \(\eta\) on \(G^2\), invariant under simultaneous \(J\)-translation, with
\[
                \eta(g^r h,g^s h')=\eta(h,h')+s-r .
\]
Choose lifts of one pair in each \(H\)-orbit in \(Y^2\).
Every pair above that orbit is a translate of those lifts by one member of \(J\), followed by two powers of \(g\).
The difference of the exponents is well defined by freeness on \(Y^2\), and antisymmetrizing it gives \(\eta\).
On \(2m\) entries take \(p_m=\operatorname{Pf}(\eta(h_i,h_j))\) and set \(p_0=1\).
Let \(q_m=v_{2m}(p_m)\) for \(m\ge1\) and \(q_0=\lambda\).
Ordinary rotation changes sign, while the twist adds one to the last column above the diagonal.
Expanding that column gives \(q_m=-q_m+q_{m-1}\), since each deleted pair gives \(q_{m-1}\) and the alternating cofactor signs sum to one.
For \(m=1\) the constant minor uses the total weight \(\lambda\).

The alternating one-deletion sum of \(p_m\) on \(2m+1\) entries is independent of lifts.
Indeed it is the top coefficient of \(\omega\wedge b^m/m!\), where \(b\) has entries \(\eta(h_i,h_j)\) above the diagonal and \(\omega\) is the sum of the coordinate one-forms.
Changing lifts adds \(\omega\wedge v\) to \(b\) for the one-form \(v\) of the exponent changes, and all correction terms vanish.
Thus it gives an invariant exterior cocycle on \(Y\), since two alternating deletions cancel.
One deletion evaluates it on \(z_{2m}\) as \(q_m=2^{-m}\lambda\).
Applying the cited theorem for large \(2m\) proves \(\lambda=0\).
No positivity, matrix realization or continuity of \(\ell\) was used.
This proves (1).

If \(B=\bigoplus_{g\in G} B_g\) is a graded unital algebra, the map \(a=\sum_g a_g\mapsto \sum_g a_g\otimes g\) is multiplicative into \(B[G]\).
Applying (1) to the image of an idempotent and summing the finitely many contributing infinite-order classes proves the graded assertion.

### A rational certificate from the coefficient equations

Use the free associative algebra \(\mathbb C\langle x_1,\ldots,x_r\rangle\).
Fix a pattern realized by a torsion-free tuple.
Let \(I\) be the two-sided ideal generated by the polynomials \(F_h(x)\) of the pattern.
In the quotient \(B\) the generic sum \(\sum_i (x_i+I)g_i\) is an idempotent.
By (1), the polynomial \(\sum_{g_i\ne1}x_i\) is in the sum of \(I\) and the additive commutator span of the free algebra.
Indeed every commutator in the quotient lifts to a commutator modulo \(I\).
Writing an ideal contribution as a sum of scalar multiples of \(a F_h(x)b\) for words \(a,b\), cyclic permutation gives \(ba F_h(x)\) modulo commutators.
This gives a finite identity of the desired shape over the complex numbers.

All original coefficients in this linear span problem are rational.
For any finite word degree bound one can work with the basis of cyclic words in each degree, including the empty word.
This basis works because the commutator span in a free algebra is exactly the span of the differences of words related by cyclic rotation.
Every resulting finite consistent rational linear system has a rational solution by elimination.
Increasing the word degree of the multipliers therefore finds a rational certificate whenever the pattern is realizable.
Evaluation of the free algebra then gives (2) in any \(B\).

To see why the uniform constants can be computed without a decision procedure for the group, enumerate all partitions of the finite list of formal labels \(1,g_i,g_i g_j\) with the \(g_i\) pairwise distinct.
For each one run the certificate search together with the following search for impossibility.
Start with the free group on these \(r\) symbols and impose all equalities in the proposed partition.
Enumerate the normal subgroup generated by these relators and close it under the additional rule
\[
                            a^k\ \Longrightarrow\ a
                                      \qquad(k\ge1).
\]
Concretely enumerate all finite deductions by the group, conjugation and root rules using free reductions to check steps.
The resulting subgroup is normal, contains the relators and has torsion-free quotient.
Every map into a torsion-free group satisfying the proposed equalities kills it by induction on the deductions.
Hence the pattern is impossible precisely when a proposed inequality collapses in this quotient.
In that case a finite deduction detects the collapse.
Otherwise the quotient itself supplies a realizing tuple and the certificate search succeeds.

Stopping at the first successful search for each pattern therefore terminates.
A certificate found on an impossible pattern causes no problem, and on a realizable pattern the impossibility search cannot succeed.
Taking maxima over \(r\le s\) and the finitely many patterns gives computable bounds for the degree and sum of absolute coefficients, increased to positive integers.
This proves the assertion about (2).
It gives no claim about practical running time.

The same computation can clear the denominators of the rational certificates.
For the cyclic-word relations an equality over the rationals with cleared coefficients is an integral sum of cyclic differences, by grouping words in each orbit and choosing one representative.
Consequently (2) also holds after reduction in every characteristic not dividing the common denominator, using these reduced coefficients, for unital algebras over the prime field.
This only claims a total coefficient identity at bounded support.

### Trace estimates

For bounded coefficients, extraction at \(g\) is multiplication by \(g^{-1}\) followed by the trace-preserving expectation to the coefficient algebra.
It contracts both operator norm and trace norm.
For the first one can use compression to the identity summand of the regular representation.
For the second use the trace pairing with contractions in \(B\) and the equality \(\|a\|_1=\sup_{\|b\|\le1}|\operatorname{tr}(ba)|\), obtained by polar decomposition and the trace Cauchy–Schwarz inequality.
Thus
\[
            \|A_i\|\le\|X\|,\qquad
            \|F_h\|_1\le\|X^2-X\|_1 .
\]
Apply \(\operatorname{tr}\) to (2) and use the trace pairing to give (3), since the coefficient at the identity contributes exactly \(\operatorname{tr}X\) to \(\operatorname{tr}(\varepsilon X)\).

For any ordinary complex \(n\)-by-\(n\) matrix \(a\), triangularize it in an orthonormal basis with diagonal \(\lambda_i\).
Each \(\lambda_i\) is within \(2|\lambda_i^2-\lambda_i|\) of zero or one, since at least one of the distances is at least \(1/2\).
The sum of the moduli of the diagonal entries of \(a^2-a\) is at most \(\|a^2-a\|_1\), by pairing with a diagonal unitary.
Thus the distance of \(\operatorname{Tr}a\) to \(\{0,\ldots,n\}\) is at most \(2\|a^2-a\|_1\).
Apply this to \(a=\varepsilon X\).
Its defect is the sum of at most \(s^2+s\) coefficients \(F_h\) because augmentation is a homomorphism.
Increasing \(C_s\) by \(2(s^2+s)\) proves (4).

### Graded matrices and approximations

Apply (4) to
\[
                        X=\frac{1}{p}\sum_{j=0}^{p-1} U^j.
\]
Every positive exponent used has nonzero grade, so \(\operatorname{tr}X=n/p\).
There are at most \(S\) labels and \(\max(1,\|X\|)\le M^{p-1}\).
In the product sum for \(X^2\), reducing each exponent modulo \(p\) gives \(X\).
The discarded differences give
\[
          X^2-X=\frac1{p^2}
                      \sum_{\substack{0\le i,j<p\\i+j\ge p}}
                               U^{i+j-p}(U^p-I_n).
\]
Its trace norm is at most \(M^{p-2}\|U^p-I_n\|_1\).
This gives (5) with no assumption that \(U\) is normal.
The further bound follows since the trace norm is at most operator norm times the trace of the right support.

If the [prime-index failure of C36](Yin_C_A0036_v1.md#decision-prime-index-witness) occurs, take \(u\in D_{\ker\chi}^\times t\) with \(u^p=1\) in \(U_G\) and \(\chi(t)=1\).
The element
\[
                     a=\sum_{i=0}^{p-1}(u^i)^*u^i
\]
lies in \(U_{\ker\chi}\) since each power is homogeneous.
It is positive and dominates the identity, and \(u^*a u=a\).
Consequently \(V=a^{1/2}u a^{-1/2}\) in the affiliated algebra has \(V^*V=1\) and \(V^p=1\), hence is bounded and unitary.
Both factors from functional calculus are affiliated to the kernel and \(Vt^{-1}\) belongs to its von Neumann algebra, giving the grade assertion.
A telescoping sum gives
\[
                  \|U^p-I_n\|_1\le p M^{p-1}
                                           \|U-I_n\otimes V\|_1 .
\]
Since \(\operatorname{dist}(n/p,\mathbb Z)\ge1/p\) when \(p\nmid n\), (6) follows.

For a control at growing support take \(G=\mathbb Z,\ p=2\), with grade given by parity.
On the Fourier circle let \(V(e^{it})\) be the sign of \(\cos t\) away from its two zeros.
This function has only odd frequencies since it changes sign under the half turn.
Take its convolutions with the nonnegative trigonometric polynomials
\[
                 K_m(e^{it})=\frac1m\left|
                         \sum_{j=0}^{m-1}e^{ijt}\right|^2
\]
using Haar probability.
Their integrals are one by orthogonality and their mass off any neighborhood of the identity tends to zero by the geometric sum.
Thus these convolutions are odd-frequency contractions converging pointwise at continuity points of \(V\), and hence in trace norm.
Their square defects also tend to zero in trace norm.
This realizes no prime-index failure, since \(V\) is outside the rational function field of \(\mathbb Z\).
Indeed the field has only the two constant roots of \(x^2=1\).
The example precludes using a uniform positive lower bound independent of support from the graded unitary relations alone.

### Recovering the bounded coefficients of a kernel

Write \(Y=\sum_{t\in T}Y_t\otimes t\) with \(T\) finite.
If necessary left multiply \(Y\) by
\[
                 b=\left(I_m+\sum_{t\in T}Y_tY_t^*\right)^{-1}
                                    \in M_m(R_J).
\]
This is an affiliated unit in the coefficient ring by [matrix regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
The new coefficients are bounded since \((bY_t)(bY_t)^*\le b-b^2\).
The affiliated kernel and its projection are unchanged.
Use these bounded coefficients from now on.

Enlarge \(S\) of (7) to contain the identity.
Restrict inputs to \(S\) in the \(G\)-coordinate, retaining all outputs in \(TS\).
This gives the finite block matrix \(Y_S\) over \(R_J\) with entries \(Y_{a b^{-1}}\) for \(a\in TS,\ b\in S\), using zero for missing entries.
Its kernel projection belongs to the matrix ring over \(R_J\) by regularity.
The column at the identity of this projection consists exactly of the \(P_g\), \(g\in S\).
In fact for a vector supported at that identity, (7) puts its projection by \(P\) in the restricted input space.
The result is in the kernel of \(Y_S\), and the difference from the original vector is orthogonal to that kernel since it is orthogonal to the whole kernel of \(Y\).
This proves the assertion column by column, with arbitrary vectors of \(\ell^2(J)^n\) at the identity.

Now \(P\) is a projection over \(M_n(R_J\cap M_J)[G]\), with \(M_J=\mathcal N(J)\).
Taking the finite tracial coefficient algebra \(M_n(M_J)\) in (3) gives the equality of traces in (8).
Its augmentation is itself a projection over \(R_J\), whose trace belongs to \(\Lambda(J)\) by [C399 v4, formula (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
The integer and scalar conclusions follow by faithfulness.
The same reasoning applies to a rectangular input with no nonzero coefficient, for which the whole space is the kernel.

For a projection in a regular closure as in the final assertion, (3) still applies but there need not be a finite system whose **entire** kernel gives that projection in the original coordinates.
To exhibit failure, use the [two-run motion and arbitrary length selections of C177 v2](Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) with the order-two lamp and its projection of trace \(1/2\).
Take \(J=C_2\wr\mathbb Z\) and vary its direct factor \(G=L_{1,A}\) from that result.
These factors are torsion-free and solvable.
The start projections from (9) there lie in \(R_{J\times G}\cap M_J\), so have second support contained in \(\{1\}\).
Their traces range over \([0,1/4]\).
But \(\Lambda(J)\) is countable by [fixed-group countability](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices), so one can choose a trace outside it.

If \(J\) too is torsion-free and A0001 holds universally, both rank groups are \(\mathbb Z\), and all projection traces over the regular closure are in that group.
Conversely, assuming any failure, use the [fixed nilpotent group test, C248 v4](Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) with a lamp group failing the direct power test.
It gives exactly such projections of interval-many traces with \(J\) the fixed torsion-free wreath product and \(G=L_\theta\) torsion-free.
Choosing a trace outside the countable \(\Lambda(J)\) proves the stated conditional conclusion.

### Source and scope

This project argument for Yin on 2026-12-12 UTC develops the [prime-index search](../strategies/Yin_S_A0001.md#current-allocation) and the [support question for the fixed nilpotent group](Yin_C_A0248_v4.md#statement).
A bounded search for noncommutative coefficients, trace identities and quantitative forms of the Bass trace conjecture led to the [OpenAI preprint](../audits/literature/Ope26g/readme.md), whose necessary proof was already inspected in [R308](../audits/reviews/Yin_R_A0308_v1.md#support-theorem).
The present use selects its Theorem 2.1 and adapts the ordered coefficient argument and Pfaffian detector of Sections 7–9 to arbitrary complex linear traces.
The effective bounds come from the finite coefficient patterns and the parallel searches, at least one of which terminates for each pattern.
The resulting restrictions require either control of the number of coefficients or the exact finite support of a kernel in one direct factor.
They give no such control for a general inverse in the affiliated algebra.

## Assessment history

### Decision controlled-trace

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:30 |
| status | open |
| reason | The change of coefficient algebra, effective trace bounds and the two applications await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four statements, arbitrary associative coefficient algebras, computability from fixed-size tables, norms, dimensions, the order relation and the support hypothesis in the second coordinate. |
| argument | [Argument](#argument) | Whole proof of (1)–(8), the integral cyclic-word and modular observation, averaging, the control on the circle and the two examples distinguishing coordinate images from whole kernels. |
| dependency | [Preprint source unit](../audits/literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) | Theorem 2.1 of the 24 September 2026 preprint, with the path identities and Pfaffian detector of Sections 7–9 adapted explicitly to linear traces. |
| dependency | [Prime-index criterion](Yin_C_A0036_v1.md#decision-prime-index-witness) | The homogeneous witness with power one in the affiliated algebra for a prime-order quotient. |
| dependency | [Regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular matrix rings, relative inverses and projection membership for a finite window. |
| dependency | [Rank groups](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Formula (8) for projection traces over the regular closure. |
| dependency | [Length selections](Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | The second assertion in the order-two lamp example with a variable torsion-free solvable direct factor. |
| dependency | [Countability](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The countable set of complex matrix nullities of each fixed countable group. |
| dependency | [Fixed kernel](Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) | The projection assertion of (4) under a hypothetical failure with torsion-free lamps. |
| review | [Independent source proof](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | The necessary source proof in the indicated preprint, including sparse chains, path identities and the detector, without the current changes or applications. |

### Decision reviewed-controlled-trace

| Field | Value |
| --- | --- |
| date | 2026-12-12T22:44 |
| status | proved |
| reason | The independent review verifies the cyclic coefficients, uniform finite searches, defect bounds and the distinct hypotheses on the two projection tests. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All four statements, arbitrary associative coefficient algebras, computability from fixed-size tables, norms, dimensions, the order relation and the support hypothesis in the second coordinate. |
| argument | [Argument](#argument) | Whole proof of (1)–(8), the integral cyclic-word and modular observation, averaging, the control on the circle and the two examples distinguishing coordinate images from whole kernels. |
| dependency | [Preprint source unit](../audits/literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) | Theorem 2.1 of the 24 September 2026 preprint, with the path identities and Pfaffian detector of Sections 7–9 adapted explicitly to linear traces. |
| dependency | [Prime-index criterion](Yin_C_A0036_v1.md#decision-prime-index-witness) | The homogeneous witness with power one in the affiliated algebra for a prime-order quotient. |
| dependency | [Regularity](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Regular matrix rings, relative inverses and projection membership for a finite window. |
| dependency | [Rank groups](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Formula (8) for projection traces over the regular closure. |
| dependency | [Length selections](Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | The second assertion in the order-two lamp example with a variable torsion-free solvable direct factor. |
| dependency | [Countability](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | The countable set of complex matrix nullities of each fixed countable group. |
| dependency | [Fixed kernel](Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) | The projection assertion of (4) under a hypothetical failure with torsion-free lamps. |
| review | [Independent source proof](../audits/reviews/Yin_R_A0308_v1.md#support-theorem) | The necessary source proof in the indicated preprint, including sparse chains, path identities and the detector, without the current changes or applications. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0342_v1.md#controlled-trace) | All four assertions with their proofs, source interfaces and limitations, including (6) at the stated matrix size and norm. |

## Current assessment

[Selected decision](#decision-reviewed-controlled-trace)
