---
author: Yin
---

# All traces on a simple nonsofic group and two-generator examples with the same proper quotients

The main agent for Yin developed this construction on 14 December 2026 UTC for [S30](../strategies/Yin_S_A0030.md#mechanism) in [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0001](../tasks/Yin_T_A0001_v1.md#contract).
The diagonal choice of a machine in [C559](Yin_C_A0559_v1.md#an-effective-class-and-a-diagonal-machine) permits a further countable system of conditions.
Here they require that any two nonidentity elements be conjugate.
This has a direct consequence for the determinant in every tracial representation.

## Statement

For a group \(J\), a normalized trace \(\tau\) means a conjugacy-invariant positive definite function with value \(1\) at the identity.
Use the finite von Neumann algebra of its tracial representation and the sum of the diagonal copies of \(\tau\) on matrices.
Write \(\mathcal P_\tau\) for the integral of the logarithm over **positive** singular values, \(\tau_J\) for the regular trace and \(\varepsilon\) for the trivial trace.
We also write \(\mathcal P_J=\mathcal P_{\tau_J}\).

There are three countable infinite torsion-free simple groups \(H_0,H_+,H_-\), each with exactly two conjugacy classes, with the following properties.

* \(H_0\) is sofic and \(H_+\) is nonsofic.
  For both groups every positive finite direct power satisfies complex strong Atiyah with its regular trace and
  \[
               \mathcal P_\tau(T)\ge0
       \quad\text{for every normalized trace on that power
              and every square integral matrix on it}.             \tag{1}
  \]
  One can take a countable marking of \(H_+\) with low word problem.
* \(H_-\) is nonsofic and can be taken two-generated.
  On this group there is one positive integral matrix with bounded regular inverse, identity augmentation and \(\mathcal P_\tau(T)<0\) **simultaneously for every normalized trace other than \(\varepsilon\)**.
  There are also matrices with this property satisfying the size, coefficient and regular logarithm bounds in (3) below.

For the comparison in a fixed finite marking put \(W=\mathbb Z\wr\mathbb Z\) with **restricted** base, marked by the unit lamp and the shift.
For every \(R\ge1\) there are three two-generated torsion-free groups \(G_0,G_+,G_-\) on the same pair of names with the following properties.

1. \(G_i\) contains \(H_i\) and maps onto \(W\) by the marked map.
   Every proper quotient by a nontrivial normal subgroup factors through this map.
   Thus the marked proper quotients, the marked finite quotients and the finite-dimensional linear representations over **every field** are identical for the three groups, in the sense of the same sets of marked images or pairs of matrices.
   Their word identity tests through length \(R\) agree with \(W\).
2. \(G_0\) is sofic.
   The other two groups are nonsofic.
   Every positive finite power of \(G_0\) or \(G_+\) satisfies both
   \[
        \mathcal P_{G_i^l}(A)\ge0\quad(A\ \text{square integral}),
       \qquad
        \operatorname{rk}_{G_i^l}(T)\in\mathbb Z
                                 \quad(T\ \text{rectangular complex}).
                                                                    \tag{2}
   \]
   The regular rank uses the unnormalized matrix trace.
   The word problem of \(G_+\) can be taken low.
3. For each sufficiently large even \(N\) there is one positive integral word matrix \(T_N\) of size \(d_N\) in the two marked letters such that \(T_N(G_0)=T_N(G_+)=I_{d_N}\), while \(T_N(G_-)\) has a bounded regular inverse and
   \[
   \begin{split}
       2N^2<d_N\le 2N^{1242},\qquad
          \|T_N\|_{\ell^1}&\le N^{20001},\\
        -\infty<\mathcal P_{G_-}(T_N(G_-))&\le -d_N N/6 .
   \end{split}                                                       \tag{3}
   \]
   Here the coefficient norm counts absolute values over words and matrix entries.
   The image is the identity in every proper quotient and every finite-dimensional linear representation of \(G_-\).

There is also a reduction of the universal questions.
In the torsion-free class it suffices to test the individual and the size and coefficient bounds of A0006, and the rank lattice of A0001, on two-generated groups with exactly two conjugacy classes.
For determinant class the tests can require positive matrices of identity augmentation.
If divergence occurs on an injective integral matrix in the class, it occurs there on such a matrix simultaneously injective with determinant zero for **all** normalized traces other than the trivial one.
Here the matrix has integer entries in the group ring and the group can depend on the input.
This does not assert such divergence or a general rank theorem.
The two positive groups in (1) are asserted countable, with no finite generation claim.

## Argument

### Adding conjugators in the sofic case

We first verify a permanence result used to construct the groups.
Consider a countable torsion-free sofic group \(B\) having the [extra rank property of C558](Yin_C_A0558_v1.md#statement).
Thus all \(B^l\times K\) for \(l\ge1\) and \(K\le I+3M_d(\mathbb Z_3)\), \(d\ge1\), have integral complex ranks.
For nonidentity \(u,v\in B\) form the HNN extension identifying their two infinite cyclic subgroups by \(u\mapsto v\).
Write \(C\) for the resulting group.
It is torsion-free and contains \(B\) by [normal form and the tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability).
It is sofic by [Collins and Dykema, Corollary 3.6](../audits/literature/CD11/Yin_U001.md#hnn-soficity), using the intervals tiling the infinite cyclic group.

We show that it has the same extra rank property.
Start with \(B^l\times K\), taking \(K\) countable by restricting to the entries of any one matrix.
Replace the \(B\)-factors by \(C\) one at a time.
Write \(L\) for the other factors including \(K\), so \(L\) is torsion-free and sofic.
The latter follows by finite products and residual finiteness of \(K\).
Both edge groups in \(B\times L\) are products of an infinite cyclic group with \(L\).
The filtrations of [C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) are equal at both incidences by [C459, (2)](Yin_C_A0459_v1.md#statement) with \(L\) as the exact coefficient group, \(B\) the sofic factor and the indicated cyclic subgroup amenable.
Here \(L\) has the integral determinant bound on all powers by [Elek and Szabó, Theorem 5](../audits/literature/ES05/Yin_U001.md#es05-u001).
If \(B\times L\) has integral ranks, the edge groups do by restriction, so their regular closures are rank closed.
Consequently [C417, (5)](Yin_C_A0417_v1.md#conclusions) gives integral ranks for the HNN extension with the identity map on \(L\).
It is \(C\times L\), by the relations.
This proves the induction step on the number of replacements.

Embed \(B\) in a countable group in which all nonidentity elements are conjugate by enumerating the pairs and successively adjoining such letters, including all new pairs in later rounds.
This is the classical construction of Higman and the Neumanns described in [Osin, Osi10, pp. 1–2](../literature/pdf/Osi10.pdf#page=2).
More explicitly, at stage \(n+1\) one can handle all the pairs in the group at stage \(n\) by a sequence of the indicated extensions followed by their union.
Take the union over \(n\) as well.
Torsion-freeness, soficity and the rank properties pass to these unions since each finite test occurs at a finite stage.
Every nontrivial group obtained with two conjugacy classes in this way is simple, because a normal subgroup containing any nonidentity element contains all the others.
For \(H_0\) start with \(\mathbb Z\).
Its extra rank property follows by embedding \(\mathbb Z\) into \(I+3M_2(\mathbb Z_3)\) by a transvection of step three and taking block diagonal products with \(K\), as in [C557](Yin_C_A0557_v1.md#the-specified-acting-group).

### A countable marking with the same positive bounds but without soficity

Use [the effective class in C559](Yin_C_A0559_v1.md#an-effective-class-and-a-diagonal-machine) now on a countable marking.
Require torsion-freeness, the integral determinant bound for all powers, and the extra rank condition above.
The effectiveness proof applies unchanged, since the finite tests on finite lists of names can be enumerated together.
Use names \(a,b\) at level zero.
At each successive level add one new name \(s_{u,v}\) for each ordered pair of words on the preceding levels.
Impose the conditions
\[
             u=1\quad\text{or}\quad v=1\quad\text{or}\quad
                           s_{u,v}u s_{u,v}^{-1}=v .                \tag{4}
\]
All names have finite descriptions as trees of earlier words with the level recorded.
They have a computable enumeration and (4) excludes finite patterns of bits.
Every pair of words is covered.

For each \(e\) impose also the finite conditions \(R_e=1,\ w_e\ne1\) from [C558](Yin_C_A0558_v1.md#statement) on the first two names for the empty-input machine simulating program \(e\) on input \(e\).
Use the same numbering convention as in C559.
This gives a uniformly effectively closed class for each \(e\).
If this simulation halts, the positive case of C558 gives a torsion-free sofic solution with the extra rank property.
Use successive HNN extensions as above to satisfy (4) in a countable sofic overgroup with all the required properties.
For pairs involving the identity choose the new generator to be the identity.
This realizes the countable marking, and the determinant bound on its powers follows by soficity.

Use the code \(e_*\) of the program which on input \(e\) searches for a finite inconsistency for this enlarged class, as in [the diagonal argument of C559](Yin_C_A0559_v1.md#an-effective-class-and-a-diagonal-machine).
The code here uses (4), so is chosen anew.
If it halted on its own index, compactness would give emptiness while the preceding paragraph would give nonemptiness.
Thus it does not halt there and the class for \(e_*\) is nonempty.
No member is sofic, since its first two elements would give a solution in a sofic group excluded by C558.
Every member has exactly two conjugacy classes by (4) and the nonidentity word.
Take a low member \(H_+\) by [the same choice of bits as in C559](Yin_C_A0559_v1.md#selecting-the-marking-and-changing-its-degree), applied to this countable computable enumeration of words.

### All traces on finite powers

Let \(H\) be any infinite group with exactly two conjugacy classes.
For \(l\ge1\) write \([l]=\{1,\ldots,l\}\).
On \(H^l\) a trace depends only on the set of coordinates equal to the identity.
By inclusion and exclusion every normalized trace has a unique expression
\[
          \tau=\sum_{S\subseteq[l]} c_S\tau_S,\qquad
          \tau_S(g)=\prod_{i\in S}\mathbf1_{\{g_i=1\}},
                      \qquad \sum_S c_S=1 .                       \tag{5}
\]
Indeed on an input with identity set \(T\) the value is \(\sum_{S\subseteq T}c_S\), giving the coefficients successively.
Each \(\tau_S\) is the pullback of a regular trace by coordinate projection, with \(\tau_\varnothing=\varepsilon\).

For every \(S\) the coefficient \(c_S\) is nonnegative.
To prove this choose \(m\) distinct elements in \(H\), let \(p_m\) be their group-ring average and put \(b_m=p_m^*p_m\).
The trivial trace of \(b_m\) is one and its regular trace is \(1/m\).
Both \(b_m\) and \(1-b_m\) are positive in every unitary representation since \(p_m\) is a contraction.
Take the product over coordinates of \(1-b_m\) for \(i\in S\) and \(b_m\) elsewhere.
It is positive since the factors commute.
The trace of this test in (5) tends to \(c_S\), proving the claim.

Thus the spectral measure for any matrix with trace (5) is the corresponding mixture of the measures for the coordinate projections.
Indeed this holds for Gram moments by linearity and then for the measures by polynomial approximation on a common bounded interval.
Hence it also holds for nullities and the logarithmic integrals with zero omitted, with zero weights disregarded in case of divergence.
The trivial projection of an integral matrix has nonnegative logarithm, since the product of the nonzero eigenvalues of its integral Gram matrix is a positive integer or the empty product.
This proves (1) from the regular assertions for \(H_0,H_+\).
In particular restricting attention to all normalized traces on all finite powers still need not detect nonsoficity.

### A negative example and the universal reductions

By [Osin, Osi10, Corollary 1.2, p. 2](../literature/pdf/Osi10.pdf#page=3), embed the group \(V_*\) of [C561](Yin_C_A0561_v1.md#the-two-universal-groups) in a torsion-free two-generator group \(H_-\) with exactly two conjugacy classes.
We accept the embedding theorem at statement level.
Regular spectral measures on the subgroup are unchanged by right-coset decomposition.
Use the matrices of [C561, (8)](Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity).
They are positive with identity augmentation and have the size, coefficient and regular logarithm bounds in (3).
Their negative logarithms exclude soficity of \(H_-\) by the sofic determinant theorem.
For each normalized trace other than \(\varepsilon\) on \(H_-\), (5) with \(l=1\) multiplies the regular logarithm by a strictly positive number, since the logarithm at the trivial trace is zero.

For a general input in the torsion-free class use just the countable support subgroup and the same embedding theorem.
This proves the reductions for the ordinary regular tests, including matrix size and coefficient norm.
For a group-dependent bound, any violating sequence at fixed size and bounded coefficient norm lies in one countable subgroup.
If the determinant test requires a positive matrix with identity augmentation, first use [C560](Yin_C_A0560_v1.md#statement) at \(t=2\) and its inequality (6).
The resulting matrix on the containing group is injective in regular trace when the original matrix was.
At the trivial trace it is identity, hence injective.
Thus both the vanishing of the kernel and any divergence of the logarithm transfer to all nontrivial traces by (5).
This is a conditional implication about a possible divergent input, separate from the finite logarithms in (3).

### Three pairs of generators

Number \(0,+,-\) by \(s=0,1,2\), respectively.
For each of our groups \(H=H_i\) use a sequence \(h_0,h_1,\ldots\) containing every element infinitely often.
For \(H_+\) take a computable enumeration with repetitions of all words of its countable marking, evaluated in \(H_+\).
Choose an integer \(M>2R+2\) common to the three pairs and put
\[
                       p_{s,n}=M2^{3n+s}\qquad(n\ge0).
\]
In the unrestricted product \(H^\mathbb Z\) let \(a\) have value \(h_n\) at \(p_{s,n}\), with identity elsewhere.
Let \(b\) be the translation with \((b f b^{-1})(j)=f(j-1)\) and put
\[
                       G_i=\langle a,b\rangle
                       \le H^\mathbb Z\rtimes\langle b\rangle .
\]
This is the single-overlap calculation of [C555, (5)](Yin_C_A0555_v1.md#two-generators-suffice) with separate sets of positions and with a perfect group as the one base.
The nonzero differences of all the listed positions, even across the three lists, have unique ordered pairs of endpoints.
Divide by \(M\), use the sign to order the two exponents and take the exact power of two in the difference to recover the smaller exponent.
This also gives an algorithm to recognize such differences.

For distinct \(n,m\) the word
\[
 \left[b^{-p_{s,n}}a b^{p_{s,n}},\
                   b^{-p_{s,m}}a b^{p_{s,m}}\right]                \tag{6}
\]
is supported at most at position zero, with value \([h_n,h_m]\) there.
At the other two markings it is the identity by disjointness of the difference sets.
An infinite simple group with two conjugacy classes is nonabelian and perfect, so every element is a finite product of commutators.
We can use distinct positions for the operands.
Thus the copy of \(H\) at zero lies in \(G_i\), and every element in this copy has a word becoming identity at the two other markings.
All its translates by \(b\) give the restricted base
\[
                           N_i=H^{(\mathbb Z)}\le G_i .
\]
This subgroup is normal, since translations and coordinatewise conjugations preserve finite support.

Commutators of distinct translates of \(a\) have finite support.
Modulo \(N_i\) these translates generate a free abelian group with those translates as basis on the integer positions.
In fact each translate has infinitely many nonidentity entries and intersects the supports of finitely many other distinct translates at only finitely many positions.
A nonzero exponent on it gives infinite support since \(H\) is torsion-free.
The shift \(b\) acts by translation on this basis and no nonzero shift is in the base.
This proves \(G_i/N_i=W\) with the stated marking.

Every nontrivial normal subgroup of \(G_i\) contains \(N_i\).
Indeed the centralizer of \(N_i\) is trivial, as a centralizing element has zero shift and at each site must belong to the trivial center of \(H\).
Commuting a nonidentity member of the normal subgroup with a suitable member of \(N_i\) thus gives a nonidentity element of the intersection.
Commuting this element with a single lamp at a noncentral coordinate gives a nontrivial single lamp in the intersection.
Simplicity gives the full lamp by normality, and the shifts give \(N_i\).
Consequently the marked proper quotients are exactly the marked quotients of \(W\).

For words of length at most \(R\), move all shifts to the right.
The translates occurring have shifts in \([-R,R]\).
Distinct such translates have disjoint supports since \(M>2R\).
If the word is trivial in \(W\), then the final shift and all total exponents of these translates vanish, so it is already trivial in \(G_i\).
The converse follows from the quotient.

### Finite-dimensional representations

In every finite-dimensional linear representation of \(H_i\) over any field all matrices are unipotent.
Indeed for \(h\ne1\) every positive power of its matrix is conjugate to it by torsion-freeness and the conjugacy property.
Over an algebraic closure, all positive powers of any eigenvalue belong to the same finite set, so every eigenvalue is a root of unity.
Taking a common power gives only eigenvalues one, hence this holds already for the original matrix.
In characteristic \(p>0\), each unipotent matrix is killed by a sufficiently large power of \(p\), so the conjugacy then gives identity.

Here is a direct argument in characteristic zero.
In size \(d\), let \(D\) be the linear span of \(\rho(h)-I\) for the representation \(\rho\).
It is an algebra by expanding products, and every element has trace zero.
Thus every positive power of each member has trace zero.
The elementary symmetric functions of its eigenvalues vanish by the power sum identities in characteristic zero, so every member of \(D\) is nilpotent.
The finite-dimensional algebra \(D\) is nilpotent as well.
Indeed the descending powers stabilize at some \(J=DJ\).
If \(J\ne0\), take a shortest list generating \(J\) as a left module over the algebra obtained by adjoining identity.
It exists by finite dimension.
Its first generator is a sum of the generators with coefficients on the left in \(D\).
Moving its own coefficient to the other side gives an invertible multiplier since this coefficient is nilpotent.
This removes the first generator, a contradiction.
Hence \(J=0\).
The commutator of \(1+D^r\) and \(1+D^s\) lies in \(1+D^{r+s}\) by multiplication modulo that ideal, so \(1+D\) is a nilpotent group.
The image of the perfect group \(H_i\) in it is trivial, by iterating the commutator condition.
This proves the claim without any finiteness hypothesis on the marking of \(H_i\).

In particular every representation of \(G_i\) in the statement kills \(N_i\).
Any representation of \(W\) pulls back along each marked quotient map.
This proves the full assertion on finite-dimensional representations.

### The regular traces on the two-generator groups

All three groups are torsion-free by their embeddings in the unrestricted wreath products.
For \(G_0\) use [C555](Yin_C_A0555_v1.md#two-generators-suffice) for soficity of the wreath product.
The other two groups contain nonsofic subgroups, so are nonsofic.
For \(G_0,G_+\) the determinant bounds on all powers pass through the unrestricted products and shifts by [the box calculation of C555](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree).
The rank condition passes as in [C559](Yin_C_A0559_v1.md#selecting-the-marking-and-changing-its-degree), using common determinant bounds on products, marked limits and infinite cyclic extensions.
All properties in (2) restrict to subgroups.

For \(G_+\), its word problem is computable from the word problem of the selected countable marking of \(H_+\).
Compute the final shift and the exponent sum at every shift in the input.
If any is nonzero, the quotient \(W\) detects this.
Otherwise only points of overlap of pairs of distinct translates can retain nonidentity entries, and all such possible points can be computed by the difference test above.
At each, evaluate the ordered product of the finitely many site words, using the given word problem.
This proves the reduction, and the jump of the resulting word problem has degree \(0'\) by monotonicity of the jump and the lower bound given by machines ignoring their oracle.

For (3) use the actual formula for the matrices of [C561, (8)](Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity) embedded at position zero of \(G_-\).
They have the form \(F^*F+D^*D\), with
\[
       D=I_{k_N}\otimes S_2(I_2-S_2),\qquad
                   \varepsilon F=I_{2k_N},\quad\varepsilon D=0
\]
from [C560, (4)](Yin_C_A0560_v1.md#the-reducing-summands).
For each group label in \(F,D\) choose a word as in (6) or a product of such words that evaluates to this label at the negative marking and to identity at both other markings.
Take the Gram sum on the word matrices.
This gives a positive integral word matrix with the required three evaluations.
The operator at the negative marking has the same regular spectrum and logarithm as in C561.
The chosen word lifts have no larger coefficient norm in either input matrix.
Put \(L=k_N+\|A_N\|_{\ell^1}\).
The lifted inputs have norms at most \(2L\cdot2^{16}\) and \(2k_N\cdot2^{32}\), respectively, by [C560, (3)–(4)](Yin_C_A0560_v1.md#the-reducing-summands).
Summing their squares gives at most \(8\cdot2^{64}L^2\) before evaluating the words.
It gives \(N^{20001}\) for all sufficiently large \(N\) by [C480](Yin_C_A0480_v1.md#statement).
This proves (3) with \(d_N=2k_N\).
The labels all project trivially to \(W\), proving the last specialization assertion as well.

### Limits and attributions

The two positive constructions with (1) use only the countable conjugator method, with the cyclic HNN step checked above.
For the negative group and for the universal reductions we use [Osin, journal edition, pp. 1–2](../literature/pdf/Osi10.pdf#page=2) for the stated two-generator embedding.
We do not infer preservation of soficity, integral ranks or determinant inequalities from that theorem.
The positive case of the diagonal construction uses only the sofic witnesses and rank conditions supplied by [C558](Yin_C_A0558_v1.md#statement), at the game and expansion source scopes given there.
For the two-generator groups in (2), we assert the determinant bound with the regular trace.
Other traces can factor through \(W\) and need not satisfy that inequality.
The words chosen in (6) to lift a matrix in (3) can depend on that matrix and the chosen markings.
There is no uniform word length claim.

## Current assessment

[Selected decision](#decision-reviewed-proper-quotients)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T05:11 |
| status | open |
| reason | The countable diagonal argument, all-trace assertions, embeddings and comparisons with common proper quotients await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three groups of each kind, all trace and degree assertions, common markings and reductions. |
| argument | [Argument](#argument) | Whole proof including (1)–(6), cyclic HNN extensions, finite powers, the low marking and the quantitative transfer. |
| dependency | [C558](Yin_C_A0558_v1.md#statement) | Finite pair for the diagonal machine, with the stronger positive case. |
| dependency | [C559](Yin_C_A0559_v1.md#argument) | Effective class, diagonal program, low basis and passage of ranks through the unrestricted wreath product. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention, product and extension arguments for soficity and the [determinant bounds](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree). |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN embeddings and torsion-freeness. |
| dependency | [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over infinite cyclic subgroups. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 2 for the graph rank comparison with a direct factor. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Formula (2) for the exact coefficient group and the amenable subgroup of the sofic factor. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral inequality on all sofic groups. |
| dependency | [Osi10](../literature/pdf/Osi10.pdf#page=3) | Journal Corollary 1.2 for the negative group and the general torsion-free reductions. |
| dependency | [C560](Yin_C_A0560_v1.md#statement) | Identity augmentation and the sum of squares. |
| dependency | [C561](Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity) | The negative sequence and the fixed two-generator input group. |
| dependency | [C480](Yin_C_A0480_v1.md#statement) | Coefficient bounds giving (3) before word evaluation. |
| support | [C557](Yin_C_A0557_v1.md#the-specified-acting-group) | Congruence group and direct product application for the initial cyclic group. |
| support | [Countable conjugator construction](../literature/pdf/Osi10.pdf#page=2) | Osi10, p. 1, for the attribution to Higman and the Neumanns. |

### Decision reviewed-proper-quotients

| Field | Value |
| --- | --- |
| date | 2026-12-14T05:25 |
| status | proved |
| reason | The cyclic extensions preserve the extra ranks in the halting case. Countably many conjugacy requirements can therefore be imposed in the diagonal argument. The finite trace decomposition proves the all-trace conclusion. Separate difference sets give the shared quotients and the distinct regular evaluations with the stated costs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three groups of each kind, all trace and degree assertions, common markings and reductions. |
| argument | [Argument](#argument) | Whole proof including (1)–(6), cyclic HNN extensions, finite powers, the low marking and the quantitative transfer. |
| dependency | [C558](Yin_C_A0558_v1.md#statement) | Finite pair for the diagonal machine, with the stronger positive case. |
| dependency | [C559](Yin_C_A0559_v1.md#argument) | Effective class, diagonal program, low basis and passage of ranks through the unrestricted wreath product. |
| dependency | [C555](Yin_C_A0555_v1.md#two-generators-suffice) | Shift convention, product and extension arguments for soficity and the [determinant bounds](Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree). |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN embeddings and torsion-freeness. |
| dependency | [CD11](../audits/literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 over infinite cyclic subgroups. |
| dependency | [C417](Yin_C_A0417_v1.md#conclusions) | Part 2 for the graph rank comparison with a direct factor. |
| dependency | [C459](Yin_C_A0459_v1.md#statement) | Formula (2) for the exact coefficient group and the amenable subgroup of the sofic factor. |
| dependency | [ES05](../audits/literature/ES05/Yin_U001.md#es05-u001) | Integral inequality on all sofic groups. |
| dependency | [Osi10](../literature/pdf/Osi10.pdf#page=3) | Journal Corollary 1.2 for the negative group and the general torsion-free reductions. |
| dependency | [C560](Yin_C_A0560_v1.md#statement) | Identity augmentation and the sum of squares. |
| dependency | [C561](Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity) | The negative sequence and the fixed two-generator input group. |
| dependency | [C480](Yin_C_A0480_v1.md#statement) | Coefficient bounds giving (3) before word evaluation. |
| support | [C557](Yin_C_A0557_v1.md#the-specified-acting-group) | Congruence group and direct product application for the initial cyclic group. |
| support | [Countable conjugator construction](../literature/pdf/Osi10.pdf#page=2) | Osi10, p. 1, for the attribution to Higman and the Neumanns. |
| review | [Independent finding R507](../audits/reviews/Yin_R_A0507_v1.md#finding) | Entire argument including all three groups of both kinds, extra factors, traces, cyclic extensions, finite representations, simultaneous word lifts and reductions. |
| support | [Hun74](../literature/pdf/Hun74.pdf#page=456) | Proposition IX.2.13, pp. 430–431, for the nilpotence step also proved directly for the finite-dimensional algebra. |
