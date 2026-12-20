---
author: Yin
---

# Quadratic identities detect the largest ranks on arbitrary prescribed unitary groups

Suppose each letter ranges over the unitary group of its own von Neumann subalgebra.
A necessary restriction is that it commutes with the relative commutant of that algebra.
We give an exact test for these restrictions to account for all matrix rank bounds.
It suffices to check polynomial identities of degree at most two, and those identities have a projection criterion.
The distinction between maximizing a countable list of matrices and allowing all complex coefficients at once occurs precisely at minimal projections.

## Statement

### Prescribed unitary groups

Let \(M\) have a faithful normal tracial state, set \(U=L^0(M)\) and take unital von Neumann subalgebras \(Q_i\subseteq M\), \(1\le i\le g<\infty\), allowing repetitions.
Set \(D_i=Q_i'\cap M\).
Consider matrices over
\[
           U\langle x_1^{\pm1},\dots,x_g^{\pm1}
                         \mid x_i d=d x_i,\ d\in D_i\rangle .
\]
Use the greatest Sylvester matrix rank \(\rho\) extending the tracial rank of \(U\), as in [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison).
Its tracial model is the [Haar tree of C1010](Yin_C_A1010_v1.md#a-criterion-with-three-conditions) with these edges.
Internal ranks use \(x_i=u_i\in\mathcal U(Q_i)\) and keep the coefficients fixed.
Ranks on rectangular matrices use summed matrix traces.

In the algebra \(\mathcal M=M_g(M)\) with normalized trace \(\varphi\), set
\[
           Q=\bigoplus_i Q_i,\qquad
           D=Q'\cap\mathcal M=\bigoplus_i D_i
\]
on the diagonal.
For \(q\in Q\) a projection, \((I-q)D\) is a von Neumann subalgebra with unit \(I-q\).
Use the [corner convention of C1011](Yin_C_A1011_v1.md#disjoint-corners).

The following are equivalent.

1. For every projection \(q\in Q\),
   \[
                         qQq\nprec_{\mathcal M}(I-q)D.               \tag{1}
   \]
2. Every scalar polynomial with bounded coefficients in \(M\) and at most two occurrences of the \(x_i\) in each monomial, using only positive powers, which vanishes for all internal evaluations also vanishes in the Haar tree.
3. For each matrix the supremum of its internal ranks equals \(\rho\).
4. For any countable list of matrices there is a dense \(G_\delta\) set of tuples in \(\prod_i\mathcal U(Q_i)\) attaining \(\rho\) simultaneously on the list, both for operator norm and for convergence in measure.

If \(g=1\) and \(Q_1\) is diffuse maximal abelian, condition (1) is precisely singularity.
If \(g\ge2\), (1) already implies that each \(Q_i\) has no nonzero minimal projection.

### Allowing all complex coefficients simultaneously

The following three properties are also equivalent.

- Condition (1) holds and no \(Q_i\) has a nonzero minimal projection.
- For every countable list of affiliated coefficients let \(E\) be its unital complex star-regular closure followed by rank closure.
  There is a dense \(G_\delta\) set of internal tuples attaining \(\rho\) simultaneously on **every** matrix of words with coefficients in \(E\), in the two topologies of 4.
  On this set the matching of evaluations gives a star isomorphism preserving ranks and fixing \(E\) on their generated star-regular closures and also on their rank closures.
- The Haar tree trace on bounded words in the letters, their inverses and coefficients in \(M\) is a pointwise limit of internal traces, allowing nets.

The two lists of conditions therefore differ only for one prescribed group with a minimal projection.
For example \(Q_1=\mathbb C I\) in any \(M\) satisfies (1).
Every countable collection of fixed word matrices has the largest ranks at the same generic scalar.
No scalar can work for all linear polynomials with complex coefficients.

## Argument

### One letter on the diagonal

Write \(X=\operatorname{diag}(x_i)\) in the matrix amplification of the Haar tree.
It commutes with \(D\).
In the normalized matrix trace the words below have trace zero.
\[
          y_0 X^{k_1} y_1\cdots y_{l-1} X^{k_l} y_l,\qquad
             l\ge1,\quad k_j\ne0,\quad y_j\in\mathcal M,\quad
                       E_D(y_j)=0\ (0<j<l).                       \tag{2}
\]
Indeed expand the diagonal entries into paths.
For consecutive occurrences with different labels no centering is required.
For identical labels the intervening diagonal entry is centered over the corresponding \(D_i\).
Every nonzero power of the Haar letter on a leaf is centered over its own edge.
Thus the [reduced tree rule](Yin_C_A0839_v1.md#a-loop-and-a-graph) applies.
The rule (2), commutation with \(D\) and the original trace determine all bounded moments.
Split an interior coefficient into its centered and edge parts.
For an edge part combine the neighboring powers through it, reducing the number of powers even when the two exponents cancel.

Replacing \(X\) by a unitary of \(Q\) is exactly the internal evaluation.
Conversely each scalar word in the separate letters can be tested using \(X\) and matrix coefficients.
For instance with the scalar matrix units \(e_{ij}\), \(e_{1i} X^k e_{i1}\) puts \(x_i^k\) in the first corner.
This recovers its products with all other tested entries there, with the trace factor \(1/g\).

### The forbidden identity

Suppose there is a forbidden embedding in (1), with nonzero source unit \(h\le q\), target unit \(d\in(I-q)D\), homomorphism \(\psi:h Q h\to d((I-q)D)d\) and intertwiner \(w\in h\mathcal M d\).
Write \(r=w^*w\).
For \(V\in\mathcal U(Q)\),
\[
                w^* V w=r\psi(h V h)=\psi(h V h)r .
\]
The right hand side commutes with \(r V r\), because \(r\le I-q\) commutes with \(\psi(h V h)\), and \((I-q)V(I-q)\) commutes with \((I-q)D\).
Hence
\[
                             [w^* V w,\ r V r]=0.                   \tag{3}
\]
This is a matrix of scalar polynomial identities of the indicated degree in the internal letters.

In the Haar tree the two products \(L=w^* X w X r,\ R=r X w^* X w\) are orthogonal.
Indeed \(E_D(w)=E_D(w^*)=0\) by the trace pairing against \(D\) since \(w=q w(I-q)\).
In \(R^*L\) the intervening entries are \(w,w^*,w\), so use (2).
Put \(S=ww^*\).
With \(\|\cdot\|_2\) taken in the normalized amplification, (2) also gives
\[
              \|L\|_2^2=\varphi\big(E_D(w^* E_D(S) w)\, r\big)>0.    \tag{4}
\]
To see this, expand \(L^*L=r X^* w^* X^* S X w X r\).
The centered part of \(S\) gives trace zero.
Commute its expectation past \(X\), and repeat the split for the new middle coefficient.
For strict positivity, [the support of \(E_D(S)\)](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) contains \(S\).
Thus \(w^*E_D(S)w\) has support \(r\), and its expectation has support containing \(r\).
This gives (4) by faithfulness.
Consequently at least one entry of (3) fails in the Haar tree.
This proves \(2\Rightarrow1\).

### Separating the abelian part

Assume (1).
Let \(a\in Z(Q)\) be the largest projection on which \(Q\) is abelian, and \(c=I-a\).
The largest exists by taking the complement of the join of central supports of all commutators.
We have
\[
            cQ\nprec_{\mathcal M}D,\qquad
            eQ\nprec_{a\mathcal M a}(a-e)D
                       \quad(e\in aQ\text{ a projection}).          \tag{5}
\]
The second statement follows since \(e\) is central in \(Q\) and \((a-e)D\) is a corner of \((I-e)D\).
For the first suppose an embedding exists.
As in [C1010](Yin_C_A1010_v1.md#necessity-on-the-full-unitary-groups), cut the source to a nonzero projection \(q\) equivalent within \(cQ\) to an orthogonal projection.
This is possible since every nonzero central summand of \(cQ\) is nonabelian.
With \(w\) the cut intertwiner, choose \(t\in Q\) such that \(q t=0,\ t w^*w\ne0\), using \(I-q\) or that equivalence.
Then \(w t^*\ne0\) intertwines \(qQq\) with the homomorphism
\[
                              x\longmapsto (I-q)\psi(x)
\]
into \((I-q)D\), since \(t\) commutes with \(D\).
Its polar part and the [faithful cut of C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) give a forbidden embedding in (1).
This proves (5).

Throughout the next two steps suppose \(Q\) has no nonzero minimal projection.
The algebra \(aQ\), if nonzero, is diffuse abelian with commutant \(aD\) in \(a\mathcal M a\).
The other corner has commutant \(cD\) in \(c\mathcal M c\).
Both assertions use centrality in \(Q\).
An expectation of an entry supported in one such corner onto \(D\) agrees with the corresponding corner expectation, since \(a,c\in Z(D)\).

### Controlling the nonabelian part with outside coefficients

When \(c\ne0\), on any finite collection of words of the form (2) we can choose \(b\in\mathcal U(cQ)\) making
\[
                   \|E_D(y_0 b^{k_1} y_1\cdots b^{k_l}y_l)\|_1      \tag{6}
\]
arbitrarily small.
The endpoints may use all of \(\mathcal M\).
In particular they may start and finish in the other corner.

Here are the details of the corner and target in this application of [C1004](Yin_C_A1004_v1.md#prescribed-support).
By (5) there is no embedding of \(cQ\) into \(cD\) in \(c\mathcal M c\), since \(cD\) is a corner of \(D\).
The halving and local quantization arguments therefore apply inside \(c\mathcal M c\).
Take \(s\in\mathcal U(cQ)\) with \(E_D(s^k)=0\) for every nonzero \(k\) by [the dyadic construction of C1010](Yin_C_A1010_v1.md#choosing-the-spectral-laws).
Write \(b=v s v^*\) with \(v\in\mathcal U(cQ)\).
The interior coefficients in the expanded words in \(v,v^*\) are the \(s^{k_j}\) and \(c y_j c\), all centered over \(cD\).

We explain why the full-support argument for \(v\) permits the outside coefficients in (6).
Use support \(c\), the indicated interior list and the finite outside list in \(\mathcal M\) with the enlargements of [C1004](Yin_C_A1004_v1.md#gaining-a-fixed-fraction).
Measure all errors by the global expectation onto \(D\) and its trace norm.
For every nonzero projection of \(cQ\), the single new occurrence estimate with **all** these outside products follows from [C1011, (3)](Yin_C_A1011_v1.md#passing-to-subalgebras-with-different-units) for \(V=cQ,\ W=D\) by (5), adding adjoint pairs as well.
For two or more new occurrences, every product \(Z\) between the first two is entirely inside \(c\mathcal M c\).
There the expectation used in [C1004, (5)](Yin_C_A1004_v1.md#gaining-a-fixed-fraction) is unchanged because \(E_{cD}\) agrees with \(E_D\) on this corner.
The local quantization bound and the factor \(\varphi(q)/\varphi(p)\) for nested projections inside \(cQ\) are unchanged on rescaling to \(\varphi\).
All factors outside the compressed product are only used as contractions bounding its trace norm.
The same is true of the replacements between new occurrences in [C1004, (6)](Yin_C_A1004_v1.md#filling-the-support).
Thus the chain estimate gives the same quarter gain, and iteration with the same bound on the accumulated errors fills \(c\) to arbitrary tolerance.
This proves (6).

### Combining the two choices

To approximate any finite list of traces in (2), expand each power of the unitary \(V=u+b\), with \(u\in\mathcal U(aQ)\), as the sum of its two corner powers.
Omit all choices involving a zero corner.
Terms with only \(b\)'s are covered by (6).
In a term containing \(u\), keep its occurrences in linear order, obtaining
\[
                    Z_0 u^{m_1} Z_1\cdots Z_{k-1}u^{m_k} Z_k.
\]
Use the appropriate compressions by \(a\) at each \(u\).
Each **interior** \(Z_j\) is either \(a y a\) with centered \(y\), or is an intervening word in \(b\) as in (6), with its two ends compressed on the outside by \(a\).
Choose \(b\) first, making all the requisite \(\|E_D(Z_j)\|_1\) and the errors of the terms with only \(b\)'s arbitrarily small at once.
Replace the interior \(Z_j\)'s by their centered parts.
This changes each desired trace by arbitrarily little by telescoping, since the finite list has uniform operator norm bounds independent of \(u,b\).

Cycle the outside coefficients to \(Y=a Z_k Z_0 a\).
For \(k=1\) use the scalar test against \(Y\) in [C1011, (2)](Yin_C_A1011_v1.md#disjoint-corners) inside \(a\mathcal M a\).
For \(k\ge2\) split \(Y\) over \(aD\).
For its centered part use the expectation test with the centered final coefficient.
For its mean use the expectation test with identity endpoints, followed by pairing with this mean.
There is an interior centered coefficient in that test since \(k\ge2\).
The hypotheses of C1011 hold by (5).
Choose \(u\) for all these finitely many tests at once after \(b\) is fixed.
Rescaling from the corner trace multiplies the errors by \(\varphi(a)\).
This proves approximation for all the desired traces in (2).

The finite reduction following (2) also holds for \(V\), so this gives pointwise trace approximation on bounded words.
Conversely such approximation implies 3 by the [Gram moment argument of C1009](Yin_C_A1009_v1.md#realizing-the-trace-in-the-limit).
In detail the Gram laws of each bounded matrix have uniformly compact supports and converge weakly along the net.
The mass of the positive half-line at the limit is at most the lower limit of the masses.
Truncating affiliated entries in rank costs at most the sum of the discarded ranks counted over the occurrences on both sides.
Every internal rank is bounded above by \(\rho\) by greatestness.
This proves the assertion also for affiliated matrices.

### Simultaneous attainment and the atomic exception

When all \(Q_i\) have no nonzero minimal projection, use the [product argument of C1009](Yin_C_A1009_v1.md#simultaneous-attainment) on the full groups.
That proof needs partitions of arbitrarily small trace in each \(Q_i\).
They exist by the splitting argument in [C1011](Yin_C_A1011_v1.md#one-occurrence-with-several-powers), which for this purpose uses only orthogonal projections and absence of minimal ones.
Every selfadjoint direction \(H_i\in Q_i\) splits as a sum of \((H_i p+p H_i)/2\) of rank at most twice the trace of the corresponding piece \(p\).
Thus the same compact parameter conditions, Cayley transforms and passage through regular graphs give simultaneous realization of the suprema for arbitrary complex coefficients in \(E\).
Under (1) these are \(\rho\) by the preceding construction.
The two isomorphisms follow from equality of word ranks as in C1009.
This proves the stronger attainment and hence 4, since any countable list of matrices involves only a countable list of affiliated entries.

In general \(4\Rightarrow3\Rightarrow2\) by taking a singleton list and using faithfulness.
The stronger attainment also implies 3.
By the preceding trace argument, pointwise trace approximation implies 3 as well.
Hence each of these conclusions requires (1).

Suppose now that (1) holds and \(q\) is a nonzero minimal projection of \(Q\).
If \(q\mathcal M(I-q)\ne0\), the polar part of any nonzero member intertwines \(\mathbb C q=qQq\) with the scalar copy on \(I-q\), contrary to (1).
Thus \(q\) is central in \(\mathcal M\).
A minimal projection of \(Q\) is supported on just one diagonal block, so this is impossible for \(g\ge2\) by the matrix units.
For \(g=1\) every internal unitary acts on \(q\) by a scalar.
Thus for each choice there is a linear polynomial \(x_1-\lambda I\) with a kernel of trace at least \(\tau(q)\) there and zero kernel for the Haar letter.
This prevents the stronger simultaneous conclusion.
Also \(|\tau(q u_1)|=\tau(q)\) while the Haar tree gives zero, precluding even pointwise trace approximation.

It remains to show 4 under (1) with these minimal projections.
For \(g=1\) they are orthogonal central projections in \(M\), at most countably many.
Their sum \(z\) and its complement are central in \(M\) and belong to \(Q,D\), hence also commute with the Haar letter.
Word ranks split as the sum of the corresponding corner ranks weighted by their original traces.
The Haar corner law on each nonzero such summand is the same construction for the compressed algebras with normalized trace.
Indeed the centered expectation and commutation relations restrict there, giving (2) inside that summand.
Condition (1) is inherited on the complement, since any forbidden embedding there is an embedding into a corner of the original target.
The diffuse conclusion therefore applies on \(I-z\) if nonzero.

On each minimal \(q\) the commutant fills \(qMq\).
The Haar letter commutes with it and has all nonzero powers of expectation zero there by (2).
It has conditional Haar law by the Fourier coefficients of its spectral measure paired with each bounded positive element of \(q M q\).
By [C1007](Yin_C_A1007_v1.md#the-largest-loss-of-rank), on the given countable list of matrices any scalar on the circle outside a countable set realizes all the ranks on this corner.
Here the generic conclusion applies to matrices with inverse letters since all compressed coefficients commute with the letter.
Choose one such scalar separately on each \(q\).
They can each be chosen within the same arbitrarily small norm tolerance of any starting choice.
Together with the diffuse part this gives norm density.

For a fixed matrix, attainment of its upper bound is the intersection of the open strict lower bounds at rational thresholds below that value, by [lower semicontinuity in measure](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set).
Evaluation is continuous in measure by the [affiliated operations](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
Each test is open in both topologies, and their countable intersection for the list is dense in both by norm density.
Thus 4 holds also in this case.

Finally for a diffuse maximal abelian algebra condition (1) is the [singularity test of C1011](Yin_C_A1011_v1.md#maximal-abelian-inclusions).
For \(\mathbb C I\) alone there is no nontrivial cut, which proves the other stated example.

## Current assessment

[Selected decision](#decision-reviewed-unitary-groups)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:13 |
| status | open |
| reason | The disjoint corner condition joins the two types of summands, with separate attainment claims in the presence of minimal projections. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four equivalent tests, the stronger simultaneous and trace tests, both examples and the exceptional case of one group. |
| argument | [Argument](#argument) | The block computation, the quadratic obstruction, passage to two types of corners, the construction including outside coefficients, trace limits, attainment and central atoms. |
| dependency | [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison) | Greatest rank over the prescribed commutants. |
| dependency | [C1010](Yin_C_A1010_v1.md#a-criterion-with-three-conditions) | Haar evaluation, shrinking the source of an embedding and a Haar coordinate in the nonabelian part. |
| dependency | [C1011](Yin_C_A1011_v1.md#disjoint-corners) | Abelian criterion and the single occurrence estimate for different units in (3). |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Tree trace. |
| dependency | [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Expectation support. |
| dependency | [C1004](Yin_C_A1004_v1.md#prescribed-support) | Polar cut and the two support estimates, here used inside a nonabelian corner with a larger ambient target. |
| dependency | [C1009](Yin_C_A1009_v1.md#simultaneous-attainment) | Gram law argument, parameter uniformity in unitary products and extension to both closures. |
| dependency | [C1007](Yin_C_A1007_v1.md#the-largest-loss-of-rank) | Generic scalar value on each central minimal projection of the prescribed algebra. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Rank lower semicontinuity. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of the affiliated operations. |

### Decision reviewed-unitary-groups

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:18 |
| status | proved |
| reason | Disjoint corner embeddings give extra identities of degree at most two. Their absence gives the full rank supremum on all words, with separate control of scalar summands. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The four equivalent tests, the stronger simultaneous and trace tests, both examples and the exceptional case of one group. |
| argument | [Argument](#argument) | The block computation, the quadratic obstruction, passage to two types of corners, the construction including outside coefficients, trace limits, attainment and central atoms. |
| dependency | [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison) | Greatest rank over the prescribed commutants. |
| dependency | [C1010](Yin_C_A1010_v1.md#a-criterion-with-three-conditions) | Haar evaluation, shrinking the source of an embedding and a Haar coordinate in the nonabelian part. |
| dependency | [C1011](Yin_C_A1011_v1.md#disjoint-corners) | Abelian criterion and the single occurrence estimate for different units in (3). |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Tree trace. |
| dependency | [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Expectation support. |
| dependency | [C1004](Yin_C_A1004_v1.md#prescribed-support) | Polar cut and the two support estimates, here used inside a nonabelian corner with a larger ambient target. |
| dependency | [C1009](Yin_C_A1009_v1.md#simultaneous-attainment) | Gram law argument, parameter uniformity in unitary products and extension to both closures. |
| dependency | [C1007](Yin_C_A1007_v1.md#the-largest-loss-of-rank) | Generic scalar value on each central minimal projection of the prescribed algebra. |
| dependency | [C973](Yin_C_A0973_v1.md#the-rank-closure-as-a-borel-set) | Rank lower semicontinuity. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of the affiliated operations. |
| review | [R970](../audits/reviews/Yin_R_A0970_v1.md#finding) | Both equivalence theorems, the mixed trace construction including the ambient target, the two modes of simultaneous attainment and the examples. |
