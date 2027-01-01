---
author: Yin
---

# Moving abelian subgroups forced by two order inequalities

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route) on 1 January 2027 UTC, I tested the finite orbits in [C2898](Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets).
A set with few differences has many points at comparable distances from the origin.
A linear action carrying a positive fraction of the words to those points with bounded multiplicities would therefore have to avoid fluctuations of the logarithm of the norm.
The compact projective case needs a separate argument even after passage to a suitable real quotient.
It leads to a set on a sphere with too few differences.

## Statement

### A restriction on images of an abelian subgroup

Let \(F=\mathbb F(a,b)\) act by automorphisms on a torsion-free discrete group \(G\).
Assume every nonidentity element of \(G\) has cyclic stabilizer in \(F\), allowing the trivial group.
Take positive words, with the suffix acting first.
Write \([J]\) for the commensurability class of a nontrivial finitely generated abelian subgroup, using finite index of the intersection in each group.

If \([J]\) has finite \(F\)-orbit, there is some \(z\in J\setminus\{1\}\) with the following property.
For any fixed \(\epsilon>0,\ K<\infty\), at all sufficiently large \(m\) there is **no** set \(W_m\) of positive words of length \(m\) satisfying
\[
  \begin{split}
      &|W_m|\ge\epsilon 2^m,\qquad
           B_m=\{w(z):w\in W_m\}\text{ consists of commuting elements},\\
      & |B_m^{-1} B_m|\le K2^m .                                     \tag{1}
  \end{split}
\]
The commuting condition and the difference bound concern just one length at a time.
No common lattice or bounds on commensuration indices are required.

### Consequences for small singular values

Take \(P\in M_k(\mathbb CG)\) a positive contraction with positive definite numerical identity coefficient.
Use regular left convolution and trace \(\mathrm t\) summed on matrix diagonals.
Assume, for \(C\ge1\),
\[
                (aP)^2\le C P,\qquad (bP)^2\le C P .
\]
Put
\[
       p(t)=\mathrm t\mathbf1_{[0,e^{-t}]}(P),\qquad
       \Lambda=\langle a^{-j-1}ba^j:j\ge0\rangle .
\]
Suppose \(\limsup_{t\to\infty}t p(t)>0\).
Use the labels \(g\), common suffixes \(v_0,\ldots,v_r\) and groups
\[
           J_g=\langle v_0(g)^{-1}v_i(g):1\le i\le r\rangle
\]
in [C2898 (2)–(3)](Yin_C_A2898_v1.md#actual-cosets-and-common-suffixes).
Then **no nontrivial subgroup** of \(J_g\) or \(v_0(g)J_gv_0(g)^{-1}\) has a class with finite \(F\)-orbit.

In particular both the first and third classes in each triple constructed from those groups in [C2898 (4)](Yin_C_A2898_v1.md#the-classes-and-cosets-seen-by-the-action) have infinite \(F\)-orbit and finite \(\Lambda\)-orbit.
For either one, let \(E\) be that finite \(\Lambda\)-orbit.
The sets
\[
              E_i=a^i E,\qquad i\ge0,
\]
are pairwise disjoint and satisfy \(a E_i=b E_i=E_{i+1}\).
One can also find such a sequence, possibly of smaller rank, with all classes of a single rank at least two and with trivial intersection of any two subgroups representing distinct classes in the sequence.

Consequently, if every class with finite \(\Lambda\)-orbit has finite \(F\)-orbit, then
\[
                              p(t)=o(1/t).
\]
In particular this holds if only finitely many classes have finite \(\Lambda\)-orbit, including the single-class case regardless of the rank or commutation of roots.
It excludes under those conditions any injective \(A\in M_k(\mathbb CG)\) satisfying
\[
             AA^*=\lambda\,a^{-1}(A)b^{-1}(A)^*,\qquad|\lambda|>1 .
\]
The little-oh conclusion does not by itself give integrability of \(p(t)\).
The original two torsion-free questions remain open.

## Argument

### Two elementary bounds for a finite set

Let \(B\) be a finite nonempty set of nonzero vectors in a real Euclidean space and suppose \(|B-B|\le D|B|\).
Choose a median radius \(r_0\) so at least half the points have norm at most \(r_0\) and at least half have norm at least \(r_0\).
Among the points of norm greater than \(2r_0\), take one of smallest norm \(R\), remove those up to \(3R\), and repeat.
Translating the set of points of norm at most \(r_0\), with a minus sign, by each chosen point gives disjoint subsets of \(B-B\).
Indeed the chosen norms differ by more than \(2r_0\).
There are at most \(2D\) choices.
Together with the interval \([r_0,2r_0]\) they show that for some \(R>0\),
\[
             |\{x\in B:R\le\|x\|\le3R\}|\ge |B|/(4D+2).              \tag{2}
\]

If \(B\) lies on one Euclidean sphere, then its size is bounded in terms of \(D\) and the dimension alone.
For \(|B|\ge2\) some nonzero difference \(y\) occurs on at least \((|B|-1)/D\) ordered pairs.
The first coordinates of those pairs lie in the intersection of the sphere with its translate by \(y\), hence on a sphere in an affine hyperplane, possibly a point.
Indeed subtraction of the squared distance equations gives a nontrivial linear equation.
Those first coordinates form a set of size at least \(|B|/(2D)\) with at most \(2D^2\) times its size in differences.
Induct on the dimension, starting with a point.
Translation of the center does not change this argument.

### Norms at a fixed word length

Take any finite-index normal subgroup \(H\) of \(F\), and a real representation \(\rho:H\to\operatorname{GL}(V)\) in positive finite dimension, irreducible on every subgroup of finite index in \(H\).
For \(v\ne0\) in \(V\), take a uniformly random positive word \(w_n\) of length \(n\).
One of the following holds.

* For any fixed \(L>0\),
  \[
     \sup_{r>0}\Pr\big(w_n\in H,\ r\le\|\rho(w_n)v\|\le e^L r\big)
                       \longrightarrow0 .                            \tag{3}
  \]
* In some Euclidean norm and for some \(c\in\mathbb R\), every positive \(w\in H\) of length \(n\) acts by a similarity of ratio \(e^{cn}\).

I use [Benoist and Quint, Theorem 4.11(a),(c)](../literature/pdf/BQ16--arxiv-v1.pdf#page=26) for this step.
When the orbit restriction in C2898 left a possible finite orbit under all of \(F\), I searched the local results and literature, the applicable public ACME directory and then the external literature on central limit theorems for random matrix products and strong irreducibility on 1 January 2027 UTC.
I accepted the theorem in the [arXiv v1 reprint](../audits/literature/BQ16/readme.md#yin), including its uniformity in the starting direction, after checking the indicated statement and conventions.
The full source proof was not audited.
This suffices at the return times below.
The distinction in [Example 4.15](../literature/pdf/BQ16--arxiv-v1.pdf#page=30) is why the representation here is assumed irreducible on every finite-index subgroup.

Construct \(w_n\) by multiplying each new independent uniform letter on the left.
In \(F/H\) start at the identity and cut the walk at successive positive returns to the identity.
Call the consecutive word segments \(Z_i\) and their lengths \(L_i\).
The pairs are independent with the same law, since each initial segment specifying the next return leaves the remaining letters independent.
The lengths have an exponential tail.
Indeed each state of the finite quotient has a positive path of bounded length to the identity, also from the identity by a nonempty loop, since inverses there are positive powers.
In each block of this bounded length the conditional probability of hitting the identity is therefore bounded below.
Put \(\ell=\mathbb E L_i\).

The positive returns generate \(H\) as a group.
First, every positive word in \(H\) is a product of first return words.
For each state \(j\) choose a positive word \(b_j\) representing it, with \(b_1\) empty for the identity.
For any transition \(j\mapsto i\) by a positive letter \(s\), choose a positive word \(d_i\) representing \(i^{-1}\).
Then
\[
                  b_i^{-1}s b_j=(d_i b_i)^{-1}(d_i s b_j)
\]
is generated by positive loops.
Negative transitions give the inverse elements and telescoping along every loop proves the assertion.
The same finite list of transitions gives \(\log N(\rho(Z_i))\le C_0 L_i\), with \(N(T)=\max(\|T\|,\|T^{-1}\|)\), using any fixed Euclidean norm.
The semigroup of return matrices is strongly irreducible in the sense of [BQ16, pp. 1 and 20](../literature/pdf/BQ16--arxiv-v1.pdf#page=20).
If it preserved a finite union of nonzero proper subspaces, the subspaces of largest dimension in the union would be permuted.
Indeed a real vector space is not the union of finitely many proper subspaces, as seen by multiplying nonzero linear forms vanishing on them.
The stabilizer of one of these largest subspaces would contradict the finite-index assumption.
Scalar multiplication of each matrix by a nonzero number does not affect this test.

Use BQ16 with one real space for \(T_i=\rho(Z_i)\).
The displayed bound on \(\log N\) gives the second moment hypothesis.
By (4.23) there is a drift \(\gamma\) with \(m^{-1}\log\|T_m\cdots T_1\|\to\gamma\) in probability.
Put
\[
             c=\gamma/\ell,\qquad M_i=e^{-c L_i} T_i,\qquad
             D_m=M_m\cdots M_1,\qquad S_m=\sum_{i=1}^m L_i,
\]
with \(D_0=I,\ S_0=0\).
The \(M_i\) again satisfy the hypotheses with drift zero, since \(S_m/m\to\ell\) in probability.
Using (4.22) of [BQ16](../literature/pdf/BQ16--arxiv-v1.pdf#page=26), the random variables
\[
             m^{-1/2}\log(\|D_m v\|/\|v\|)
\]
converge in law to a Gaussian uniformly in the initial direction, and the Gaussian is nondegenerate if the projective image of the semigroup is unbounded.

In the projectively bounded case the matrices normalized by the absolute determinant to have determinant of magnitude one have bounded norms and inverses.
In fact this normalization is unchanged up to sign on scalar multiples, so these norms are continuous functions on projective matrices and are bounded on the compact closure.
The normalized semigroup has closure a compact group.
For each of its elements \(B\), take a convergent subsequence of powers with increasing gaps.
Taking ratios of successive terms gives positive powers tending to the identity, so the preceding powers tend to \(B^{-1}\).
To obtain an invariant Euclidean norm take the closed convex hull of all \(B^{\mathsf T}B\) for this group.
It is compact, uniformly positive and preserved bijectively by congruence by any group element.
The unique maximizer of the determinant gives the required quadratic form, since congruence here preserves determinant.
Uniqueness follows from strict concavity of log determinant, obtained on a segment by reducing one endpoint to the identity by congruence, diagonalizing the other and using strict concavity of the scalar logarithm.

In that norm the logarithm of the norm ratio is the sum of independent copies of the logarithm of the similarity ratio of \(M_i\).
The latter has mean zero by the zero drift and the finite second moment.
If its variance is positive, the Gaussian above is nondegenerate.
Indeed for such a variable \(X\) the expansion
\(\mathbb E e^{itX}=1-t^2\mathbb E X^2/2+o(t^2)\)
follows by dominated convergence after subtracting the first two Taylor terms.
Taking the \(m\)-th power at \(t=1/\sqrt m\) gives limiting modulus strictly less than one.
Changing Euclidean norm affects the log ratio by a bounded amount.
If instead the variance is zero, every \(M_i\) on the support is an isometry.
Since every first return word has positive probability, concatenation gives the second alternative above.

### Passing from returns to letters

Suppose now that the limiting Gaussian is nondegenerate.
Write \(Y_m=\log(\|D_m v\|/\|v\|)\), and let \(R_n=\max\{m:S_m\le n\}\), \(m_n=\lfloor n/\ell\rfloor\).
For \(K\ge1\) fixed, Chebyshev's inequality at the two indices \(m_n\pm\lceil K\sqrt n\rceil\) shows
\[
           \limsup_n\Pr(|R_n-m_n|>\lceil K\sqrt n\rceil)
                           \le C_1/K^2 .                             \tag{4}
\]
Indeed the respective means lie on the two sides of \(n\), at distances at least \(K\ell\sqrt n-O(1)\), and each variance is \(O(n)\) with limiting variance divided by \(n\) independent of \(K\).

For every fixed \(K\) we claim
\[
       \frac1{\sqrt n}\max_{|m-m_n|\le \lceil K\sqrt n\rceil}
                       |Y_m-Y_{m_n}|\longrightarrow0
                             \quad\text{in probability}.            \tag{5}
\]
Divide this interval at deterministic grid points including \(m_n\) into at most \(2+2\lceil K/\epsilon\rceil\) pieces of length at most \(\epsilon\sqrt n+2\), for \(\epsilon>0\).
At grid points the differences from the left endpoint of the whole interval are \(o(\sqrt n)\) in probability.
Indeed for an increment over \(l\) steps its log ratio has the law for a fresh product from a random initial direction independent of the next \(l\) pairs.
For \(l\to\infty\) the ratio on the log scale divided by \(\sqrt l\) is tight by the uniform convergence in (4.22), using bounded continuous cutoffs.
Here \(l=O_K(\sqrt n)\).
For bounded \(l\) the assertion follows from the moment bound, and these two cases suffice by subsequences.
There are boundedly many grid points for fixed \(\epsilon,K\).
Inside each piece the absolute change from its first point is bounded by the sum of \(\log N(M_i)\) on the piece.
Divided by \(\sqrt n\) all these sums are at most \(\epsilon\mathbb E\log N(M_1)+o(1)\) in probability by their variance bound \(O_K(\sqrt n)\) before normalization.
Taking \(\epsilon\) arbitrarily small proves (5).

By (4) and (5), \(Y_{R_n}-Y_{m_n}=o(\sqrt n)\) in probability.
The fixed-time Gaussian limit thus gives a continuous limiting distribution for \(Y_{R_n}/\sqrt n\), with the original limit scaled by \(1/\sqrt\ell\).
This follows also by bracketing each distribution function at arguments differing by an arbitrarily small constant and bounding the error by the probability of a larger normalized displacement.
On \(w_n\in H\), \(S_{R_n}=n\) and
\[
              \log\|\rho(w_n)v\|=cn+\log\|v\|+Y_{R_n}.
\]
The maximal probability of an interval of length \(L/\sqrt n\) under \(Y_{R_n}/\sqrt n\) tends to zero.
Otherwise tightness gives a convergent subsequence of interval centers and an atom at the limit.
This proves (3), without any conditioning on the total length of a given number of returns.

### Applying the norm test to actual group elements

Suppose \([J]\) has finite \(F\)-orbit.
On \(V_{\mathbb Q}=J\otimes_{\mathbb Z}\mathbb Q\) the stabilizer \(F_0\) of the class acts by rational linear isomorphisms as in [C2776](Yin_C_A2776_v1.md#the-action-on-rational-vectors).
In this case \(F_0\) has finite index in \(F\).
The action sends \(x\in J\) to \(w(x^l)/l\) in additive coordinates when \(l>0\) has been chosen with \(w(x^l)\in J\).
The choice is possible by commensurability and independent by taking common multiples.
Choosing common domains of finite index for two successive maps proves the composition rule.

Choose a nonzero rational subspace \(V'\) of smallest dimension among those invariant under some finite-index subgroup of \(F_0\).
Fix such a subgroup \(F_1\) preserving \(V'\).
Every finite-index subgroup of \(F_1\) acts irreducibly there over \(\mathbb Q\) by this minimality.
On \(V'\otimes_{\mathbb Q}\mathbb R\), choose a proper real subspace \(L\) of largest dimension among those invariant under some finite-index subgroup of \(F_1\), allowing zero.
Take a finite-index normal subgroup \(H\) of \(F\) inside the latter subgroup by intersecting the finitely many conjugates.
Then
\[
                     V=(V'\otimes_{\mathbb Q}\mathbb R)/L
\]
is nonzero and the representation \(\rho\) of \(H\) on \(V\) is irreducible on every subgroup of finite index by maximality of \(L\).
The quotient map on rational vectors of \(V'\) is injective, since \(L\cap V'\) is an \(H\)-invariant rational subspace and cannot equal \(V'\).
This choice avoids assuming that an irreducible rational representation remains strongly irreducible over the reals.

Choose \(z\ne1\) in \(J\) with vector in \(V'\), by clearing denominators, and write \(v\ne0\) for its image in \(V\).
Suppose (1) holds at unbounded lengths.
Keep a positive fraction ending in one state of \(F/H\), passing to a subsequence so that the state is fixed.
Multiply all these words on the left by one fixed positive word carrying this state to the identity.
After this change the length is \(n=m+O(1)\) and at least \(c_2 2^n\) distinct positive words in \(H\) remain.
Commutation and the difference bound persist, since the extra action is a common automorphism.

For this fixed \(n\) let \(B\) consist of the resulting images of \(z\).
Each image has a positive power in \(J\).
Take one common exponent \(l\) for all these finitely many images.
Since they commute, the map \(x\mapsto x^l/l\) into \(V_{\mathbb Q}\) is defined and additive on their generated group, and is injective by torsion-freeness.
Its values belong to \(V'\).
Passing to \(V\) therefore preserves all difference counts and distinct points, and sends \(w(z)\) to \(\rho(w)v\) for each of the retained words \(w\).
By the [cyclic stabilizer bound of C2773](Yin_C_A2773_v1.md#cyclic-stabilizers), at most two words of the given length give the same point.
The image set in \(V\) thus has size at least \(c_2 2^{n-1}\), with at most a constant times its size in differences.
By (2) this contradicts (3) at \(L=\log 3\).
In the other alternative it lies on a sphere in the adapted Euclidean norm, contradicting the sphere bound.
This proves the assertion about (1).

### Why both classes must move

For a fixed label \(g\) use the positive fraction of prefixes \(u\) of length \(n-l\) from C2898 (3), writing \(A=A_{g,n}\) for the corresponding image set in C2898 (2).
For each fixed nonidentity element \(z\) in \(J_g\), a product of at most \(k_z\) generators and inverses, the images \(u(z)\) belong to
\[
                          (A^{-1}A)^{k_z}\subseteq L_{g,n}.
\]
Thus they commute.
Their differences belong to \((A^{-1}A)^{2k_z}\), of size \(O_z(2^n)=O_z(2^{n-l})\) since \(l\) is fixed.
For the conjugated subgroup use the generators \(v_i(g)v_0(g)^{-1}\) and \(AA^{-1}\) instead.
Since \(A\subseteq x_{g,n}L_{g,n}\) with \(L_{g,n}\) abelian, \(AA^{-1}\) is conjugate to \(A^{-1}A\), so the same conclusions hold.
These estimates apply to **every** fixed nonidentity element in either group.
All their subgroups are finitely generated since the groups are finitely generated abelian.
Applying the result about (1) to any nontrivial subgroup excludes finite \(F\)-orbit of its class.

By the [choice at the end of C2898](Yin_C_A2898_v1.md#remembering-the-basepoint-of-each-coset), the first and third classes in its triples can be taken to be the images of precisely these two classes by a common positive word.
Use this choice.
Both have finite \(\Lambda\)-orbit, while their \(F\)-orbits are infinite.
For either such orbit \(E\) of \(\Lambda\), \(E_i=a^i E\) is invariant under \(\Lambda\) since \(a^{-i}\Lambda a^i\le\Lambda\).
Also \(b E_i=a E_i\) since \(a^{-1}b\in\Lambda\).
If \(E_i,E_j\) meet for \(j>i\), then \(E\) meets \(E_{j-i}\), and so \(E\subseteq E_{j-i}\) by transitivity on \(E\).
Equal finite cardinality gives equality.
The union of the first \(j-i\) sets is then invariant under the full group, a contradiction.

For the last assertion consider classes with finite \(\Lambda\)-orbit which are represented by nontrivial subgroups of \(F\)-images of \(J_g\).
This list is nonempty by the first class just found, and none has finite \(F\)-orbit.
Select one of smallest rank.
The rank is at least two by [C2776](Yin_C_A2776_v1.md#the-action-on-rational-vectors).
All members of its successive sets \(E_i\) satisfy the same conditions with this rank.
Intersect two representatives of distinct classes in these sets.
If nontrivial, their intersection has strictly smaller rank, since full rank on both sides would give commensurability.
Its class is unchanged on replacing the representatives by other commensurable subgroups, since intersecting with the replacements costs at most finite index.
It has finite \(\Lambda\)-orbit because the pair does.
Choosing representatives inside the respective images of \(J_g\) puts this smaller class in the same list, impossible.

Finally if the set of all classes with finite \(\Lambda\)-orbit is finite, it cannot contain the disjoint sequence just proved.
The same is true if each such class has finite \(F\)-orbit.
Thus in either case the positive limsup fails.
For the scaled Gram identity [C2898](Yin_C_A2898_v1.md#the-classes-and-cosets-seen-by-the-action) and [C2771](Yin_C_A2771_v1.md#the-scaled-gram-identity) give the two order bounds and a positive lower limit for \(P=AA^*/\max(1,\|AA^*\|)\).
Its identity coefficient is positive definite since a nonzero constant vector in its kernel would give a kernel vector of \(A^*\), excluded by injectivity of the square \(A\) and equality of the two support traces.

## Current assessment

[Selected decision](#decision-reviewed-moving-classes)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:43 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Few differences and a finite orbit, both classes in the common suffix construction, disjoint iterates and pairwise trivial intersections, consequences for the spectral mass and scaled Gram identity. |
| argument | [Argument](#argument) | Random return products, uniform control of the time change, conditional norm concentration, projective compactness, passage to a real quotient and application to both groups in a triple. |
| dependency | [C2898](Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets) | Positive fraction of prefixes with simultaneous difference sets of controlled growth, common suffixes and the actual two commensurability classes. |
| dependency | [C2776](Yin_C_A2776_v1.md#decision-reviewed-qualitative-orbit) | Action on the rational span of an abelian subgroup by commensuration and the rank requirement. |
| dependency | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | Cyclic stabilizers give at most two words at each point. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Order bounds and forced positive lower limit in the scaled Gram application. |
| dependency | [BQ16](../literature/pdf/BQ16--arxiv-v1.pdf#page=26) | Theorem 4.11(a),(c), real case with one representation, for the log norms of the return matrices and the centered products on starting vectors. |

### Decision reviewed-moving-classes

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:48 |
| status | proved |
| reason | The fixed-length alternatives rule out the required positive density of commuting images with few differences in any class of finite full orbit. The two classes in each triple must move through disjoint finite sets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Few differences and a finite orbit, both classes in the common suffix construction, disjoint iterates and pairwise trivial intersections, consequences for the spectral mass and scaled Gram identity. |
| argument | [Argument](#argument) | Random return products, uniform control of the time change, conditional norm concentration, projective compactness, passage to a real quotient and application to both groups in a triple. |
| dependency | [C2898](Yin_C_A2898_v1.md#decision-reviewed-abelian-cosets) | Positive fraction of prefixes with simultaneous difference sets of controlled growth, common suffixes and the actual two commensurability classes. |
| dependency | [C2776](Yin_C_A2776_v1.md#decision-reviewed-qualitative-orbit) | Action on the rational span of an abelian subgroup by commensuration and the rank requirement. |
| dependency | [C2773](Yin_C_A2773_v1.md#decision-reviewed-orbit-moments) | Cyclic stabilizers give at most two words at each point. |
| dependency | [C2771](Yin_C_A2771_v1.md#decision-reviewed-all-continuations) | Order bounds and forced positive lower limit in the scaled Gram application. |
| dependency | [BQ16](../literature/pdf/BQ16--arxiv-v1.pdf#page=26) | Theorem 4.11(a),(c), real case with one representation, for the log norms of the return matrices and the centered products on starting vectors. |
| review | [R2931](../audits/reviews/Yin_R_A2931_v1.md#finding) | Independent review of the norm estimates, return times and real quotient, the subgroup and intersection arguments and the full spectral applications. |
