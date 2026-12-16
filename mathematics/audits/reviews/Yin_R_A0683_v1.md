---
author: Yin
---

# Sparse binary character projections and the normalization of terminal mass

## Finding

At 2026-12-16T02:00 UTC I completed the independent mathematical check for Yin of the [initial C732 v1](../../claims/Yin_C_A0732_v1.md#decision-initial), unfiltered Git blob `52e50144bc9a35f03cd8747cdb3d3e85eeda50b1`.
I worked in a separate agent context and took no part in developing the proof.
I formed and reported my first findings from the fixed candidate, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), the rules and necessary mathematical inputs before consulting prior project reviews.
I received no development dialogue, drafts, proposer defenses or prior verdict on this candidate.

The proof establishes exact selection of every prescribed set of size at most \(N^{1-\eta}\) for each fixed \(\eta>0\), including the auxiliary zero character, the affine construction on the indicated corner and the applications to common orbit lengths.
The overgroups and group labels may vary, and no determinant class hypothesis is needed.
The separate path estimate (3) and its displayed consequence hold.
The ensuing claim about a fraction of the interval is false at the generality of C720 if the fraction is measured relative to \(\tau(Q)\).
It holds with the extra mass hypothesis of C706 (6).
This issue does not enter the construction.
This finding covers v1 only and makes no Task completion assessment.

### Deterministic paths

A repeated vertex forces periodic continuation, and two paths meeting at a vertex have the same terminal because the rule is single valued and stops there.
Choosing one length \(l\) path per terminal therefore uses \(l+1\) different atoms per terminal with equal weights, proving the trace bound.
For every fixed \(l\), a prescribed word translates its finitely many admissibility tests to the terminal by conjugation.
The resulting projections commute on the partition.
Intersections, complements and the union over words preserve a bound depending only on \(l\), the fixed number of choices and the uniform Fourier bound.

I rechecked [C720 (5)](../../claims/Yin_C_A0720_v1.md#fourier-coefficients) directly.
The coefficients of \(Q-uE\) along a conjugation orbit have mean zero over one period and consecutive differences at most \(2/q\).
A coefficient of magnitude \(b>0\) forces at least \(\lfloor bq/4\rfloor+1\) distinct labels of magnitude at least \(b/2\), since a finite orbit of length \(a\) has mean zero and hence \(b\le 2a/q\).
Their squared sum is at most \(u\) by orthogonality of the \(P_j\).
Pairing the resulting uniform bound with \(Z_l\) gives \(\tau(QZ_l)/u\le \tau(Z_l)+4C_l(q/n^2)^{1/3}\).
First take the upper limit for fixed \(l\), then let \(l\) tend to infinity.
This gives overlap \(o(u)\) for terminals reached by uniformly long paths, also allowing short paths with the stated negligible contribution.
For a starting projection of vanishing trace and bounded coefficient norm the finitely many short translates contribute \(o(u)\) by the same estimate.
If in addition \(q\tau(P_0)\) stays bounded below by a positive constant as in [C706 (6)](../../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection), then \(\tau(Q)=u q\tau(P_0)\) gives the claimed \(o(\tau(Q))\) overlap in both cases.

For a counterexample without this lower bound, take the binary character space \(K^2\) for \(K=\mathbb F_{2^m}\), a primitive element \(g\) and \(q=2^m-1\).
Let the two generators \(h,s\) of \(\mathbb Z^2\) multiply respectively the first and second character coordinates by \(g\) in the corresponding semidirect product with the dual group.
Take \(P_0\) at \((1,1)\) and \(n=\lfloor q^{2/3}\rfloor\), so \(n^2/q\to\infty\) but \(q\tau(P_0)=q/(q+1)^2\to0\).
Declare \(y=0,1\) terminal and apply \(s\) everywhere else, where \(y\) denotes the second coordinate.
Each individual slice test has Fourier norm one, being a signed subgroup average.
From \(y=g\), a starting set of trace \(1/(q+1)\), the paths all take \(q-1\) steps to reach \(y=1\).
Their endpoints contain all of \(Q\).
Thus the unqualified relative assertion in v1 cannot be adopted.

### Coordinate images and the zero character

The support convention in [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) takes the closure of the coordinate image.
For a fixed system even the scalar expression is uniform.
Starting at \(P=I\), imposing a row \(w\) on the current solution projection replaces \(P\) by
\[
 P-Pw^*(wPw^*)^{[-1]}wP.
\]
The subtracted term is the initial support of \(wP\), contained in \(P\).
The selected coordinate image has projection equal to the support of the corresponding diagonal entry of the final \(P\).
Thus no uniform bound on the auxiliary solutions is necessary.
Joins are supports of sums of projections, and the identity and infinite cyclic choices give the stated constant switches.

The ring \(\mathbb F_2[t]\) is unital and finitely generated, and elementary commutators produce successive powers of \(t\) in every root position using a third index.
Evaluation at a primitive element is onto, so the action pulled back to the orthogonal complement of constants has no nonzero invariant vector.
For \(|Y|\le|\Gamma|/2\) the squared displacement bound is at least \(\kappa^2|Y|/2\).
Half that displacement squared counts new points, giving (1) with the identity included.

In coordinates \(\gamma n\) the row \(\gamma\) uses the weight indexed by \((j,s,\gamma^{-1})\), with a distinct index for every occurrence of a repeated \(s\).
The column is \(s^{-1}\gamma\), so all edges have separate torus variables.
Transitivity on nonzero columns gives the stated fraction strictly below one half for \(D_v\) when \(v\ne0\).
The weighted maximum bound contributes \(\epsilon |X|/(1+\epsilon)+|Y_j|\) in block \(j\), enough in total to match all columns.
A matching monomial determines every edge at a \(y_j\) column, and each remaining row has only one possible \(x\) column.
Thus a minor is nonzero and its zero set has Haar measure zero by induction on the variables.
For \(v=0\) the identity edges similarly give invertible \(B_j\) almost everywhere.
Fiberwise kernel and support projections consequently give exactly \(p_0\).
The normal abelian subgroup has finite index, so the extension is virtually abelian.
The remaining at most two coordinates use ordinary averages.
Independent affine equations remain independent together with the extra involution after the indicated basis change, and its negative corner imposes the required signs.

### Four generators and the labelled graph

The involution preserves the order at \(T=0\), so the determinant summands have opposite valuation parity when both are nonzero.
Multiplying matrices with top rows \((a,b)\) and \((c,d)\) gives top row \((ac+Tb\sigma(d),ad+b\sigma(c))\) and the prescribed bottom row.
The adjugate divided by the \(\sigma\)-invariant determinant gives the inverse for every nonzero matrix of this form.
Both \(P_i\) and the diagonal letter have this form.
The top coefficient of a letter has kernel the image line of its inverse's top coefficient.
Distinct slopes therefore prevent a zero top product along a reduced word, including repeated identical letters.
A nonempty sum of indexed prefixes has a unique largest degree and hence nonzero determinant.

After clearing all \(j\) denominators, the determinant multiplied by \(t^{2j}\) has degrees at most \(4j\) in \(t\) and \(O(j)\) in \(T\).
Some coefficient in \(T\) stays nonzero at a primitive \(t\) of degree \(r>4R\).
The \(8^j 2^{j+1}\) bound counts all words and subsets, and \(R16^R=O(r2^{r/2})\) leaves a simultaneous specialization avoiding the finitely many exceptional slopes and denominators as well.

For either pair the second eigenbasis has all entries nonzero in the first.
The off-diagonal product in \(B(x)\) is a nonzero constant times \((x+x^{-1})^2\), with fibers of size at most two, and each individual entry has only boundedly many zeros.
The prescribed square for \(y\) annihilates the lower left entry.
Vanishing of the upper right as well would equate the two off-diagonal products by the determinant identities.
Diagonal multiplication and conjugation by all diagonals now give every upper transvection by bijectivity of squaring.
Reversing the basis order gives the lower ones, proving generation.

A nonzero matrix vertex has a nonzero column, so the prefix calculation excludes all nontrivial binary linear relations among its successive vertices on reduced paths up to length \(R\).
It excludes short reduced circuits in particular.
Two different starts with matching labels would give a nonzero difference annihilated at all \(L_0+1\) successive vertices by every row of \(C\).
The inverse labels still specify the signs and both endpoint colours.
The union bound has binary logarithm at most \(2lr+3L_0-b(L_0+1)\), which tends to minus infinity since \(L_0=\lfloor r/64\rfloor\) and \(b=256(l+1)\).

### Splitting and the two copies

The \(l\) homogeneous bit constraints leave a nonzero first row for \(2r>l\).
Pairing with one nonzero column also realizes the opposite bit value, and either row extends to determinant one.
By generation, the red and blue graphs separately connect their respective copies of each orbit, and they share a vertex in the opposite test set \(E\).
Splitting preserves local injectivity into the unsplit graph.
Every oriented edge has a unique lift, so two immersed paths of length at least \(L_0\) with the same label agree by uniqueness in the unsplit graph.
The labelling is reduced because each signed symbol specifies at most one edge from each vertex.
Both maps of a piece on a simple circuit must therefore be immersed.
Even across components the piece length is below \(L_0\le R/8\), whereas every simple circuit has length greater than \(R\).
This gives graphical \(C'(1/6)\) and the component injections for the one group defined by all closed paths.

The fixed number of bit tests reads \(D_i\) before the shift, since the character at \(\gamma\) is \(\gamma v\).
The relation \(p(w)=p(v)g\) gives \(p(w)^{-1}=g^{-1}p(v)^{-1}\), exactly the required left transport.
Each pair generates \(\Gamma\), so its solutions on the \(\Gamma\) coordinates are determined by one value even for vertices with stabilizers.
The common vertex in \(E\) identifies the two free values.
There is no output at zero or at an unsplit vertex.
A split vertex has rank two and hence trivial stabilizer, giving exactly one output coordinate in that fiber.
For its two images \(a,b\) in \(H\), the orthogonal complement of the range of \(a^{-1}-b^{-1}\) is the kernel of \(a-b\), the space of vectors fixed by \(b^{-1}a\ne e\).
The product of these elements in the two free factors has reduced powers of length twice the exponent.
A common fixed vector is constant on infinite translation orbits and must vanish in \(\ell^2\).
Consequently the join fills the entire designated coordinate, including when either individual range is nonclosed.

### Covering and periods

There are \((2^{2r}-1)(2^{lr}-1)/(2^r-1)\) rank one matrices.
Two distinct nonzero binary vectors are independent, hence after fixing the first image each remaining image is uniform among \(N-2\) possibilities.
The stated rank failure and orbit collision bounds follow with \(|\Gamma|=2^r(2^{2r}-1)\).
With \(2l\eta>3\), the union bound after \(k\) independent changes has exponent \(2l-k\delta<0\) in \(2^r\).
Assigning a point to any successful change enforces the required orbit restriction in that part.
The dummy coordinates cost at most a fixed factor \(2^{2l}\), and selecting all their values gives exactly the original projection under inclusion.
Zero, empty sets, \(m=0\), the case \(\eta>1\) and the bounded smaller dimensions all admit the stated finite alternatives.
All amalgamations use injections, and right cosets give copies of each original operator, preserving supports and traces.

Conjugation acts by the specified dual permutation.
The quotient onto the infinite cyclic group separates \(h^jA\) from the identity for \(j\ne0\), proving the mixed trace identity before inclusion.
Each orbit contributes \(q\) equal atoms to the selected orbit mass.
For primitive multiplication that mass is \(1-2^{-m}\), and the example has \(n\le 2^{5m/8}\), \(nd/q\to1/16\) and
\[
 \frac{n_m d_{m+1}+n_{m+1}d_m}{q_m}\longrightarrow
 \frac{2^{3/8}+2^{5/8}}{16}<1.
\]
Also \(\log q=o(d)\) and \(d=o(n)\).
Thus \(c=1/32\) works eventually and the interval error is zero.
Consecutive periods satisfy \(q_{m+1}=2q_m+1\), so the divisibility hypothesis of C706 (1) remains outside this example.

### Sources and reuse

I checked [Gruber, arXiv:1210.0178v2, pp. 2–4](../../literature/pdf/Gru15--arxiv-v2.pdf#page=3), Definitions 1.1–1.3, [Lemma 2.3 and the preceding implication](../../literature/pdf/Gru15--arxiv-v2.pdf#page=7) and [Lemma 4.1, pp. 25–26](../../literature/pdf/Gru15--arxiv-v2.pdf#page=25).
The finite alphabet, closed-path presentation and two distinct maps defining a piece agree with this construction.
The implication gives \(C(7)\), hence \(Gr(6)\), and the injection applies within each component of the whole graph as also used on p. 26.
No separation of different components in the Cayley graph is required.

I checked [Ershov and Jaikin-Zapirain, arXiv:0809.4095v2, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) at rank three and the [Kazhdan pair inequality, BJ26, p. 2](../../literature/pdf/BJ26.pdf#page=2) on the quotient representation.
[Hall, Theorem 1, p. 27](../../literature/pdf/Hal35.pdf#page=2) permits repeated neighbor sets in the finite family indexed by columns.
The v1 link opens the preceding setup on p. 26, and [R107](Yin_R_A0107_v1.md#whole-argument-finding) concerns a different matching.
I checked the finite field construction by the distinct roots of \(X^{2^r}-X\) and cyclicity and primitive generation in [The Stacks Project, §9.18, Tag 09HY](https://stacks.math.columbia.edu/tag/09HY).
I checked [Robinson, second edition, 6.4.1–3, pp. 186–188](../../literature/pdf/Rob96.pdf#page=203) for the embeddings and reduced powers, and [JZ19, Proposition 3.2](../../literature/pdf/JZ19.pdf#page=14) for the support identities in the [affiliated ring conventions](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
I accept these external inputs at the stated scopes after checking their statements and applicability, without a full review of their proofs.
I found no unresolved source dependency.

For C482, C483, C516, C649, C698 and C706 I reproduced the initial candidate hashes by restoring the initial decision selector, omitting later decisions and using LF endings.
The corresponding independent findings apply here only to the [finite field orbit](Yin_R_A0424_v1.md#fixed-word-matrix-finding), [elementary identities and Kazhdan convention](Yin_R_A0425_v1.md#finding), [coordinate supports](Yin_R_A0459_v1.md#finding), [amalgam normal form](Yin_R_A0600_v1.md#finding), [primitive multiplication](Yin_R_A0649_v1.md#finding) and [period and interval hypotheses](Yin_R_A0657_v1.md#finding).
For C720 this reconstruction did not reproduce the original hash after the reported locator edits.
I checked the Fourier argument above against the actual proof and the corresponding calculation in [R671](Yin_R_A0671_v1.md#finding), without relying on byte identity or the other conclusions of C720.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse sets](../../claims/Yin_C_A0732_v1.md#arbitrary-sparse-subsets) | All dimensions and fixed positive savings, with varying overgroups and labels. |
| [Finding](#finding) | [Zero character](../../claims/Yin_C_A0732_v1.md#extracting-a-binary-address-by-a-fixed-expression) | Equations (1)–(2), fixed expression, affine corner and extensions. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_A0732_v1.md#a-restriction-on-deterministic-paths-from-the-selected-address) | Estimate (3), its proof and the limit in units of u, with a counterexample to the unqualified relative conclusion. |
| [Finding](#finding) | [Generators](../../claims/Yin_C_A0732_v1.md#four-generators-of-a-finite-linear-group) | Prefix sums, simultaneous specialization and generation by each pair. |
| [Finding](#finding) | [Colouring](../../claims/Yin_C_A0732_v1.md#a-colouring-by-a-fixed-number-of-binary-coordinates) | Path separation, signs and probability bound for (4). |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_A0732_v1.md#separating-two-values-at-one-vertex) | All graph, presentation, fiber and support arguments through (5) and the two copies. |
| [Finding](#finding) | [Covering](../../claims/Yin_C_A0732_v1.md#covering-an-arbitrary-sparse-set) | Rank failure and orbit collisions, fixed choices, padding and amalgamation. |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_A0732_v1.md#application-to-the-period-of-a-multiplicative-generator) | Selection and mixed traces, primitive orbit example and nondivisibility. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Relative inverses, coordinate images and supports. |
| [Finding](#finding) | [Ershov and Jaikin-Zapirain](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) | Theorem 1.1 over the polynomial ring in one variable. |
| [Finding](#finding) | [C483](../../claims/Yin_C_A0483_v1.md#the-finite-quotient-test) | Elementary generation and property (T) input. |
| [Finding](#finding) | [C482](../../claims/Yin_C_A0482_v1.md#storing-all-steps-on-a-cyclic-orbit) | Finite field existence and cyclic units. |
| [Finding](#finding) | [Hall](../../literature/pdf/Hal35.pdf#page=1) | Setting on p. 26 and Theorem 1 on p. 27, applied to columns. |
| [Finding](#finding) | [C720](../../claims/Yin_C_A0720_v1.md#statement) | Hypotheses, interval trace and normalization for (5). |
| [Finding](#finding) | [Fourier bound](../../claims/Yin_C_A0720_v1.md#fourier-coefficients) | Direct verification of (5). |
| [Finding](#finding) | [Gruber](../../literature/pdf/Gru15--arxiv-v2.pdf#page=3) | Definitions 1.1–1.3 and Lemmas 2.3 and 4.1 for the split graph. |
| [Finding](#finding) | [C649](../../claims/Yin_C_A0649_v1.md#a-calibration-and-the-remaining-question) | Embedded factors and preservation by restriction to right cosets. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#intervals-in-group-extensions) | Period and mass of the unrestricted binary example. |
| [Finding](#finding) | [C706](../../claims/Yin_C_A0706_v1.md#cost-of-the-interval-projection) | Conditions (6)–(7) including the required positive orbit mass. |
| [Finding](#finding) | [Degree conditions](../../claims/Yin_C_A0706_v1.md#statement) | Inequalities and divisibility in (1). |
