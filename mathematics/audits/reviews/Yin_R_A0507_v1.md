---
author: Yin
---

# Independent review of all traces on the simple groups and the common marked quotients

## Finding

At 2026-12-14T05:21 UTC I independently reviewed for Yin the entire [initial candidate C562 v1](../../claims/Yin_C_A0562_v1.md#decision-initial) dated 2026-12-14T05:11 UTC.
Its unfiltered Git blob was `1d322f32ad608e9f9162e282c5eaa295874a7c97`.
I worked in a separate agent context and took no part in developing the proof.
I received the candidate locator and hash, the review scope and the applicable instructions without development dialogue, proposer defenses or prior findings on the candidate.
I formed my findings from the candidate, the two contracts and the necessary mathematical inputs before consulting previous project reviews or a sample review.
I then compared the unchanged inputs with the findings cited below at their respective scopes.

**The argument establishes the full statement at the indicated external-input scope.**
In particular the sign assertions for all traces concern the simple groups, and the common marked quotients concern the groups constructed with the shift.
The reduction for an injective input of determinant zero is conditional.
This finding makes no Claim or Task decision.

### Adjoining conjugators

The map \(u^j\mapsto v^j\) identifies two infinite cyclic subgroups even if they coincide or intersect nontrivially.
With the convention of [CD11](../literature/CD11/Yin_U001.md#hnn-soficity) one can use the inverse stable letter for \(s_{u,v}\) in (4).
Intervals tile the edge group by translates and have relative boundary tending to zero, as required for Corollary 3.6.
Normal form embeds the base.
A finite cyclic subgroup fixes a vertex since it preserves the center of the finite subtree spanned by one orbit and the action has no inversions.
This excludes torsion by the vertex stabilizers.
I used the general tree facts in [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) with [R304 v5](Yin_R_A0304_v5.md#general-prime-finding), without any compatibility requirement with a congruence group.

For the \(j\)-th replacement put \(L=C^{j-1}\times B^{l-j}\times K\).
Only a finitely generated subgroup of \(K\) is needed for each matrix, since restriction to the support preserves the regular spectral law by right cosets.
Finite congruence reductions separate its elements, so \(L\) and its finite powers are sofic by product models.
[ES05](../literature/ES05/Yin_U001.md#es05-u001) gives precisely the determinant bound required on these powers.
For an integral square \(X\) the positive input \(X^*X\) in the source leads to \((X^*X)^2\), with omitted-zero logarithm \(4\mathcal P(X)\) in the sum trace.

In [C459 (2)](../../claims/Yin_C_A0459_v1.md#statement) substitute \(L,B,\langle u\rangle\) for the coefficient group, sofic group and amenable subgroup and repeat with \(\langle v\rangle\).
This gives both incidences after exchanging factors.
Integral ranks on the current vertex \(B\times L\) restrict to each edge, so both edge regular closures are rank closed.
The stable letter commutes with \(L\) by the edge relation, giving exactly \(C\times L\).
Thus [C417 (5)](../../claims/Yin_C_A0417_v1.md#conclusions) preserves the vertex nullity group \(\mathbb Z\), as checked against [R401](Yin_R_A0401_v1.md#direct-products-cardinalities-and-graph-groups) and [R359](Yin_R_A0359_v1.md#graphs-copies-and-the-kernel-test).
Rank is the column count minus nullity.
The induction starts at the assumed product \(B^l\times K\).
For \(B=\mathbb Z\), the maps \(n\mapsto I+3nE_{12}\) on \(l\) separate blocks together with the \(K\)-block embed that product into one congruence group.
The [JZ19 input](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) applies as in [C557](../../claims/Yin_C_A0557_v1.md#the-specified-acting-group) and [R501](Yin_R_A0501_v1.md#the-specified-acting-group-and-source-limits).

### The countable marking and diagonal program

Every finite word uses names of bounded level.
One can enumerate their finite descriptions, reduce words in the free group and impose its normal subgroup axioms by finite bit tests.
For each pair the failure of (4) also depends on finitely many bits.
The trace tests of [C466](../../claims/Yin_C_A0466_v1.md#a-rational-logarithm-approximation) use a norm bound before substitution and polynomials vanishing at zero.
Taking one finite list of names at a time therefore imposes the determinant constraints on every power.

I checked the rank tests of [C559](../../claims/Yin_C_A0559_v1.md#argument) against [R503](Yin_R_A0503_v1.md#effective-determinant-and-rank-constraints) and [R504](Yin_R_A0504_v1.md#quantifying-over-three-adic-factors).
The sofic extra factor gives the product determinant bound by permutation substitution and division by the site count.
In C559 (3) one first increases \(j\), then \(n\), obtaining arbitrarily narrow rational intervals on finitely many bits.
For a number field of degree \(e\) the power-basis substitution sums \(e\) equal ranks under that determinant bound, so requiring every interval to meet \(e\mathbb Z\) tests integrality of each rank.
The equality of ranks uses [C469](../../claims/Yin_C_A0469_v1.md#applying-the-kernel-test-to-scalar-restriction), and the closed lattice passes to complex coefficients by C476.
The three-adic certificate enumeration supplies exactly the finite extra-factor patterns needed for each test, independently of the size of the marking.
Dovetailing these tests and the torsion exclusions gives a uniformly effectively closed class after imposing the two-letter conditions.

If the simulated machine halts, [C558](../../claims/Yin_C_A0558_v1.md#statement) supplies one marked witness with all the required product ranks.
The preceding HNN step works successively on all nonidentity pairs at a level, assigning the identity to the unused names.
Both the union within a level and the union of levels preserve the properties because each finite test occurs at one stage and the inclusions are injective.
This gives a member with the word still nontrivial.
The inconsistency search needs no effective choice of such a witness.
It halts exactly on empty classes by compactness, so at its own newly chosen index it cannot halt.
The class there is nonempty, and even a sofic realization on just the first two names would contradict the other implication of C558.
I checked these alternatives against [R502](Yin_R_A0502_v1.md#finding).
The surviving word and torsion-freeness force infinitude, and (4) gives one nonidentity conjugacy class.
A nontrivial normal subgroup contains that whole class, giving simplicity here and for the other two groups.

The enumerated bits form a binary sequence.
At each finite stage the extra requirement that one oracle computation diverge is effectively closed, and \(0'\) decides emptiness of that restriction.
Keeping it when possible and interleaving successive bit choices yields a member by compactness.
Its jump is computed by these decisions and computes \(0'\) by ignoring the oracle, as in [R410](Yin_R_A0410_v1.md#word-problem-degrees).

### Traces

For any \(S,T\subseteq[l]\), the value under \(\tau_T\) of the positive product testing \(c_S\) is zero if \(S\not\subseteq T\).
Otherwise it is \((1-1/m)^{|S|}m^{-|T\setminus S|}\), since distinct entries of the average give regular squared norm \(1/m\).
Thus the limit isolates \(c_S\), including for \(S=\varnothing\).
All identity sets occur and classify conjugacy in the product, so the triangular expansion (5) is unique and the coefficients are nonnegative with sum one.

Every Gram spectrum lies in the same compact interval for a fixed matrix, by the coefficient norm.
Linearity on polynomials gives equality of the measures there and hence equality also at the zero atom.
Truncating the logarithm below on the positive half-line alone and subtracting from a common upper bound gives the mixture rule by monotone convergence, discarding zero weights.
For the empty coordinate set the product of positive Gram eigenvalues is the absolute value of the lowest nonzero characteristic coefficient, including the empty product one.
All remaining terms in (1) use the regular bounds on the projected powers.
For \(l=1\) every trace other than \(\varepsilon\) has strictly positive regular weight.
If a matrix with identity augmentation has strictly negative regular logarithm, its logarithm at each such trace equals that value times the positive regular weight.

### The negative example and the reductions

I checked [Osin, Annals of Mathematics 172 (2010), pp. 1–2](../../literature/pdf/Osi10.pdf#page=2) directly.
Page 1 attributes the countable construction to Higman and the Neumanns.
I accept Corollary 1.2 on p. 2 at statement level for any countable torsion-free input, including \(V_*\).
It gives a torsion-free two-generator overgroup with exactly two conjugacy classes.
Regular convolution on every right coset is a copy of the subgroup operator and the trace samples the identity coset.
An embedding also preserves the distinct group labels, hence size and coefficient norm.
For failure of a group-dependent bound at fixed size and bounded norm, the union of the supports of a violating sequence generates one countable subgroup, so one overgroup works for the entire sequence.
This argument concerns existence of bounds and requires no algorithm selecting such a sequence.

I checked the uses of [C560](../../claims/Yin_C_A0560_v1.md#statement) and [C561](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) against [R505](Yin_R_A0505_v1.md#finding) and [R506](Yin_R_A0506_v1.md#finding) on their respective initial blobs `4608cffc11615f1ecca8bbb9f4d42e74d4609a0d` and `cd124e2eb44f5aee6c6dd26ac7e084e175b0b3aa`.
For \(V_*=V(U)\), the projected lists of C561 (4) remain free because the only nonloop uses the two residues absent from the loops, and every loop label has infinite order.
The amalgam embeds \(U\), and the tree argument conjugates every finite subgroup of the amalgam into \(U\).
Thus \(V_*\) is countable and torsion-free.
The finitely presented torsion-free group \(U\times\Gamma\) embeds in \(U\) by [C413's use of Chiodo](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words), checked in [R355](Yin_R_A0355_v1.md#source-completeness-and-limits).

For \(t=2\), the relator matrix in C560 kills a column of rank one, has injective entry \(1+a\) and augmentation determinant \(-1\).
Consequently \(S_2\) has support trace one and identity augmentation.
Its logarithmic integral over the positive spectrum is finite by comparison with the equal-rank entry \(1+a\) and invertible constant normalization.
On its kernel the trace factor is one and \(T\) acts as \(A^*A\).
On its positive spectrum the lower bound \(\lambda^2/(9L^2)\), \(L=k+\|A\|_{\ell^1}\), excludes another kernel and controls the negative logarithm.
Bounded invertibility of \(A\) supplies a uniform lower bound near \(\lambda=0\) by continuity.
Thus the nullity is unchanged and the logarithm is \(2\mathcal P(A)+e\), with \(|e|\le80k\log(4L)\).
This gives C560 (6) by division by two and preserves divergence even for a singular input.
For an injective divergent input the regular and trivial zero atoms both vanish, so (5) transfers injectivity and divergence simultaneously to every nontrivial trace.

### The three markings

For a nonzero difference divisible by \(M\), write its absolute value divided by \(M\) as \(2^u q\) with \(q\) odd.
The quotient \(2^u q\) is a difference of powers of two exactly when \(q+1=2^v\) for \(v\ge1\).
The sign orders the exponents \(u,u+v\), and their residues modulo three determine the lists.
In (6) the translation by \(-p_{s,n}\) places \(h_n\) at zero, and this calculation excludes every other common site and all common sites on the other markings.
Each \(H_i\) is infinite simple, hence nonabelian, centerless and perfect.
Products of commutators with operands at distinct positions therefore give every single lamp with trivial evaluations at the other two markings.
Conjugating by the shift gives \(N_i\), normal under shifts and all coordinate conjugations.

In a finite product of distinct translates a nonzero exponent leaves infinitely many nonidentity entries away from all overlaps by torsion-freeness and repetition.
Their pairwise commutators have finite support.
Thus modulo \(N_i\) they freely generate the restricted abelian base and the independent shift gives exactly \(W\).
An element centralizing \(N_i\) must preserve every site and centralize the full lamp there, hence is the identity.
Two successive commutators therefore put a nonidentity single lamp into any nontrivial normal subgroup, first by intersecting with \(N_i\) and then by choosing a noncommuting value at one occupied site.
Simplicity and translation give all of \(N_i\).
Conversely every quotient of \(W\) kills this nontrivial subgroup of \(G_i\), and all finite images are proper since \(W\) is infinite.

For a word of length at most \(R\) all shifts lie in \([-R,R]\), so \(2R<M\) makes the supports of distinct translates disjoint.
Zero final shift and zero exponent at each shift then suffice as well as being necessary.
For longer words passing those tests, a site occupied by just one translate still cancels.
All possible overlaps are computable from the differences, and the original order of factors gives a finite word at each such site.
Enumerating words of the chosen countable marking with repetitions requires no equality test.
Thus the word problem of \(G_+\) reduces to that of \(H_+\), and monotonicity of the jump gives lowness.

### Representations and regular bounds

Every positive power of a nonidentity lamp value is conjugate to it.
The finite eigenvalue set over an algebraic closure thus contains all positive powers of each of its nonzero members.
A common power makes every eigenvalue one, and conjugacy gives unipotence of the original matrix.
In characteristic \(p>0\) a power \(p^j\) at least the matrix size makes that matrix the identity, so conjugacy gives triviality.

Over a field \(F\) of characteristic zero the span \(D\) in the proof is closed under multiplication by expanding \((\rho(g)-I)(\rho(h)-I)\).
All positive powers of each \(X\in D\) have trace zero by unipotence of the group image and linearity on the span.
The formal logarithmic derivative of \(\det(I-zX)\) is \(-\sum_{j\ge1}\operatorname{Tr}(X^j)z^{j-1}=0\), so the determinant is constant and \(X\) is nilpotent.
At stabilization \(J=DJ\), coefficients expressing the first module generator in terms of a minimal list lie in the ideal \(D\) of \(FI+D\).
Subtracting its own term gives an invertible multiplier by the finite geometric series and contradicts minimality unless \(J=0\).
For attribution I checked [Hungerford, Proposition IX.2.13, pp. 430–431](../../literature/pdf/Hun74.pdf#page=456) in the 528-page Springer scan.
The nil ideal assertion applies since \(FI+D\) is finite-dimensional and hence left Artinian.
The local proof suffices independently.
Successive commutators increase the ideal power, so the perfect image is trivial.
Every finite-dimensional representation of \(G_i\) therefore kills each lamp and factors through \(W\), and every such representation of \(W\) pulls back with the same marked pair.

Projection to the shift and then to individual coordinates excludes torsion.
For \(G_0\) the finite coordinate models and the interval construction of [C555](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) give soficity by choosing the common base approximation after the interval.
The other groups contain their nonsofic lamps.
For (2), finite projections of the unrestricted product separate any fixed list of required differences.
The determinant tests pass to all powers and then through boxes in the shift quotient, as checked in [R498](Yin_R_A0498_v1.md#effective-classes-finite-powers-and-degrees) and [R499](Yin_R_A0499_v1.md#two-generators-effective-compactness-and-the-determinant).
Each fixed Gram polynomial has the original diagonal trace off a boundary of vanishing relative size, with norm bounded independently of the box.
The same projections on successive finite marked balls have integral ranks and common determinant constant zero, so [C476](../../claims/Yin_C_A0476_v1.md#statement) with [R418](Yin_R_A0418_v1.md#marked-convergence-and-the-atiyah-implications) gives integral complex ranks in the limit.
Adjoining one shift at a time gives ranks as limits of integer differences of finite section ranks by [C509 (1)](../../claims/Yin_C_A0509_v1.md#statement) and [R452](Yin_R_A0452_v1.md#height-coordinates-and-rank).
These properties restrict to the marked subgroups.
The trace restriction in (2) matters since the character of \(W\) sending the lamp to \(z\) on the unit circle with \(0<|1-z|<1\) and the shift to one gives \(1-a\) a negative logarithm.

### Word matrices and the coefficient bound

I used [C480](../../claims/Yin_C_A0480_v1.md#statement) with [R422](Yin_R_A0422_v1.md#torsion-free-polynomial-loss).
Its summable inverse is bounded in regular convolution.
Here \(k=k_N\), \(L\le2N^{10000}\) and \(d_N=2k\) has exactly the bounds of (3).
For sufficiently large even \(N\) the preceding formula gives \(-\infty<\mathcal P_{H_-}(T(A_N,2))\le-kN/2+80k\log(4L)\le-kN/3=-d_N N/6\).
Hence \(H_-\) cannot be sofic by ES05.
Any one of these matrices works for all nontrivial traces on \(H_-\) by (5).

Lifting the labels of \(F,D\) separately realizes the original matrices in the lamp at zero in \(G_-\), with the same regular spectral law for the Gram sum by right cosets.
At both other markings and in \(W\) the lifted factors have their augmented values \(I_{2k},0\).
Taking the two Gram matrices after lifting ensures positivity even before evaluation.
The identity specialization passes to every proper quotient and every finite-dimensional linear representation of \(G_-\), also after reducing the integer coefficients in positive characteristic.
The sum of absolute coefficients cannot increase under the chosen one-word substitution for each label.
Before evaluation the lifted factors satisfy
\[
  \|\widetilde F\|_{\ell^1}\le2L\,2^{16},\qquad
  \|\widetilde D\|_{\ell^1}\le 2k\,2^{32}.
\]
Squaring the full second bound gives \(4k^2\,2^{64}\), while the sharper intermediate \(4k\,2^{64}\) of C560 follows by squaring each diagonal block separately.
For sufficiently large \(N\) the full norm estimate gives
\[
    \|T_N\|_{\ell^1}\le4L^2\,2^{32}+4k^2\,2^{64}
                  \le8\,2^{64}L^2\le2^{69}N^{20000}\le N^{20001}.
\]
No bound on word length is needed.

### Source coverage and limits

I found no missing substantive source input for these deductions.
I used the existing source inspections for CD11, ES05 and JZ19 and accepted their stated results at the applications above.
The C558 inputs retain the [weak nonhalting bound of BCV24](../literature/BCV24/Yin_U001.md#bcv24-u001) and the [cyclic ordering for EJZ10](../literature/EJZ10/Yin_U001.md#the-order-of-the-three-subgroups).
I did not re-audit the complete game compression, expansion, approximation or embedding theorems.
I checked the computability arguments mathematically without computing the diagonal code or an oracle marking.
The examples in (3) have finite logarithms and varying sizes, leaving individual divergence and lower bounds at fixed size and bounded coefficient norm unsettled.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A0562_v1.md#decision-initial) | Open candidate of 2026-12-14T05:11 UTC and the stated inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0562_v1.md#statement) | Both triples, all powers and traces at the stated scopes, word problem degrees, common quotients, representations, estimates and universal reductions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0562_v1.md#argument) | Whole proof of (1)–(6), including the cyclic HNN step, enlarged effective class, marked comparisons, positive lifts and conditional divergence. |
| [Finding](#finding) | [C558](../../claims/Yin_C_A0558_v1.md#statement) | Uniform finite pair, integral product ranks in the halting case and exclusion of every sofic solution in the nonhalting case. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#argument) | Effective determinant and rank constraints, three-adic factors, diagonal algorithm, low basis and ranks through the shift. |
| [Finding](#finding) | [C555 shifts](../../claims/Yin_C_A0555_v1.md#two-generators-suffice) | Translation convention, single overlap and soficity of unrestricted wreath products. |
| [Finding](#finding) | [C555 powers](../../claims/Yin_C_A0555_v1.md#the-determinant-family-and-changes-of-word-problem-degree) | Finite projections, box compression and integral determinant bounds. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Normal form, vertex embeddings, tree stabilizers and absence of inversions. |
| [Finding](#finding) | [CD11](../literature/CD11/Yin_U001.md#hnn-soficity) | Corollary 3.6 at both cyclic inclusions with a sofic base. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#conclusions) | Part 2, rank-closed edges and equation (5) with one vertex and one loop. |
| [Finding](#finding) | [C459](../../claims/Yin_C_A0459_v1.md#statement) | Equation (2) with coefficient group \(L\), sofic factor \(B\) and either cyclic subgroup. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5, positive singular values and sum trace on sofic groups. |
| [Finding](#finding) | [Osi10](../../literature/pdf/Osi10.pdf#page=3) | Journal Corollary 1.2 on p. 2 for the negative group and the torsion-free reductions. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#statement) | At \(t=2\), positivity, nullity, augmentation, inverse, logarithm and bound transfer in (6). |
| [Finding](#finding) | [C560 factors](../../claims/Yin_C_A0560_v1.md#the-reducing-summands) | Formula (4), spectral summands and separate coefficient estimates before taking word Gram matrices. |
| [Finding](#finding) | [C561 group](../../claims/Yin_C_A0561_v1.md#the-two-universal-groups) | Torsion-free \(V_*\) and embedding of \(U\times\Gamma\). |
| [Finding](#finding) | [C561 matrices](../../claims/Yin_C_A0561_v1.md#large-losses-with-all-finite-dimensional-evaluations-equal-to-the-identity) | Formula (8) on the fixed torsion-free group, with identity augmentation and bounded inverse. |
| [Finding](#finding) | [C480](../../claims/Yin_C_A0480_v1.md#statement) | Initial size, coefficient, inverse and regular logarithm bounds. |
| [Finding](#finding) | [C557](../../claims/Yin_C_A0557_v1.md#the-specified-acting-group) | Congruence group and block sums for all powers of the initial cyclic group. |
| [Finding](#finding) | [Countable construction](../../literature/pdf/Osi10.pdf#page=2) | Osin's attribution on p. 1 of the iterated HNN construction. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=456) | Proposition IX.2.13 for the nil ideal of the unital matrix algebra generated by the image, as attribution only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Torsion-free rectangular complex nullity test and its normalization. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Individual finiteness and bounds in terms of size and coefficient norm in the torsion-free class, with the zero atom omitted. |
