---
author: Yin
---
# Controlling both sides of a graph when eliminating a binary counter

The binary counter of [C1237](Yin_C_A1237_v1.md#reading-a-prefix-during-addition) is a unitary in a corner defined using unbounded inverses.
Converting a matrix in that unitary to a group ring matrix preserves the original inverse as a corner.
The additional entries in the inverse may grow with the number of bits passed by a carry.
We bound them using the number passed at each site.
On an interval of length \(\ell\), after removing a projection of trace \(O(e^{-c t})\), the average **squared** cost is \(O(1+t/\ell)\).
The estimate is uniform over the distribution of the length.

I developed these estimates for Yin on 22 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
They are useful when the required accuracy is a bounded error in a logarithm, so an error of order \(\log t\) may already be too large.

## Statement

### Data from the counter

Use the groups \(J,J'\), binary prefix selection for a list index \(r\), and independent \(C_2\wr\mathbb Z\) with bits \(\xi\) in [C1237 (3)–(5)](Yin_C_A1237_v1.md#reading-a-prefix-during-addition).
Include any further independent group factor \(D\).
We allow compression of the entire counter by a central projection of the dyadic group ring of \(D\), including the identity.
Use the same letters \(e,U,p,V,L,\alpha\) as in C1237 on that compression.
Thus \(e\) is the identity of the working corner, with trace \(\kappa\), \(U\) adds one, \(p\) marks the last position, \(V=U S_\xi\), \(L=V(e-p)\), and \(\alpha=V p V^*\) marks the start.
The compression changes \(\kappa\) by its trace factor.
Use \(\mathcal N\) for the group von Neumann algebra of the product, with normalized group trace \(\tau\), and use the trace \(\mathrm t\) summed over matrix diagonals.
Closed affiliated operations take place in \(L^0(\mathcal N)\).
Use rank given by the trace of the range projection.

Let \(P_{\ell,i}\le e\) mark the sites at position \(i\) of an interval of length \(\ell=2^k\), for \(k\ge1,\ 0\le i<\ell\).
Thus the selected code length on the \(y\)-row is \(k\) and the first \(k\) bits of the \(x\)-row, least significant first, give the number \(i\).
These projections sum to \(e\).
Use the same notation on each component of a finite column.

Let \(X\) be a square matrix given by a fixed polynomial in
\[
                     e,\ U,\ p,\ V,\ L,\ \alpha,
\]
their adjoints and elements in the dyadic group rings of the \(\xi\)-factor and \(D\), using fixed words in markings.
The full identity can also be used.
The label selecting the list index in C1237 is an extra marked group element.
All bounds below may depend on the fixed formulas and coefficient words, including their sizes, but do not depend on the codes, index, groups or lengths.

### The group ring matrix

There is a fixed square matrix \(\widehat X\) over the dyadic group ring on the underlying markings and a pivot \(A\) such that, writing the initial coordinates first,
\[
              \widehat X=\begin{pmatrix}X_0&C\\ B&A\end{pmatrix},
                 \qquad X=X_0-C A^{-1}B .                           \tag{1}
\]
The bounded pivot \(A\) is an affiliated unit.
The matrix \(\widehat X\) is an affiliated unit precisely when \(X\) is.
In that case
\[
   \widehat X^{-1}=S X^{-1} T^*+\operatorname{diag}(0,A^{-1}),
       \qquad S=\binom I{-A^{-1}B},\qquad
                  T=\binom I{-(C A^{-1})^*}.                        \tag{2}
\]
The inverse \(X^{-1}\) is the upper left corner of \(\widehat X^{-1}\).
For \(Z=A^{-1},S,T\) there are uniform bounds
\[
             \mathrm t\mathbf1_{(e^t,\infty)}(|Z|)
                                 \le C_0 e^{-ct}\quad(t\ge1).       \tag{3}
\]
Here and below \(C_0,c\) denote positive constants that may change between estimates.

More precisely, there are projections \(P(t)\le e\) for \(t\ge1\) with
\[
    \mathrm t(e-P(t))\le C_0 e^{-ct},\qquad
        \|S P(t)\|+\|T P(t)\|\le C_0\sqrt{1+t}.                     \tag{4}
\]
The projections use the same event on every initial coordinate.
For nonnegative numbers \(d_{\ell,i}(t)\) one has
\[
 \begin{split}
      \|S P(t)\zeta\|^2+\|T P(t)\zeta\|^2
             &\le C_0\sum_{\ell,i} d_{\ell,i}(t)
                                      \|P_{\ell,i}\zeta\|^2,\\
      \sum_{i=0}^{\ell-1}d_{\ell,i}(t)&\le C_0(\ell+t),
                 \qquad d_{\ell,i}(t)\le C_0(1+t).                  \tag{5}
 \end{split}
\]
The norms on vectors are Hilbert space norms in the regular representation.

In particular put \(P_\ell=\sum_iP_{\ell,i}\).
Suppose a bounded rectangular operator \(W\) has outputs in \(e\), and for some orthogonal input projections \(Q_\ell\) and numbers \(b_\ell\ge0\),
\[
              P_\ell W=P_\ell W Q_\ell,\qquad
              \|P_{\ell,i}W Q_\ell\|\le b_\ell/\sqrt\ell .
\]
Then
\[
           \|S P(t)W\|+\|T P(t) W\|
                   \le C_0\sup_\ell b_\ell\sqrt{1+t/\ell}.            \tag{6}
\]
These estimates include restriction to any set of interval lengths before applying \(S,T\).

## Argument

### Realization by finite systems

Use (3) and (4) of C1237 to expand into a polynomial in the two unitaries
\(\mathcal U(T_0),\mathcal U(T_g)\) and their adjoints.
Here \(T_0\) denotes the forward step called \(T\) in that claim, \(R\) its separate return step and \(T_g\) the forward step with labels.
Before the optional compression, put \(e_0=\rho\pi_{-1,1}\) as there.
Each unitary is
\[
              e_0(1-R)^{-1}u_0\pi_{0,0}(1-A_1)^{-1}e_0
                                      \qquad(A_1=T_0,T_g).          \tag{7}
\]
Keep the complete factors of this formula together when distributing sums in the outer polynomial.
In particular the remaining factors between these unitaries are sums of words or projections commuting with the \(x\)-row, its anchor and the central signs.
In (4) of C1237 the elements of \(J'\) have this property.
All of the inverse operands inside (7) and its adjoint have the form \(1-B_1\) for a step or its adjoint on finite chains, with the full identity.
They are affiliated units and their inverses satisfy (3) by [C1237 (10)](Yin_C_A1237_v1.md#eliminating-the-inverses).
Alternatively each finite inverse has norm at most the length and the chain lengths for these three steps, seen at a site, have exponential tails.

Use a separate sequence of auxiliary variables for each monomial in each entry.
After combining adjacent bounded coefficients a monomial is
\[
               C_0' D_1^{-1} C_1' D_2^{-1}\cdots D_m^{-1}C_m'
\]
with each \(D_i\) an operand just described.
Terms without inverses go directly in \(X_0\).
In the other terms use the equations
\[
       D_m v_m=C_m' x,\qquad
       D_i v_i=C_i'v_{i+1}\quad(1\le i<m)
\]
for the corresponding input \(x\), adding \(C_0'v_1\) to the indicated output.
The auxiliary equations with right sides brought to the left give \(B,A\) in (1).
The pivot is block upper triangular with the \(D_i\) on its diagonal.
Elimination proves (1) and (2) in the affiliated ring, including the equivalence of invertibility.
This is the product construction of [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) written so the intermediate coordinates are visible.

Every entry of \(A^{-1}\) and of the two columns \(S,T\) is a finite sum of finite products of uniformly bounded elements and inverse operands satisfying (3).
These operations preserve (3).
Indeed truncate every such inverse at norm \(e^{\epsilon t}\).
The total discarded rank is \(O(e^{-c\epsilon t})\), since a telescoping difference costs at most the sum of the changed ranks.
The remaining norm is at most \(C_0 e^{C_0\epsilon t}\), below \(e^t\) for a sufficiently small fixed \(\epsilon>0\) and large \(t\).
Intersection with the kernel of the difference bounds the high singular count by the discarded rank, as in [C1237](Yin_C_A1237_v1.md#eliminating-the-inverses).
This proves (3), a fact we will also use for other finite sums and products.

### Cost on the input of one addition

In \(e\) let \(j_+(x)\) be the number of initial ones at sites \(0,1,\ldots\) of the row \(x\), and \(j_-(x)\) the number of initial zeros.
These are functions on the bit space, finite almost surely.
We write \(x+a\) for the row after \(a\in\mathbb Z\) additions in the binary counter, leaving all negative sites fixed.
In particular the first \(k\) digits change by addition modulo \(2^k\).
The \(y\)-row is unchanged.
For a nonnegative function \(d\) of the bits write \(\langle d\zeta,\zeta\rangle\) for the quadratic form of the associated multiplication operator, allowing infinity.

For the forward unitary (7), start on \(e\).
On \(j_+(x)=j\) the first inverse on the input gives the sum of steps of lengths \(0,\ldots,j\), each a partial isometry on this piece.
These images are mutually orthogonal also across different \(j\)'s.
Indeed the initial positions have a preceding one, so they are chain starts for \(A_1\).
Every site in a chain specifies its start by following the unique backwards moves, and the length at that start determines \(j\).
The extra group labels do not change these range tests.
Thus the squared norm after this first inverse is the form with weight \(j_++1\).
The projection \(\pi_{0,0}\) keeps just the last term.
After applying \(u_0\) the new current bit is one with precisely \(j\) zeros preceding it and a one just beyond.
This is the start of an \(R\)-chain of length \(j+1\).
Again the starts and all positions give disjoint images, and the second inverse gives the same squared norm weight.
The leftmost \(e_0\) keeps the return to the anchored position.

For the adjoint, \(R^*=S_0\pi_{0,0}\) on the negative central signs, where \(S_0\) denotes the group shift called \(S\) in C1237.
It proceeds over initial zeros to the first one.
The input has a preceding one, so is a chain start.
The middle \(\pi_{0,0}u_0^{-1}\) keeps exactly the final term and flips that one to zero.
Now the backwards step \(A_1^*\) starts at a current zero and traverses exactly the \(j_-(x)\) preceding zeros until the anchor.
The extra labels for \(T_g^*\) are unitary and preserve the tests on \(x\).
The same disjointness argument gives squared weight \(j_-+1\) for each of the two intermediate inverses.
All norm calculations can first be made on the cuts \(j_\pm\le b\) and then on the orthogonal sum of their pieces.

For a polynomial monomial, the rows of \(-A^{-1}B\) for its auxiliary variables are the suffixes ending, in order of application, at each indicated inverse.
The rows of \(-(C A^{-1})^*\) are up to sign the corresponding suffixes for the adjoint monomial, by the upper triangular inverse formula.
Before the last partially applied unitary in each such suffix there are only completed unitaries, their adjoints and factors commuting with the \(x\)-projections.
On \(e\) each completed factor of (7) adds one and its adjoint subtracts one, with the same changes to the \(x\)-projections in the labelled case.
The other factors have uniformly bounded norm and preserve \(e\).
Combining the squared norm estimates for these finitely many suffixes gives, for some fixed \(b\),
\[
 \|S\zeta\|^2+\|T\zeta\|^2
       \le C_0\langle D(x)\zeta,\zeta\rangle,\qquad
 D(x)=\sum_{|a|\le b}\big(1+j_+(x+a)+j_-(x+a)\big)               \tag{8}
\]
on \(e\) where the right side is finite.
For bounded cuts of \(D\) all the displayed products act on the indicated vectors by the finite-chain formulas.
Thus the estimate there also holds for their affiliated closures.
Exhausting the finite-form domain by these cuts gives the asserted estimate by closedness.

### Averaging over the counter positions

Take \(P(t)\) on \(e\) to require every run length in (8) to be at most \(t\).
Each translated row has independent fair bits at the nonnegative sites, by the permutation of the first \(k\) digits at each \(k\).
Thus the complement of this cut in \(e\) has trace at most \(C_0 2^{-t}\), giving (4).

On \(P_{\ell,i}\), with \(\ell=2^k\), the first \(k\) digits after translation by \(a\) are the digits of \(i+a\bmod\ell\).
Each run length is determined by these digits unless they are all of its specified kind.
In that case bound the length by \(t\) on the chosen cut.
Use these bounds in (8) for \(d_{\ell,i}(t)\), taking the minimum with \(t\) on each individual run.
For either kind and a fixed \(a\), at most \(\ell 2^{-h}\) positions have at least \(h\) initial digits of this kind for \(1\le h\le k\), and only one can continue past \(k\).
The sum of these bounds for the run lengths over the positions is therefore at most
\(\sum_{h=1}^k\ell 2^{-h}+t\le\ell+t\).
This gives (5) since \(P_{\ell,i}\) commutes with the functions in (8).
Applying (5) to \(W\zeta\), the part for each \(\ell\) is at most \(C_0 b_\ell^2(1+t/\ell)\|Q_\ell\zeta\|^2\).
Orthogonality of the \(Q_\ell\) proves (6).

## Current assessment

[Selected decision](#decision-reviewed-counter-graphs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:54 |
| status | open |
| reason | The two intermediate inverse lifts, including the adjoint, and the position estimates need inspection before using them to retain a bounded logarithmic error. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All data, the two-sided realization, tail estimates, cuts (1)–(6) and constants. |
| argument | [Argument](#argument) | Expansion with separate variables, both directions in (7), disjointness and averaging (8). |
| dependency | [C1237](Yin_C_A1237_v1.md#decision-reviewed-critical-tails) | Counter and prefix formulas (3)–(5), chains, interval projections and inverse estimates (10) with rank truncation. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant coefficient Schur realization by a block triangular pivot, used in the explicit path form. |

### Decision reviewed-counter-graphs

| Field | Value |
| --- | --- |
| date | 2026-12-22T05:59 |
| status | proved |
| reason | Both partial inverse columns charge the run length plus one in squared norm. Averaging the translated runs over all positions gives the simultaneous estimate for the lifts. The polynomial and any central compression use the fixed dyadic group ring data specified in the statement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All data, the two-sided realization, tail estimates, cuts (1)–(6) and constants. |
| argument | [Argument](#argument) | Expansion with separate variables, both directions in (7), disjointness and averaging (8). |
| dependency | [C1237](Yin_C_A1237_v1.md#decision-reviewed-critical-tails) | Counter and prefix formulas (3)–(5), chains, interval projections and inverse estimates (10) with rank truncation. |
| dependency | [C12](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant coefficient Schur realization by a block triangular pivot, used in the explicit path form. |
| review | [R1193](../audits/reviews/Yin_R_A1193_v1.md#finding) | The full proof of (1)–(6), including the dyadic data, both directions, the common cut and norms after composition. |
