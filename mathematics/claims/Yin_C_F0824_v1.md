---
author: Yin
---

# A finite moment comparison for matrix polynomials on finitely many variance classes

<a id="statement"></a>
## Comparing two limiting laws through an explicit order

For the [Lindeberg converse](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), take a selfadjoint matrix polynomial \(P=\sum_w C_w x_w\) of order \(m\) in \(g\) selfadjoint letters.
The indexing words include the empty word.
Use finitely many site classes \(a=1,\ldots,r\) with proportions \(\alpha_a>0\) summing to one and symmetric arrays of real numbers \(0\le v_{j,ab}=v_{j,ba}\le1\).
Let \(\mu(P;\alpha,v)\) be the almost sure spectral limit on the following bounded inputs.
In size \(n\), use a deterministic partition with class proportions tending to \(\alpha_a\).
Use zero diagonal and independent strict upper fair signs times \(\sqrt{v_{j,ab}/n}\) between sites of classes \(a,b\) in letter \(j\), with symmetric reflection and independent letters.
Use normalized trace on the \(mn\) output coordinates.

The limit exists, is deterministic and compactly supported, and depends just on the specified data.
One class with all variances one gives the spectral law at free standard semicirculars.
Setting some of its variances to zero deletes those letters by substitution of zero.

For two such models, possibly with different polynomials and sizes of coefficient matrices, set
\[
 N_i=m_i\left(1+\sum_{w:C_{i,w}\ne0} (|w|-1)^+\right),
       \qquad d=r_1N_1^2+r_2N_2^2 .
\]
Then the two limiting probabilities coincide if and only if their moments coincide through order
\[
                                  4^d.                                \tag{1}
\]
The bound can use any prescribed finite superset of the words.
Every tested moment is a polynomial in the matrix entries, proportions and variance parameters.
This gives a finite system for deciding equality at given data, or testing the existence of matching parameters at a given number of classes.
No claim of efficiency is made.

For **each** profile there are [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with zero diagonals, exact second moments \(1/n\) on every strict upper pair, at most four values per such entry, and the same weak limit under every coupling.
For every \(\eta>0\) their Lindeberg tail on letter \(j\) satisfies
\[
 \frac1n\sum_{i\ne l}\mathbb E |(W_j)_{il}|^2
                      \mathbf1_{\{|(W_j)_{il}|>\eta\}}
       \ \longrightarrow\ \sum_{a,b}\alpha_a\alpha_b(1-v_{j,ab}).      \tag{2}
\]
The weak convergence holds almost surely and for the means.
The ordinary potentials converge almost surely in all finite local \(L^q\), \(q\ge1\), and the disk norm errors tend to zero in all positive finite moments.
Thus a match with the free law and a positive right side in (2) disproves necessity on that letter in all these modes.
The comparison tests exactly these profile substitutions.
There is no assertion that every failure has such a finite profile.

<a id="argument"></a>
## Moments on the bounded inputs

For a fixed word in the input letters expand its normalized trace into closed walks.
Off-diagonal centering and independence require each colored unordered edge at least twice.
A walk with \(b\) steps and \(c\) vertices has \(c\le b/2+1\) if it contributes, and each pattern contributes at most \(n^{c-1-b/2}\) in absolute value after counting all labelings.
Thus only trees with each edge traversed once each way and a single color per edge remain at leading order.
The return step along a first edge closes its entire subtree before the next edge from its starting point.
This yields the noncrossing pairings of like colors, with the nested pairs giving the new edges inside that subtree.
Conversely each such pairing gives that walk by adding a new vertex at each opening and returning to the parent at each closing.
Sum each tree over classes of its vertices with weights \(\alpha_a\) per vertex and \(v_{j,ab}\) per edge.
These are exactly the limiting counts since requiring distinct site labels costs a vanishing fraction for each fixed class pattern.
For one class with every \(v=1\) this is the semicircular moment rule, as in the [tree comparison](Yin_C_F0397_v1.md#weak).

For the variance of a normalized word trace, including conjugation on the second trace, only pairs of walks sharing a colored edge can contribute.
The union is connected, and a singleton colored edge again gives zero.
At equality in the vertex bound for the combined steps the union would be a tree with every colored edge used exactly twice.
A shared edge of such a tree must be crossed at least twice by each of the two closed walks, which is impossible.
Consequently the two normalizing factors give a variance \(O(n^{-2})\).
This also handles the product of expectations in the covariance expansion.
The empty word is deterministic.
Chebyshev and summation give almost sure convergence on the countable set of words for every coupling.
Applying the channel traces to the expansions of \(P^k\) proves the asserted polynomial formulas.

Every input norm is eventually bounded by a fixed constant almost surely.
Indeed for a fixed real unit vector \(u\) the quadratic form is a sum of independent signs with squared coefficients summing to at most \(2/n\).
The exponential estimate from \(\cosh t\le e^{t^2/2}\) gives a tail at threshold \(R\) bounded by \(2e^{-nR^2/4}\).
For a \(1/4\)-net of at most \(9^n\) vectors the maximum absolute value bounds half the norm by approximation of a maximizing vector.
Take \(R\) large and sum the failure bounds.
Thus the output spectra lie eventually in a fixed compact interval, and compactness and polynomial approximation identify a unique limit.

<a id="paths"></a>
## A system with an invertible linearization at the origin

We describe one model, using \(N\) from its formula above.
For comparison, [SS15, Theorem 1.1(5)](../audits/literature/SS15/Yin_U001.md#matrix-algebraicity-and-puiseux) establishes algebraicity for the free matrix-polynomial Cauchy transform.
Here we need an order of agreement and also allow several variance classes.
We give the count directly from formal series.

Make channel states of size \(m\), starting with one base state.
For every nonempty word with coefficient \(C_w\), use a path from the base to itself of length \(|w|\), with its own \(|w|-1\) successive internal states.
The edges carry the letters of the word in order, and matrix weights \(tC_w\) on the first step, identity on all further steps.
Use a single uncolored base loop with weight \(tC_\emptyset\).
The total dimension is \(N\).
Write \(A_j=A_j(t)\) for the matrix of edges of color \(j\), with starting state in the block row and ending state in the block column, adding weights of parallel edges.
Write \(A_0=A_0(t)\) for the uncolored loop matrix.

For each class \(a\), sum paths between any two states with their matrix weights in order, pairing all colored steps by noncrossing pairs of like color.
The initial class is \(a\), and each opening of color \(j\) in class \(c\) uses a new class \(b\) with weight \(\alpha_bv_{j,cb}\).
Inside that pair the class starts at \(b\), and at its closing the path returns to class \(c\).
An uncolored step leaves the class fixed.
Include the empty path at each state and denote the resulting matrix by \(F_a(t)\).
At \(t=0\) the edges left on the channel states form disjoint directed chains towards the base with no edge leaving it.
Hence each coefficient of the series is a finite sum, since between successive factors of \(t\) the path length is bounded.
Decomposing at the first uncolored step when it starts the path, or at the first colored pair otherwise, gives
\[
        F_a=I_N+A_0F_a+
          \sum_{j=1}^g\sum_{b=1}^r
               \alpha_b v_{j,ab} A_j F_b A_j F_a .                   \tag{3}
\]
Taking the normalized trace of the base block and averaging in \(a\) against \(\alpha_a\) gives the ordinary moment series of the limiting probability.
Indeed a path from the base back to the base concatenates complete polynomial words, exactly one per power of \(t\), and the class counts reproduce the preceding tree rule.

Order the states so that the matrices \(A_j(0)\) are strictly upper triangular, and within states use any fixed scalar coordinate order.
The \(F_a(0)\) are upper triangular with diagonal one.
The derivative of the right side of (3) in the \(F\) variables there has terms
\[
           A_j(0) H_b A_j(0) F_a(0),\qquad
           A_j(0) F_b(0) A_j(0) H_a
\]
times scalar constants.
Each uses only entries of \(H\) with strictly larger row index than the output row index.
The derivative is therefore nilpotent, so moving the right side to the left gives invertible Jacobian with respect to the series variables.
This applies separately to either model, including constant polynomials.

<a id="order"></a>
## Counting powers of the equations

Use both systems at once and write \(x\) for the \(d\) commuting complex variables representing all the entries.
Let \(f_i(t,x)\) be the left minus right sides of (3).
They have total degree at most four, and the difference of the two indicated traces with their class weights is linear, say \(H(x)\).
Let \(x(t)\) be the solution just constructed from paths.

Adapt the [count by powers of equations](Yin_C_F0715_v1.md#rank) to the order at zero of a single series.
Suppose \(H(x(t))\ne0\), of order \(k\ge1\).
We claim that the following polynomials are linearly independent over \(\mathbb C\).
\[
        t^a H(x)^b \prod_{i=1}^d f_i(t,x)^{\nu_i},
        \qquad 0\le a<k,\quad b\ge0,\quad \nu_i\ge0.                  \tag{4}
\]
In a finite relation with nonzero coefficients take the least \(|\nu|=\sum_i\nu_i\) occurring.
Substitute \(x=x(t)+y\) and take that homogeneous degree in \(y\).
The resulting monomials in the \(d\) forms \(\partial_x f_i(t,x(t))y\) are independent over \(\mathbb C((t))\), since their coefficient matrix is invertible already at zero.
Thus for each such \(\nu\) the relation among the series \(t^aH(x(t))^b\) has to vanish.
But their orders \(a+kb\) are distinct.
The term of least order makes this impossible.

Restrict (4) by \(b+4|\nu|\le L\).
For each \(a\) the number of possibilities is asymptotic to \(L^{d+1}/(4^d(d+1)!)\) as the integer \(L\) tends to infinity.
Indeed, writing \(b=4q+j\) with \(0\le j<4\), the count for \(j\) is \(\binom{\lfloor(L-j)/4\rfloor+d+1}{d+1}\) for \(L\ge3\).
All polynomials have degree at most \(k+L\) in \(d+1\) variables, a space of dimension \(\binom{k+L+d+1}{d+1}\).
Comparing leading terms proves \(k\le4^d\), hence (1) by compact support.
The constant coefficients of both moment series are one.

<a id="realization"></a>
## Filling the missing variances

On each strict upper pair in a letter with prescribed \(v=v_{j,ab}\), independently replace the bounded sign by a fresh fair sign of modulus
\[
                        \sqrt{\frac{1-(1-n^{-5})v}{n\,n^{-5}}}
\]
with probability \(n^{-5}\).
This gives centered entries and the exact required second moments.
For \(v=1\) the replacement changes no law, and otherwise its modulus diverges.
Summing the variances carried by the replacements gives (2).
Their occurrence probability anywhere in a given size is \(O(n^{-3})\).
Thus the original limits and eventual deterministic spectral bounds persist on an enlarged coupling.
For any prescribed coupling of the resulting arrays one can recover such an enlargement by sampling the independent construction at each size conditionally on that size's output, using separate auxiliary randomness across sizes.
The conclusion descends to the specified arrays.

The weak mean conclusion follows by bounded convergence.
By the [continuous centered logarithmic kernel](Yin_C_F0510_v1.md#centering) and the eventual spectral bound, the ordinary potentials converge in every finite local power almost surely.
For each fixed disk and each finite \(q\ge1\), every fixed positive moment of the norm errors also tends to zero.
Indeed the uniform centered bound reduces uniform integrability to bounds on higher moments of the positive logarithmic moment, as in the [rare entry comparison](Yin_C_F0535_v1.md#modes).
Here on the event of any replacement all input norms are still at most \(n^3\) by the entry bound, so the positive logarithmic moment of the output is \(O(1+\log n)\), with constant depending only on the polynomial.
This costs \(O(n^{-3}(1+\log n)^b)\) for any fixed \(b>0\).
On the event of no replacement the bounded sign model has a fixed spectral bound except with exponentially small probability by the same norm argument.
These estimates give the required uniform integrability.

## Current assessment

[Selected decision](#decision-profile-order-reviewed)

## Assessment history

### Decision profile-order-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:06 |
| status | open |
| reason | The finite moment cutoff and the simultaneous input and potential assertions await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bound and witnesses](#statement) | Explicit moment cutoff for equality of spectral laws and exact-variance independent realizations. |
| argument | [Limits](#argument) | Tree weights, convergence on all couplings and compact support. |
| argument | [Formal equations](#paths) | Path system and invertible linearization at zero. |
| argument | [Order bound](#order) | Independence of powers and the dimension count. |
| argument | [Rare replacements](#realization) | Realization with the given tail fractions, ordinary potentials and norm moments. |
| support | [Lindeberg converse](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter converse and finite witnesses. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry laws and independence. |
| dependency | [tree comparison](Yin_C_F0397_v1.md#weak) | Semicircular moment identification at unit profile. |
| support | [SS15, Theorem 1.1(5)](../audits/literature/SS15/Yin_U001.md#matrix-algebraicity-and-puiseux) | Attribution for algebraicity of the one-class free transform. No external order bound is invoked. |
| support | [count by powers of equations](Yin_C_F0715_v1.md#rank) | Method of comparing independent polynomials after adjoining powers of the equations. |
| dependency | [continuous centered logarithmic kernel](Yin_C_F0510_v1.md#centering) | Continuity and uniform bounds after centering. |
| support | [rare entry comparison](Yin_C_F0535_v1.md#modes) | Earlier use of rare replacements and transfer to norm moments. |

### Decision profile-order-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:11 |
| status | proved |
| reason | Independent review verifies the path system, formal order argument and exact-variance construction in all the stated modes. The finite cutoff compares two specified profiles, without an assertion of exhausting all array laws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Bound and witnesses](#statement) | Explicit moment cutoff for equality of spectral laws and exact-variance independent realizations. |
| argument | [Limits](#argument) | Tree weights, convergence on all couplings and compact support. |
| argument | [Formal equations](#paths) | Path system and invertible linearization at zero. |
| argument | [Order bound](#order) | Independence of powers and the dimension count. |
| argument | [Rare replacements](#realization) | Realization with the given tail fractions, ordinary potentials and norm moments. |
| support | [Lindeberg converse](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter converse and finite witnesses. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry laws and independence. |
| dependency | [tree comparison](Yin_C_F0397_v1.md#weak) | Semicircular moment identification at unit profile. |
| support | [SS15, Theorem 1.1(5)](../audits/literature/SS15/Yin_U001.md#matrix-algebraicity-and-puiseux) | Attribution for algebraicity of the one-class free transform. No external order bound is invoked. |
| support | [count by powers of equations](Yin_C_F0715_v1.md#rank) | Method of comparing independent polynomials after adjoining powers of the equations. |
| dependency | [continuous centered logarithmic kernel](Yin_C_F0510_v1.md#centering) | Continuity and uniform bounds after centering. |
| support | [rare entry comparison](Yin_C_F0535_v1.md#modes) | Earlier use of rare replacements and transfer to norm moments. |
| review | [Independent review](../audits/reviews/Yin_R_F0828_v1.md#finding) | Independent review of the finite moment cutoff and witnesses with prescribed variance deficits. |
