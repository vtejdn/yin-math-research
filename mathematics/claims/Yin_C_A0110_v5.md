---
author: Yin
---

# Short polynomial kernel chains for the actual Gardam adjoint pencil

## Statement

Let \(1,u,v\) be distinct actual elements of the Gardam type kernel \(H\), with faithful images \(U,V\in D^\times\) as in C_A0108.
Assume the original cubic condition of [C_A0110 v1](../claims/Yin_C_A0110_v1.md#statement).
Write \(K=\mathbb F_2(s)\), \(D_0=\ker\operatorname{Trd}\), and
\[
 A=\operatorname{Ad}U-I,\qquad B=\operatorname{Ad}V-I,
 \qquad M(t)=tA+B\quad\text{on }D_0.
\]
The variable \(t\) is central and independent of \(s\).
If \(\det M(t)=0\), its rank over \(K(t)\) is either six or seven, and there is a nonzero polynomial vector
\[
       w(t)=w_0+t w_1+\cdots+t^m w_m\in D_0[t],
              \qquad M(t)w(t)=0,
\]
with \(1\le m\le3\).
When the generic rank is six, one can take \(m\le2\).
For a vector of least possible degree, \(w_0,w_m,w(1)\) are all nonzero and satisfy
\[
 \begin{split}
  &Bw_0=0,\
  &Aw_{i-1}+Bw_i=0\quad(1\le i\le m),\
  &Aw_m=0.
 \end{split}                                                    \tag{1}
\]
The three endpoint values lie respectively in
\[
 C_D(V)_0,\qquad C_D(U)_0,\qquad C_D(U^{-1}V)_0,                 \tag{2}
\]
where a subscript zero means intersection with \(D_0\).

A degree-one chain exists exactly when the sum of the three two-dimensional spaces in (2) is not direct.
Equivalently, the following six vectors are linearly dependent over \(K\):
\[
 W+\operatorname{Trd}(W)I,\quad
 W^{-1}+\operatorname{Trd}(W^{-1})I,
          \qquad W=V,U,U^{-1}V.                                \tag{3}
\]
This is an exact test on the original words, not on their images in a finite quotient.
The assertions give necessary bounded chain conditions for an identically singular pencil, not a proof of nonsingularity or of the coupled scalar equation \(\lambda=0\).

## Argument

### The actual rank and common-kernel inputs

The cubic hypothesis and C_A0110 v4 imply that \(U,V\) do not commute and that \(\ker A\cap\ker B=0\) on \(D_0\).
Each of \(U,V,U^{-1}V\) is a noncentral element of the degree-three division algebra.
Indeed an actual word with central image is the identity by projective faithfulness in C_A0108.
Its centralizer has dimension three over \(K\), and its trace-zero centralizer has dimension two, by the separable cubic centralizer argument already used in v4.
It follows that
\[
                 \operatorname{rank}A=\operatorname{rank}B
                   =\operatorname{rank}(A+B)=6.                 \tag{4}
\]
For the last equality use
\(A+B=\operatorname{Ad}U\,(I+\operatorname{Ad}(U^{-1}V))\).

The trace pairing \(\langle X,Y\rangle=\operatorname{Trd}(XY)\) is nondegenerate on \(D_0\).
After splitting, the full pairing on three-by-three matrices is nondegenerate, and the same is true before extension of scalars.
The line \(KI\) is nondegenerate since \(\operatorname{Trd}(I)=1\), and \(D_0\) is its orthogonal complement.
The adjoint of \(\operatorname{Ad}U-I\) under this pairing is \(\operatorname{Ad}(U^{-1})-I\), with the same kernel \(C_D(U)_0\).
The corresponding assertion holds for \(V\).
Thus \(A,B\) also have no nonzero common left null vector.

Equation (4) makes the generic rank at least six.
If the determinant vanishes, it is at most seven.
The absence of a common right or left kernel means that no nonzero polynomial kernel vector of degree zero occurs on either side.

### Polynomial bases and maximal minors

The following degree bookkeeping is supplied directly, without invoking a classification of matrix pencils.
Let \(N(t)\) be an \(n\)-by-\(n\) polynomial matrix of rank \(r\) over \(K(t)\), and put \(k=n-r\).
Its polynomial right-kernel module is free of rank \(k\) over the principal ideal domain \(K[t]\).
It is a direct summand of \(K[t]^n\): the quotient is isomorphic to the polynomial image of \(N\), which is a submodule of a free module, hence is free.
The left-kernel module has the same properties.

Choose a polynomial basis \(p_1,\ldots,p_k\) on the right.
It can be changed by unimodular column operations until its leading coefficient vectors are independent.
If they are dependent, select a nonzero dependence and a participating vector of largest degree; subtract suitable scalar multiples of powers of \(t\) times the other participating vectors.
This replaces that vector by one of smaller degree and preserves the basis.
The sum of the nonnegative degrees strictly decreases, so the procedure terminates.
For a resulting basis with degrees \(\varepsilon_i\), its exterior product has degree exactly \(\sum_i\varepsilon_i\).
The analogous left basis has degrees \(\eta_i\) and exterior-product degree \(\sum_i\eta_i\).

The coordinate entries of either exterior product have greatest common divisor one.
Indeed a direct-summand basis matrix has a polynomial left inverse; Cauchy--Binet expresses one as a polynomial linear combination of its maximal minors.
These exterior products are therefore primitive polynomial Pluecker vectors.

Over \(K(t)\), the complementary \(r\)-by-\(r\) minors of \(N\) form, up to the fixed complementary-index signs, an outer product of the right and left kernel Pluecker vectors times one nonzero scalar.
To see this, the exterior product of any \(r\) independent rows spans the one-dimensional top exterior power of the row space, whose complementary coordinates span the top exterior power of its annihilator, the right kernel.
The analogous statement for columns gives the left factor, and fixes the same scalar from any nonzero maximal minor.
Since both polynomial factors are primitive, that scalar is a polynomial: a nonconstant irreducible denominator would have to divide every product of their coordinates, whereas for each such irreducible there is a coordinate of each primitive factor not divisible by it.
Consequently, if every maximal minor has degree at most \(d\), then
\[
                 \sum_i\varepsilon_i+\sum_i\eta_i\le d.        \tag{5}
\]
The degree assertion follows by taking one coordinate of highest degree in each factor; their nonzero product is an actual complementary minor after multiplication by the nonzero scalar.

This is minimal-polynomial-basis degree bookkeeping.
For historical context, the publisher record for G. David Forney, Jr., [Minimal Bases of Rational Vector Spaces, with Applications to Multivariable Linear Systems](https://epubs.siam.org/doi/10.1137/0313029), SIAM Journal on Control 13(3) (1975), 493--520, identifies the minimum-total-degree polynomial-basis formulation.
The present source check verified that bibliographic record and abstract; the publisher PDF was inaccessible through the available web tool, and no theorem or proof in the paper was inspected or adopted.
The special bounds used here rest on the self-contained argument above, not on an uninspected assertion attributed to that source.

### Generic rank six

There are two basis vectors on each side.
Every nonzero member of each kernel module has positive degree, by the absence of common kernels established above.
Thus \(\varepsilon_i,\eta_i\ge1\).
Every six-by-six minor of the affine matrix \(M(t)\) has degree at most six, so (5) gives
\[
             \varepsilon_1+\varepsilon_2+\eta_1+\eta_2\le6.
\]
In particular \(\varepsilon_1+\varepsilon_2\le4\), and at least one right basis vector has degree at most two.
This controls a shortest chain; the two right basis degrees need not be equal, and the larger one is not asserted to be at most two.

### Generic rank seven

The polynomial right and left kernels each have a primitive single generator, say \(p(t),q(t)\), of degrees \(\varepsilon,\eta\ge1\).
The nonzero adjugate factors as
\[
                 \operatorname{adj}M(t)=c(t)p(t)q(t)^{\mathsf T}
\]
with a nonzero polynomial \(c\), by the maximal-minor argument above.
Every entry of the adjugate has degree at most six: its possible degree-seven coefficient is a seven-by-seven minor of \(A\), all of which vanish by (4).
Moreover the entire adjugate vanishes at \(t=0\) and \(t=1\), since \(B\) and \(A+B\) have rank six.
A primitive vector cannot vanish at either point, since otherwise all its coordinates would have the corresponding common linear factor.
Thus \(t(t+1)\) divides \(c(t)\), and
\[
                   \varepsilon+\eta+2\le6.
\]
It follows that \(\varepsilon\le3\), as claimed.
This uses both left and right kernels and all three rank-six positions; absence of a common right kernel alone would not give this bound.

### Endpoint centralizers and the degree-one case

Choose a nonzero polynomial right-kernel vector of least degree \(m\).
Its constant coefficient and its value at one cannot vanish, since division by \(t\) or \(t+1\) would produce a nonzero vector of smaller degree in the same kernel.
Its top coefficient is nonzero by the definition of its degree.
Comparing coefficients of \((tA+B)w(t)=0\) gives (1).
Evaluation at one and (4) give (2).

For \(m=1\), put \(a=w_0\in C_D(V)_0\) and \(b=w_1\in C_D(U)_0\).
The middle chain equation is \(Aa+Bb=0\).
Since \(Ba=Ab=0\), this is equivalent to
\[
                  (A+B)(a+b)=0,
             \quad a+b\in C_D(U^{-1}V)_0.                       \tag{6}
\]
The three centralizer planes intersect pairwise only in zero.
For example a common trace-zero centralizer vector for \(U\) and \(U^{-1}V\) also commutes with \(V\), and the actual-pair common-kernel exclusion applies; the other pairs are the same calculation.
Hence any nontrivial relation among the three planes in (6) has all three components nonzero and gives a genuine degree-one chain, and conversely every such chain supplies that relation.

For each noncentral \(W\), the vectors \(I,W,W^{-1}\) are independent because \(W\) has minimal polynomial of degree three and nonzero norm.
Projection onto the trace-zero subspace along \(KI\) therefore gives the two vectors in (3) as a basis of \(C_D(W)_0\).
This proves the six-vector characterization.

### Finite tests and the remaining gap

For fixed actual words, equation (1) at a chosen \(m\) is a finite linear system over \(K\) with block matrix
\[
 \begin{pmatrix}
 B&0&\cdots&0\\
 A&B&\ddots&\vdots\\
 0&A&\ddots&0\\
 \vdots&\ddots&\ddots&B\\
 0&\cdots&0&A
 \end{pmatrix}.
\]
It has \(8(m+2)\) rows and \(8(m+1)\) columns.
The first failed injectivity among \(m=1,2,3\) detects a polynomial chain, and if all three are injective then the adjoint pencil is nonsingular under the actual-word and cubic hypotheses.
In generic rank six it suffices to reach \(m=2\).
The coefficients are elements of the original rational center; no truncation of series or finite quotient is involved.

The argument has not excluded chains of degree two or three, nor shown that a degree-one relation implies \(\lambda=0\).
The local word condition enters through the established removal of common kernels; the chain coefficients themselves are not asserted to be actual group images.
In particular one cannot apply the constant-field centralizer theorem to an arbitrary endpoint vector merely because it centralizes one actual word.
The next structural question is whether a linear dependence in (3), followed if necessary by the length-two and length-three recurrences, forces the coupled cubic condition using additional properties of the actual word image.
The finite degree bound isolates this remaining problem without equating a singular pencil with a common kernel.

The canonical background source is [For75](../audits/literature/For75/readme.md#yin-edition-and-inspection-limits); only its publisher metadata and abstract have been verified, and the proof above does not invoke an unread theorem.


## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:29 |
| status | open |
| reason | This fixed candidate and its precise limitations await independent whole-argument inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact proposed result and its scope. |
| argument | [Argument](#argument) | The full derivation and stated limitations. |

### Decision reviewed-short-chains

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:39 |
| status | proved |
| reason | Independent whole-argument review verifies the self-contained degree bounds and the exact centralizer and finite-system criteria. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Shortest-chain bounds for both generic ranks, endpoint conditions and the degree-one equivalence under the actual-word cubic hypotheses. |
| argument | [Argument](#argument) | Entire self-contained degree proof, actual-image inputs, centralizer calculation and exact finite systems; no exclusion of the remaining positive-degree chains. |
| review | [Independent whole-argument finding](../audits/reviews/Yin_R_A0256_v1.md#whole-finding) | Complete statement and argument with the necessary dependency interfaces and the unchanged For75 source limitation. |

## Current assessment

[Selected decision](#decision-reviewed-short-chains)
