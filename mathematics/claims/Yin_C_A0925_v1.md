---
author: Yin
---

# Lower semicontinuous Sylvester ranks on a smooth interval

On an interval, the diffuse part of a lower semicontinuous rank uses ordinary evaluation.
The atoms can carry an exact distribution of Taylor orders, including infinite order.
A homomorphism continuous into tracial measure realizes precisely those ranks with no infinite order at any atom.

## Statement

### Rank data

Let \(K\) be a compact real interval of positive length and let \(D=C^\infty(K,\mathbb C)\), with smoothness up to the endpoints and its usual Fréchet topology of uniform convergence of each derivative.
Write \(z\) for the real coordinate function.
A normalized Sylvester rank \(\rho\) determines the Borel probability \(\mu\) of [C924](Yin_C_A0924_v1.md#central-functions).
Write \(S=\{x:\mu(\{x\})>0\}\) and \(\mu_0\) for the restriction of \(\mu\) outside \(S\).

For \(h\ge1\) and a rectangular matrix \(B\) over \(D\), let \(r_{x,h}(B)\) be the ordinary complex rank divided by \(h\) of the matrix of multiplication by the Taylor polynomial at \(x\) modulo \(t^h\), with \(t=z-x\).
Let \(r_{x,\infty}(B)\) be the rank of the full formal Taylor matrix over the Laurent series field \(\mathbb C((t))\).
In particular \(r_{x,1}\) is ordinary evaluation rank.

If \(\rho\) is lower semicontinuous on scalar functions, it is lower semicontinuous on matrices of every fixed size and has the unique representation
\[
  \rho(B)=\int_K\operatorname{rank}_{\mathbb C} B(x)\,d\mu_0(x)
     +\sum_{x\in S}\mu(\{x\})\sum_{h\in\mathbb N_{\ge1}\cup\{\infty\}}
                                      w_{x,h}\,r_{x,h}(B),          \tag{1}
\]
where the nonnegative weights sum to one at each atom.
Conversely all these choices give such ranks.
The lower semicontinuous ranks form a face of the space of all normalized Sylvester ranks.
Their extreme points are exactly the individual \(r_{x,h}\), and these are extreme in the full space.

For each integer \(j\ge0\), lower semicontinuity on scalars in the coarser \(C^j\) norm is equivalent to (1) with positive weights only at \(h\le j+1\).
It then holds on every fixed matrix size in this norm.
In particular the uniform norm permits only point evaluations in (1).

### Realization

A normalized rank on \(D\) is the tracial matrix rank induced by a unital complex algebra homomorphism
\[
                         \Pi:D\to L^0(M)
\]
continuous from the Fréchet topology to tracial measure, for some von Neumann algebra with a faithful normal tracial state, exactly when it has (1) with \(w_{x,\infty}=0\) at every atom.
The homomorphism need not respect the involution.
One can realize the \(C^j\) lower semicontinuous ranks by homomorphisms into **bounded** operators continuous from the \(C^j\) norm to operator norm.
A star-preserving realization continuous into measure is possible exactly for ordinary evaluation integrals.

### A bound from polynomials

For such a measure-continuous \(\Pi\), write \(a=\Pi(z)\).
Suppose \(\Pi(p)\in L^2(M)\) on polynomials and for some integer \(r\ge1\) and all polynomials of degree at most \(n\), \(n\ge1\),
\[
                \|\Pi(p)\|_2\le C(1+n)^r \|p\|_{L^2(\nu)}            \tag{2}
\]
for a fixed finite Borel measure \(\nu\) on \(K\), not necessarily \(\mu\).
Then (1) has only orders \(h\le r\).
The same conclusion holds with the right side replaced by \(c_n\|p\|_\infty\) for \(c_n=o(n^r)\), using the supremum on \(K\).
In particular linear growth in (2) forces ordinary pointwise rank integration in **every** matrix size, without a prior assumption that \(a\) is normal.

## Argument

### Flat zero sets

Use [the matrix measures and conditional ranks of C924](Yin_C_A0924_v1.md#ranks-on-germs).
For a scalar \(f\) put \(Z_\infty(f)=\{x:f^{(j)}(x)=0\text{ for all }j\ge0\}\).
If the rank is lower semicontinuous on scalars, then
\[
                              \mu_f(Z_\infty(f))=0 .               \tag{3}
\]
Indeed for a closed subset \(C\) on which all derivatives vanish, approximate \(f\) in the Fréchet topology by \(\chi_\epsilon f\) supported outside \(C\).
To construct the cutoff on the line, convolve the indicator of the set of points of distance at least \(2\epsilon\) from \(C\) with a smooth nonnegative probability bump supported in \((-\epsilon,\epsilon)\), obtained by scaling a fixed bump.
The result is zero within distance \(\epsilon\), one beyond \(3\epsilon\) and its \(j\)-th derivative is bounded by a constant times \(\epsilon^{-j}\).
Every fixed derivative of \(f\) is bounded by every prescribed positive power of \(\epsilon\), up to a fixed constant, within distance \(3\epsilon\) in the interval.
Use Taylor's formula from a nearest point of \(C\), also for endpoints.
The product rule proves convergence.
For empty \(C\) use the constant cutoff.
By (1) of C924, \(\rho(\chi_\epsilon f)\le\mu_f(K\setminus C)\), proving (3).

Every zero of \(f\) of finite order is isolated among the zeros by Taylor expansion and thus the list of such zeros is countable.
Outside the atoms the conditional rank of \(f\) is therefore its pointwise rank almost everywhere, using (3) for the remaining zeros and germ invertibility at nonzeros.
For any fixed matrix apply this to all its minors.
The [local elimination of C924](Yin_C_A0924_v1.md#scalar-tests-and-local-elimination) gives ordinary rank almost everywhere outside \(S\).
No simultaneous null set for all functions is necessary.

### A single atom

At each \(x\in S\) the conditional values are fixed by \(\rho_x(f_x)=\mu_f(\{x\})/\mu(\{x\})\).
In particular (3) kills every germ flat at \(x\).
We give the local calculation to include the infinite endpoint.
Compare [Jaikin-Zapirain and López-Álvarez, Proposition 2.2](../literature/pdf/JL20--arxiv-v1.pdf#page=9) for the classification on a truncated polynomial ring and [Theorem 3.5](../literature/pdf/JL20--arxiv-v1.pdf#page=15) for Dedekind domains.
Our calculation only needs the Taylor coefficients of smooth functions, without an assertion of surjectivity onto the series ring.

For \(t=z-x\) let \(a_j=\rho_x(t^j)\), \(j\ge0\).
The sequence decreases from one and is convex.
Indeed for \(j\ge1\) the triangular matrix with diagonal \(t^j,t^j\) and upper right entry \(t^{j-1}\) has rank at least \(2a_j\).
Swap columns and eliminate with multiples of \(t\), obtaining the diagonal \(t^{j-1},-t^{j+1}\), which gives \(2a_j\le a_{j-1}+a_{j+1}\).
Put
\[
       w_{x,h}=h(a_{h-1}-2a_h+a_{h+1})\quad(h\ge1),\qquad
       w_{x,\infty}=\lim_j a_j .
\]
They are nonnegative and
\[
                  a_j=w_{x,\infty}+\sum_{h\ge1} w_{x,h}(1-j/h)_+ . \tag{4}
\]
Indeed the successive drops \(a_i-a_{i+1}\) decrease to zero, so each equals the sum of its successive differences from \(i\) onward.
Sum these nonnegative contributions from \(i=j\) onward.
At \(j=0\) this gives normalization.

An entry with first nonzero Taylor coefficient of order \(j\) is \(t^j\) times an invertible smooth germ, by Taylor's integral remainder or repeated division by \(t\).
Every entry of order at least \(j\), including a flat one, is divisible by \(t^j\).
In a matrix choose an entry of smallest finite order whenever there is one.
Move it to the upper left and use its divisibility of the other entries to clear its row and column by invertible operations.
Proceed on the remaining rectangle.
If only flat entries remain, their matrix has rank zero by subadditivity.
Thus (4) determines all matrix ranks.
Multiplication by \(t^j\) modulo \(t^h\) has normalized rank \((1-j/h)_+\), while its formal field rank is one.
Each Taylor rank kills flat entries, so (4) gives the asserted mixture on this germ.
The weights are forced.
Together with the diffuse calculation this proves (1).

### Converse and finite orders

The Taylor maps are unital algebra homomorphisms into finite multiplication matrices or the formal field.
Thus all their ranks satisfy the Sylvester axioms.
Their base measures are point masses since a cutoff equal to one near the point maps to the identity and one supported away from the point maps to zero.
Every fixed finite order rank is lower semicontinuous for the norm controlling derivatives through order \(h-1\).
A formal field rank is at least \(r\) exactly when some minor of size \(r\) has a nonzero Taylor coefficient of finite order, also an open condition in the Fréchet topology.
Hence the mixtures are lower semicontinuous at every matrix size by Fatou's lemma.
Their base probabilities and conditional atomic ranks are exactly those displayed, by the converse in C924.

The proof of (1) used only (3) after that condition was established.
Thus (3) characterizes the face since it passes to both summands of any nontrivial convex decomposition by affinity and positivity of the measures.
An extreme member must be over one atom by C924, and uniqueness of the mixture at the atom gives exactly the individual Taylor ranks.
Conversely any decomposition of one of these ranks has both components in the face and both over the same point.
The uniqueness in (4) makes the decomposition trivial.

For the \(C^j\) norm, (1) still holds because convergence in the smooth topology implies \(C^j\) convergence.
At an atom \(x\), apply the cutoff argument for \(C=\{x\}\) to \(f=(z-x)^{j+1}\).
In derivatives up to order \(j\) the product error is \(O(\epsilon)\).
This forces \(a_{j+1}=0\), so (4) excludes every larger Taylor length than \(j+1\).
The converse follows from the continuity tests for the finite Taylor matrices and Fatou's lemma.

### Which homomorphisms realize the ranks?

Rank is lower semicontinuous for convergence in tracial measure.
For a convergent sequence \(Y_n\to Y\), the strict tail of \(Y\) at \(2s\) is at most the rank of \(Y_n\) plus the tail of \(Y-Y_n\) at \(s\), by [the rank cuts](Yin_C_A0766_v1.md#families-of-affiliated-matrices).
First pass to the lower limit and then decrease \(s\) to zero.
Thus a continuous \(\Pi\) as in the statement has (1).

Fix an atom \(x\) and \(\epsilon>0\).
Continuity at zero gives \(j\) and \(\delta>0\) such that \(\|g\|_{C^j}<\delta\) implies \(N_{\Pi(g)}(1)<\epsilon\), where \(N\) denotes the strict singular tail in the tracial state.
Take \(f=(z-x)^{j+1}\) and use the preceding cutoffs, writing \(f=g+h\) with \(h\) supported outside \(x\) and \(g\) arbitrarily small in \(C^j\).
Here \(h=\chi f\), so \(\rho(h)\le\mu_f(K\setminus\{x\})\).
For each \(L>0\) take the error small enough to apply continuity to \(L g\).
It follows that
\[
           N_{\Pi(f)}(1/L)\le\epsilon+\mu_f(K\setminus\{x\}).
\]
Letting \(L\) increase gives \(\mu(\{x\})a_{j+1}\le\epsilon\).
Since \(w_{x,\infty}\le a_{j+1}\) and \(\epsilon\) was arbitrary, the infinite coefficient vanishes.

Conversely, for finite Taylor lengths only, use the direct product von Neumann algebra of the diffuse multiplication algebra and the matrix algebras for each positive weight, omitting zero masses.
Use integration against \(\mu_0\) on the first algebra and the normalized matrix traces weighted by the masses in (1) on the other factors.
This gives a faithful normal tracial state.
The scalar function and its Taylor matrices give affiliated operators there, since every finite collection of matrix components is bounded and the remaining trace mass can be made arbitrarily small.
This also gives continuity in measure, by continuity on the diffuse component and each fixed finite set of blocks.
If the lengths are bounded by \(j+1\), the shift for multiplication by \(t\) has norm at most one on the monomial basis.
The sum of the suprema of the derivatives through order \(j\) divided by the corresponding factorials bounds all the operator norms, proving the stronger realization.

In a star representation \(\Pi(z-x)\) is self-adjoint, so its positive integer powers have the same support.
Formula (1) then gives \(a_1=a_2=\cdots\) at that atom, since away from \(x\) all those powers are units as germs.
With no infinite weight, (4) forces \(a_1=0\).
Thus all the mass is on order one.
Conversely multiplication on \(L^2(\mu)\) realizes ordinary evaluation integrals by a star representation.

### An order bound from polynomial growth

Fix \(x\in S\) and \(R\ge1\) larger than the length of \(K\).
For \(m=2j+1\), \(j\ge1\), set \(u=(z-x)/R\) and take
\[
           p_j(z)=\left(R\,\frac{\sin(m\arcsin u)}m\right)^r
                                              (1-u^2)^j .
\]
These are polynomials of degree at most \(mr+2j\) by [C920](Yin_C_A0920_v1.md#a-polynomial-with-fixed-column-size).
Their leading terms at \(x\) are \((z-x)^r\), and \(\|p_j\|_\infty\le(R/m)^r\).
The functions \(m^r p_j\) tend pointwise to zero, including at \(x\), by the last factor.
Thus \(\|\Pi(p_j)\|_2\to0\) under (2) by bounded convergence against \(\nu\).
The alternative little-oh bound gives the same conclusion.

Let \(f=(z-x)^r\).
For each fixed \(\delta>0\),
\[
         N_{\Pi(f)}(\delta)
                  \le N_{\Pi(p_j)}(\delta)+\rho(f-p_j)
                  \le N_{\Pi(p_j)}(\delta)
                         +1-\mu(\{x\})+\mu(\{x\}) a_{r+1}.
\]
Indeed \(f-p_j\) is divisible by \((z-x)^{r+1}\) at \(x\).
Send \(j\) to infinity and then \(\delta\) to zero.
Since \(\rho(f)=1-\mu(\{x\})+\mu(\{x\})a_r\), this gives \(a_r=a_{r+1}\).
Every finite \(h>r\) contributes a strict drop in (4) if its weight is positive, while the infinite weight is already excluded.
This proves the assertion.

## Current assessment

[Selected decision](#decision-reviewed-smooth-interval)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:33 |
| status | open |
| reason | Classify lower semicontinuous ranks of smooth functions using the localization measures and identify the effect of measure-continuous realization and polynomial growth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Smooth interval with its Fréchet or fixed derivative norm topology, exact atomic and diffuse contributions, all matrix sizes, extreme ranks, tracial realization and the order bound. |
| argument | [Argument](#argument) | Cutoffs on flat sets, local division and convex sequences, elementary Taylor rank decomposition, small-norm tests of large jet lengths, and the localized odd polynomials. |
| dependency | [C924](Yin_C_A0924_v1.md#statement) | Local matrix measures, ranks at germs, uniqueness at atoms, extremality and the finite minor test. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail comparisons in the finite trace. |
| dependency | [C920](Yin_C_A0920_v1.md#polynomial-differentiation-and-the-uniform-bound) | Explicit odd polynomials with unit derivative at zero and the uniform bound. |
| support | [JL20, Proposition 2.2](../literature/pdf/JL20--arxiv-v1.pdf#page=9) | Established classification of the truncated polynomial ring, with [Theorem 3.5](../literature/pdf/JL20--arxiv-v1.pdf#page=15) for the corresponding Dedekind case. Here the local decomposition is proved directly. |

### Decision reviewed-smooth-interval

| Field | Value |
| --- | --- |
| date | 2026-12-20T10:37 |
| status | proved |
| reason | The flat-zero condition removes the diffuse excess. Convex successive ranks of powers determine every atomic weight. Realization in measure removes exactly the infinite Taylor weights, and the localized polynomial bound lowers the finite order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Smooth interval with its Fréchet or fixed derivative norm topology, exact atomic and diffuse contributions, all matrix sizes, extreme ranks, tracial realization and the order bound. |
| argument | [Argument](#argument) | Cutoffs on flat sets, local division and convex sequences, elementary Taylor rank decomposition, small-norm tests of large jet lengths, and the localized odd polynomials. |
| dependency | [C924](Yin_C_A0924_v1.md#statement) | Local matrix measures, ranks at germs, uniqueness at atoms, extremality and the finite minor test. |
| dependency | [C766](Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Rank cuts and tail comparisons in the finite trace. |
| dependency | [C920](Yin_C_A0920_v1.md#polynomial-differentiation-and-the-uniform-bound) | Explicit odd polynomials with unit derivative at zero and the uniform bound. |
| support | [JL20, Proposition 2.2](../literature/pdf/JL20--arxiv-v1.pdf#page=9) | Established classification of the truncated polynomial ring, with [Theorem 3.5](../literature/pdf/JL20--arxiv-v1.pdf#page=15) for the corresponding Dedekind case. Here the local decomposition is proved directly. |
| review | [R883](../audits/reviews/Yin_R_A0883_v1.md#finding) | Full independent check of localization, both kinds of lower semicontinuity, weights, extreme points, realizations, the star specialization and the two growth estimates. |
