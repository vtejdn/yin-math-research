---
author: Yin
---

# Divisibility of the size from the top band of a cubic cover

For Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) on 30 December 2026 UTC, I tested the full comparison of [C1999](Yin_C_A1999_v1.md#statement) without requiring the same component to supply two different bands as in [C2544](Yin_C_A2544_v1.md#two-bands-in-the-cubic-examples).
I use the absolute degrees of the target and the exact final edge replacements of the source.
The first step is a direct diameter estimate for the three generating reflections.
The second is a count of the whole separated band, including all its mass from the upper end down to the gap.

## Statement

Let \(l=l_g\) be the number of vertices on one side of the finite Cayley graph used in [C1484](Yin_C_A1484_v1.md#short-explicit-edge-replacements), with its prescribed power of two.
Use its biadjacency with one edge deleted for **every** edge of an arbitrary cubic bipartite multigraph on \(m\ge1\) vertices per side, with any group labels as in [C1483](Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth).
In particular all internal signs and labels of the inserted graphs are positive and trivial, respectively.
Write \(B\) for the resulting biadjacency, of size \(m(1+3l)\).
Write \(F_X(t)\) for the trace of the singular values strictly above \(t\), divided by the matrix size.

There are absolute \(c,a>0\) such that, for all sufficiently large \(g\), writing \(\gamma=c(1+\log l)^{-a}\), we have
\[
             F_B(t)=\frac{3}{1+3l}
             \qquad(3-\gamma\le t<3-1/l).                           \tag{1}
\]
Put \(d=1+3l\).
Let \(Y\in M_k(\mathbb ZG)\) for **any torsion-free** \(G\), with absolute row and column sums at most three including all coefficient multiplicities.
No connectivity or injectivity of \(Y\) is assumed.
For \(0\le\delta\le1/(2l)\) suppose
\[
        F_Y(t+\delta)\le F_B(t)+\delta,\qquad
        F_B(t+\delta)\le F_Y(t)+\delta                             \tag{2}
\]
at \(t=3-\gamma\) and \(t=3-2/l\).
Then
\[
  \log(16kd)\le l^{1/400},\qquad 16 k^2 d\sqrt l\,\delta\le1
                  \quad\Longrightarrow\quad d\mid k .               \tag{3}
\]
In particular for \(g=\lfloor\kappa\log L\rfloor\) as in C1484 and \(\delta=L^{-1/8}\), for all large \(L\),
\[
                k\le L^{1/17}\quad\Longrightarrow\quad d\mid k,
                \qquad k\ge 1+3l\quad\text{in all cases}.           \tag{4}
\]
The lower bound grows as a positive power of \(L\), for every sufficiently large girth parameter in this family.
The comparison needs neither a test of the small singular values nor control over the middle of the law.

## Argument

### Short words for the three reflections

Use the smallest \(v\) with \(2^v>5^g+1\) and set \(Q=2I-\mathbf1\mathbf1^{\mathsf T}\), in dimension three.
The generators \(S_i=I-2e_i e_i^{\mathsf T}Q\) are the integral involutions of C1484 and preserve \(Q\), since \(Q_{ii}=1\).
Write \(\Delta_g\) for the group they generate modulo \(2^v\).
We prove that its diameter \(D\) in these same generators satisfies
\[
                        D\le C(1+\log l)^{a_0}                     \tag{5}
\]
with absolute constants.
This is the commutator approximation method used by [Bradford](../audits/literature/Bra18/readme.md#yin), in particular the loss in depth in Proposition 2.5 and the clearing of denominators in Proposition 4.11.
I check the arithmetic here directly, including the prime two.

All congruences of rational matrices below use only odd denominators.
For cyclic pairs \(ij=12,23,31\) put \(J_{ij}=S_i S_j-I\) and \(A_{ij}=(J_{ij}-J_{ij}^2/2)/2\).
Direct multiplication gives
\[
 J_{12}=\begin{pmatrix}2&-2&6\\2&-2&2\\0&0&0\end{pmatrix},\qquad
 J_{12}^2=\begin{pmatrix}0&0&8\\0&0&8\\0&0&0\end{pmatrix},\qquad
 J_{12}^3=0.
\]
Use the three matrices
\[
 A=A_{12}=\begin{pmatrix}1&-1&1\\1&-1&-1\\0&0&0\end{pmatrix},\quad
 B_0=A_{23}=\begin{pmatrix}0&0&0\\1&1&-1\\-1&1&-1\end{pmatrix},\quad
 C_0=\tfrac12(A_{12}+A_{23}+A_{31})
       =\begin{pmatrix}0&-1&1\\1&0&-1\\-1&1&0\end{pmatrix}.
\]
They form a basis for \(Z^{\mathsf T}Q+QZ=0\) over the rationals with odd denominators.
They satisfy the equation, and the space over \(\mathbb Q\) has dimension three by the isomorphism \(Z\mapsto QZ\) to skew matrices.
Their entries in positions \(11,22,12\) give determinant \(-1\), so there are no denominators in extracting the three coordinates.
The brackets \(UV-VU\) are
\[
 [A,B_0]=-2A-2B_0+2C_0,\qquad
 [B_0,C_0]=2A+B_0-2C_0,\qquad
 [C_0,A]=A+2B_0-2C_0 .
\]
The coefficient determinant is \(-2\), so double each basis element is a fixed integral combination of these brackets.

For each \(n\ge4\) and each basis element \(Z\) there is a word representing \(I+2^n Z\) modulo \(2^{n+1}\).
Indeed \((S_iS_j)^{2^{n-1}}=I+2^n A_{ij}+2^{2n-1}A_{ij}^2\) by the displayed nilpotence.
This works for the first two matrices.
For \(C_0\) multiply the three cyclic powers at level \(n-1\).
The errors there are divisible by \(2^{2n-3}\) and all cross terms by \(2^{2n-2}\), sufficient for \(n\ge4\).

Conversely, if an integral word has value \(W=I+2^n X\), then
\[
                  Z'=X(I+2^{n-1}X)^{-1}
                  \quad\text{satisfies}\quad
                  (Z')^{\mathsf T}Q+QZ'=0 .
\]
Indeed \(W^{\mathsf T}QW=Q\) gives \(X^{\mathsf T}Q+QX+2^n X^{\mathsf T}QX=0\).
Multiplying the proposed identity on the left by \((I+2^{n-1}X)^{\mathsf T}\) and on the right by \(I+2^{n-1}X\) gives exactly this equation.
The inverse uses odd denominators and \(Z'\equiv X\bmod 2^{n-1}\).
Thus the next binary digit of a word at level \(n\ge4\) is spanned by the three matrices.
Also, a word for a given basis element at level \(n\) can be corrected to represent \(I+2^n Z\) modulo \(2^{n+2}\) with at most three more words at level \(n+1\).
Indeed \(X\equiv Z\bmod2\), and \((X-Z)/2\) modulo two is represented by \((Z'-Z)/2\) in the same Lie algebra.

Let \(L(n)\) be the largest of the three shortest lengths for the single digit at level \(n\).
For \(n\ge9\) take \(p+q=n-1\) with \(4\le p\le q\le p+1\).
Use the corrected words at levels \(p,q\) for two basis elements \(U,V\).
Their group commutator is
\[
                        I+2^{n-1}[U,V]\pmod {2^{n+1}}.
\]
For word values \(X_1,X_2\), subtract the identity in \(X_1 X_2 X_1^{-1}X_2^{-1}\) and use \((X_1X_2-X_2X_1)X_1^{-1}X_2^{-1}\).
The two corrected digits give the needed precision and the inverses are identities modulo four.
Taking bounded products and inverses realizes double any basis element at level \(n-1\), hence its single digit at \(n\).
It follows that
\[
                 L(n)\le C_1\max_{4\le j\le q+1}L(j).
\]
Since \(q+1\le 3n/4\), induction gives a polynomial bound by taking a power \(a_1\) with \(C_1(3/4)^{a_1}\le1\) and handling \(4\le n\le8\) first.
Match the residue modulo sixteen by a word of bounded length in that fixed finite image.
Then on the remaining quotient word correct the digits successively for \(4\le n<v\), using at most three such words at each level.
This bounds the diameter by a polynomial in \(v\).
The tree ball in C1484 gives \(\log l\gg g\) and \(v=O(g)\), proving (5).

### Exactly one large direction per inserted graph

On the finite Cayley graph let \(E(f)\) be the sum of squared differences over unordered edges, for values in any complex Hilbert space.
On functions of mean zero,
\[
                         \|f\|_2^2\le D^2 E(f).
\]
Indeed the squared displacement by a generator, summed over all sites, is at most \(2 E(f)\).
For a word of length at most \(D\) the norm displacement is at most \(D\sqrt{2 E(f)}\) by telescoping the regular unitary action whose generators traverse the edges.
Averaging its square over the whole group gives \(2\|f\|_2^2\) by the mean-zero assumption.

After deleting one edge the remaining energy is at least \(E(f)/3\).
For scalar values orient the edges and take the orthogonal projection onto the range of the edge difference map.
Its rank is \(2l-1\) by connectivity and its diagonal is constant by edge transitivity, since changing orientations only changes signs.
Thus its diagonal is \((2l-1)/(3l)\).
By Cauchy–Schwarz against the projected coordinate vector, the squared difference across any one edge is at most this fraction of \(E(f)\).
The same estimate follows for Hilbert space values by summing in orthonormal coordinates.

Write \(\mathcal A\) for the bipartite adjacency associated to \(B\).
Then \(3I-\mathcal A\) has form the sum of squared differences with the specified unitary transports.
Inside each inserted graph all these transports are trivial.
On the space of vectors constant on each of the \(3m\) inserted graphs independently, zero on old sites, the Rayleigh quotient of \(3I-\mathcal A\) is \(1/l\).
Indeed the two attachments of each graph contribute twice the squared norm of its value and the graph has \(2l\) vertices.
The summed trace dimension of this space is \(3m\).

On the orthogonal complement the values in each inserted graph have mean zero, so their total squared norm is at most \(3D^2\) times the full energy.
For each old site select one attachment.
The squared norm on the old site is bounded by twice that edge's energy plus twice the squared norm at its inserted endpoint by unitarity.
The selected endpoints are distinct by the construction.
Thus on this complement the full squared norm is bounded by \((2+9D^2)\) times the full energy.
By (5) take \(\gamma=c(1+\log l)^{-a}\le (2+9D^2)^{-1}\), which exceeds \(2/l\) for large \(l\).

For every threshold in (1), the spectral space of \(\mathcal A\) strictly above it meets this complement trivially.
The spectral space through the threshold meets the original space of constants trivially.
By the two trace dimension inequalities the space strictly above has dimension exactly \(3m\).
On positive thresholds its dimension equals the summed trace for \(|B|\) by polar decomposition of the biadjacency.
Division by \(m(1+3l)\) proves (1).

### The denominator in the target

Let \(\mathcal A_Y\) denote the bipartite adjacency for \(Y\) on \(2k\) types.
Put \(\lambda=3/d\).
Use the second inequality of (2) at \(t=3-2/l\) and the first one at \(t=3-\gamma\).
They give
\[
           F_Y(3-2/l)\ge\lambda-\delta,\qquad
           F_Y(3-\gamma/2)\le\lambda+\delta .                      \tag{6}
\]
Indeed both source readings lie in (1), and \(\delta\le\gamma/2\) for large \(l\).
These two inequalities (6) alone suffice for the rest of the proof.

Take
\[
          R=\sqrt l,\quad T=2(\log R)/\gamma,\quad
          H=\exp(-T(3I-\mathcal A_Y)).
\]
The real kernel of \(H\) is positive semidefinite and has absolute row sums at most one by the exponential series, since \(\mathcal A_Y\) has absolute row sums at most three.
It commutes with the free right action.
On the spectrum above \(3-2/l\) the exponential is at least \(1-2T/l\ge1-1/R\) for large \(l\).
On the spectrum through \(3-\gamma/2\) it is at most \(1/R\).
Thus the projections of [C2545](Yin_C_A2545_v1.md#statement) satisfy
\[
          |\mathrm t P-k\lambda|\le k\delta,\qquad
          \mathrm t M\le 2k\delta.                                 \tag{7}
\]
There is only one copy of the positive singular space on the positive half of the adjacency spectrum.
This explains the factor \(k\) in the first estimate, although there are \(2k\) types.

Use \(\theta=1/(4d)\).
For \(N=2k\) in C2545 the two size conditions of (3) give \(\log(2N/\theta)\le R^{1/200}\) and \(2k\delta\le\theta/(NR)\).
Consequently some integer \(z\) has
\[
              |3k/d-z|\le k\delta+\theta<1/d .
\]
This gives \(d\mid 3k\), hence \(d\mid k\) as claimed.
In (4) the hypotheses follow from \(L^\mu\le l\le C L^{10^{-10}/4}\) for some fixed \(\mu>0\) by the tree ball and the size bound in C1484.
Indeed \(2/17-1/8+(3/2)10^{-10}/4<0\), and \(\log(16kd)=O(\log L)\) in the stated size range.
Above that range the lower bound is automatic.

### Other targets and limits

There is a variant of (3) for exact equality of the singular laws, and of (4) for the comparison at **all** \(t\ge0\), that drops the absolute degree bound.
Assume that no closed walk of length four on group sites has negative sign.
Also assume that a row or column containing a coefficient of absolute value two never has sum of squares four or five.
This includes all matrices with coefficients in \(\{0,1\}\) and allows arbitrary signs for coefficients of absolute value one subject to the condition on walks.
In the approximate case impose also \(\|Y\|_{\ell^1}\le Ck\) for a fixed \(C\) in the total coefficient convention.
Under these hypotheses the same conclusions hold.

Indeed consider only \(k\le L^{1/17}\) in the approximate case.
Let \(D_1\) be the largest absolute row or column sum and \(h_i\) the sum of squares of the coefficients at type \(i\) of the adjacency.
Then \(\|\mathcal A_Y\|\le D_1\) and \(D_1\le\max_i h_i\) by integrality.
The first inequality of (2) at three gives \(F_Y(3+\delta)\le\delta\).
The adjacency spectral projection outside \([-3-\delta,3+\delta]\) thus has summed trace at most \(2k\delta\).
In particular its diagonal at any site is at most \(2k\delta\), so
\[
                        h_i\le (3+\delta)^2+2k\delta D_1^2 .
\]
Since \(D_1\le Ck\) and \(k^2\delta=o(1)\), this bounds \(D_1\) by an absolute constant for large \(L\).
The normalized second and fourth moments of \(\mathcal A_Y\) now differ from those of the source by \(O(\delta)=o(1/k)\) by [C1999 (5)](Yin_C_A1999_v1.md#from-approximation-to-exact-moments).
In the exact case the moments agree without these arguments.
By the girth of the final replacements, also seen in [C1999 (2)](Yin_C_A1999_v1.md#the-first-excess-over-the-tree), the source moments are those of the cubic tree, \(3\) and \(15\).
The target moments belong to \(k^{-1}\mathbb Z\), so they coincide exactly in the approximate case as well.

At each site \(x\) let \(a_{xy}\) denote the integer adjacency entries, already combining any multiplicities, and set
\[
                 h_x=\sum_y a_{xy}^2,\qquad c_x=\sum_y a_{xy}^4.
\]
Use \(\mathbb E\) for the average over the \(2k\) types.
At \(x\) the closed walks of length four having either the opposite vertex equal to \(x\) or the first and third neighbors equal contribute
\(h_x^2+\sum_y a_{xy}^2 h_y-c_x\).
Every other walk contributes nonnegatively under the sign condition.
In the average, the middle sum contributes \(\mathbb E h_x^2\) by reversing the directed edges, counted with their squared coefficients.
Consequently
\[
             \mathbb E h_x=3,\qquad
             15\ge\mathbb E(2h_x^2-c_x)
               =15+\mathbb E\big(2(h_x-3)^2-(c_x-h_x)\big).
\]
The term in parentheses is nonnegative.
It is positive when \(h_x<3\).
For \(h_x\le5\) all nonzero coefficients have absolute value one by the assumption on twos.
For \(6\le h_x\le8\) at most \(\lfloor h_x/4\rfloor\) coefficients have absolute value two and the others have absolute value at most one, so \(c_x-h_x\le12\lfloor h_x/4\rfloor<2(h_x-3)^2\).
For \(h_x\ge9\) use \(c_x-h_x\le h_x^2-h_x\le2(h_x-3)^2\).
There can be no type below three, hence every \(h_x\) equals three by its average.
Every absolute degree is then three, so the first part applies.

The top band, even with its gap and denominator, depends on the specified last replacements.
The source also satisfies (1) with all labels evaluated at the identity.
Thus (3) restricts how a model represents the whole band and does not prevent transfer of only the small singular values.
In particular it gives no lower bound for the logarithmic integral in the general torsion-free question of A0006.

In searching for (5) I checked the repository's cubic constructions, congruence and diameter records and the public discovery scope recorded in [the earlier search](Yin_C_A2516_v1.md#scope-of-the-comparison).
The search on 30 December 2026 UTC for finite congruence quotients, analytic pro-\(p\) groups and diameter estimates identified the method of Bradford used here.
No general pro-\(p\) diameter theorem is required.

## Current assessment

[Selected decision](#decision-reviewed-top-band)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The upper band in (1), the comparison and divisibility in (2)–(4) and the additional moment-based variant. |
| argument | [Argument](#argument) | The direct diameter calculation, projection on edge gradients, two counts, heat kernel, arithmetic and moment comparison. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Reflection generators, power of two, Cayley graph, edge transitivity, girth, order and choice of parameters. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Last edge replacements, labels and attachments. |
| dependency | [C1999](Yin_C_A1999_v1.md#decision-reviewed-first-excess) | Comparison convention, cubic moments and the tail-to-moment estimate (5) there. |
| dependency | [C2545](Yin_C_A2545_v1.md#decision-reviewed-isolated-band) | Integer estimate for an isolated band with small intermediate trace for signed kernels. |
| support | [Bra18](../audits/literature/Bra18/readme.md#yin) | Attribution for the profinite commutator method, with all estimates for these generators proved here. |
| support | [C2544](Yin_C_A2544_v1.md#decision-reviewed-translates) | Earlier restrictions on comparisons for one component. |

### Decision reviewed-top-band

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:54 |
| status | proved |
| reason | I accept the proof for all sufficiently large girths, with the indicated degree condition or the separate sign and multiplicity hypotheses. The comparison uses the whole isolated band and leaves the small singular values alone open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The upper band in (1), the comparison and divisibility in (2)–(4) and the additional moment-based variant. |
| argument | [Argument](#argument) | The direct diameter calculation, projection on edge gradients, two counts, heat kernel, arithmetic and moment comparison. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Reflection generators, power of two, Cayley graph, edge transitivity, girth, order and choice of parameters. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Last edge replacements, labels and attachments. |
| dependency | [C1999](Yin_C_A1999_v1.md#decision-reviewed-first-excess) | Comparison convention, cubic moments and the tail-to-moment estimate (5) there. |
| dependency | [C2545](Yin_C_A2545_v1.md#decision-reviewed-isolated-band) | Integer estimate for an isolated band with small intermediate trace for signed kernels. |
| support | [Bra18](../audits/literature/Bra18/readme.md#yin) | Attribution for the profinite commutator method, with all estimates for these generators proved here. |
| support | [C2544](Yin_C_A2544_v1.md#decision-reviewed-translates) | Earlier restrictions on comparisons for one component. |
| review | [R2525](../audits/reviews/Yin_R_A2525_v1.md#finding) | Independent review of both variants, the commutator calculation, the spectral counts and the integer test. |
