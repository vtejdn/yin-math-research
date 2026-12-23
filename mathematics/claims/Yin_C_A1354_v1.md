---
author: Yin
---

# Failure of the scalar cutoff estimate on the universal group in its original marking

For the proposed [weighted boundary test](../strategies/Yin_S_A0099.md#breakthrough-target-and-mechanism) in [A0001](../tasks/Yin_T_A0001_v1.md#contract), Yin singled out the two-generator group \(V_*\) from [C561](Yin_C_A0561_v1.md#the-two-universal-groups).
On 23 December 2026 UTC I adapted the [two forced directions in C1352](Yin_C_A1352_v1.md#arranging-two-forced-directions) to that group.
The calculation only requires a short interval of the cyclic subgroup to have the prescribed distances.
We need no assumption on distortion of long powers.

## Statement

Take \(G=V_*\) with the original generating pair \(a,b\) of [C561 (4)](Yin_C_A0561_v1.md#the-two-lists) and its symmetric word length.
More generally, use any finite list of \(d\) generators including an infinite-order element \(a\), provided
\[
  |a^j|=j \quad (0\le j\le5),\qquad
  \max\{|a^{-3}x|,|a^2 x|\}\le3\quad\Longrightarrow\quad x\in\{e,a\}.       \tag{1}
\]
For \(t>\log(2d)\) with \(q=e^{2t}\) an integer, use the [setup and optimality condition (1) of C1352](Yin_C_A1352_v1.md#setup).
There is a finite integral group-ring row \(B\) of group rank one without a gap on the complement of its kernel, such that for every optimal realization the following hold.

* \(P\) has finite propagation and \(E^*PE=\tfrac12\pi_{\mathcal V}\) with the same two-dimensional label space \(\mathcal V\).
* For every scalar \(f\in c_0(G)\) and integer \(m\ge0\), with \(\kappa>0\) independent of \(f,m\) and the realization,
  \[
  \begin{split}
   N(f)&=\|(I-P)(fT-Tf)D_t\|\\
       &\ge\kappa\sup_{n\in\mathbb Z} e^{t|a^n|}
                      |f(a^{n+1})-f(a^{n-1})|,\\
   f|_{\{|x|\le m\}}=1
       &\quad\Longrightarrow\quad
        N(f)\ge \kappa(1-2d e^{-t}) e^{(t-\log(2d))(m+1)} .
  \end{split}                                                            \tag{2}
  \]
  The norm denotes the supremum on finitely supported unit vectors.
  It tends to infinity for every sequence of such cutoffs tending pointwise to one, with or without a plateau.
* With \(f\) the indicator of the ball of integer radius \(m\ge1\), even replacing the input weight \(D_t\) by its truncation to this ball gives norm at least \(\kappa e^{tm}\).

One may take \(q=64\) for the two specified generators of \(V_*\).
The row itself uses only the cyclic subgroup.
The optimization and the cutoffs are over the entire ambient group.
This does not show failure of rank integrality or rule out a pairing which uses additional cancellation.

## Argument

### Short words on the two generators

In the amalgam \(A*_C B'\) in [the proof of C561](Yin_C_A0561_v1.md#the-two-lists), use \(B'\) for the second vertex group.
The pure powers in \(C\) of each of the two free letters \(a,b\) have exponents divisible by the integer \(M>6\) of that construction.
Indeed the reduced list argument there shows that a freely reduced word on the edge basis involving a letter other than the pure power retains a nontrivial syllable from the other free factor of the vertex group.
The powers \(a^M,b^M\) themselves are in the respective images.
In particular \(a\) has infinite order as the vertex group embeds.

A freely reduced word of length at most six containing \(b^{\pm1}\) cannot represent an element of \(A\).
All its nonempty runs of powers of \(a\) and \(b\) are outside \(C\), so this follows from [amalgam normal form](Yin_C_A0377_v3.md#normal-form-source), including the case of just one run of \(b\).
This gives the first part of (1).
If both lengths in the second part are at most three, concatenate shortest words for \(a^2 x\) and \((a^{-3}x)^{-1}\).
Their product represents \(a^5\), so the freely reduced word is exactly five copies of \(a\).
Reduction removes letters in pairs and there are at most six letters.
Hence there was no cancellation, and the first word has length two or three and consists of copies of \(a\).
This proves (1).

### Isolating the minimum on the whole group

Take the integer columns of [C1352](Yin_C_A1352_v1.md#arranging-two-forced-directions) with the same adjacent inner products \(h_j\), but increase the common squared length to \(L=2(q+1)^2\) by using more private coordinates.
Write \(S=\lambda(a)\),
\[
                  U=(6L)^{-1/2}\sum_{j=-3}^2 b_j S^j,\qquad
                  B=\sqrt{6L}(I-S)U^* .
\]
As before \(U^*U=I\) by the cancellation of the sum of the \(h_j\), and \(I-S\) has trivial kernel but no gap by the infinite cyclic orbit and its normalized interval indicators.
Thus \(Q=UU^*\) has trace one and the row has the required spectral properties.

The matrix of the form \(\|D_t U z\|^2\) has only diagonal entries and couplings from \(x\) to \(a x\) and their reverses, since the nonadjacent columns are orthogonal.
Its form domain is the scalar weighted domain by finite propagation of \(U,U^*\) and \(U^*U=I\), with finite vectors a core.
At \(x=a^n\) the diagonal and forward entry are
\[
           d_n=\tfrac16\sum_{j=-3}^2 q^{|a^{n+j}|},\qquad
           w_n=\tfrac1{6L}\sum_{j=-2}^2 h_j q^{|a^{n+j}|}.
\]
For \(n=-1,0,1,2\) the diagonal and for \(-2\le n\le2\) the forward entries are exactly those of the integer line in C1352 with the new \(L\), by (1).
Thus the span of these four basis vectors reduces the form since \(w_{-2}=w_2=0\).
On it the lowest eigenvalue \(\mu<d_0=d_1\) is double, with orthonormal vectors
\[
 p_-=\alpha\delta_{a^{-1}}+\beta\delta_e,\qquad
 p_+=\beta\delta_a-\alpha\delta_{a^2}
\]
as in C1352.
Indeed \(w_0=0\), \(w_{-1}=-w_1=(1-q^2)/(6L)\), and \(d_{-1}=d_2>d_0\).
In particular \(\alpha,\beta>0\).

For every other input site at least one of the two endpoint lengths \(|a^{-3}x|,|a^2x|\) is at least four.
Each column has at least \(L/2\) private unit coordinates since the shared count is at most \(q^2+q+1\).
Keeping just the private coordinates gives
\[
        \|D_t U z\|^2\ \ge\
                \tfrac1{12}\sum_{x\in G}\sum_{j=-3}^2 q^{|a^j x|}|z(x)|^2.
\]
On the orthogonal complement of the four basis vectors the form is therefore bounded below by \(q^4/12\) times squared norm.
This exceeds \(d_0=(q^3+2q^2+2q+1)/6\) for \(q\ge5\).
Hence there are no other lowest directions even if the group has extra relations away from the prescribed sites.

### The projection and the cutoff

The [calculation for all optimal realizations](Yin_C_A1352_v1.md#all-optimal-realizations) now applies unchanged with \(\mathcal V=\operatorname{span}\{Up_-,Up_+\}\).
It uses the global form minimum with exactly these two directions, the isometry of \(U\), the independence of the powers of \(S\) and the two filters in that calculation.
For the filter formula at any output site \(x\) the translated inputs have values at \(a^j x\), since \(R_x u(a^j)=u(a^j x)\).
Thus the same two Laurent coefficients force \(M^2=(2c\mu)^{-1}\pi_{\mathcal V}\) for all choices.
The projection in the two active labels, up to a constant unitary, is \(VV^*\) for
\[
       V=2^{-1/2}\binom{\alpha S+\beta I}{\beta S^{-1}-\alpha S^{-2}} .
\]
This gives the stated compression and propagation.
The [private coordinate computation](Yin_C_A1352_v1.md#scalar-commutators) at the site \(a^n\) gives the first bound of (2) with \(\kappa=\alpha\beta/\sqrt{24 L c\mu}\).
It uses the actual input weight \(e^{t|a^n|}\).

For a plateau choose the largest \(n\ge0\) with \(|a^n|\le m\), which exists by finiteness of balls.
Sum the differences centered at \(n+1,n+3,\ldots\) and use \(f\in c_0\).
All those sites are distinct and outside the ball, so
\[
      1\le \frac{N(f)}{\kappa}\sum_{j\ge0}e^{-t|a^{n+1+2j}|}
          \le\frac{N(f)}{\kappa}\frac{(2d e^{-t})^{m+1}}{1-2d e^{-t}} .
\]
Without a plateau the same estimate holds with \(|f(a^n)|\) on the left.
Take the lower limit in the sequence with \(m\) fixed, then let \(m\) tend to infinity.

Finally for a sharp ball choose instead the first \(j>0\) with \(|a^j|>m\).
Then \(j\ge2,\ |a^{j-1}|=m,\ |a^{j-2}|\le m\).
The private input at \(a^{j-1}\) survives truncation and the difference has modulus one, proving the last bound.

## Current assessment

[Selected decision](#decision-reviewed-universal-cutoff)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T03:12 |
| status | open |
| reason | The extension to the original two-generator marking and the quantitative bound for scalar cutoffs await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Short-word condition, original marking, all optimal realizations, both cutoff estimates and lack of a gap. |
| argument | [Argument](#argument) | Whole proof including the four sites, the complementary form bound, transfer of the filters, last and first exits. |
| dependency | [C1352](Yin_C_A1352_v1.md#arranging-two-forced-directions) | Integral columns and the two active directions with increased private counts. |
| dependency | [C1352 selection](Yin_C_A1352_v1.md#setup) | Selection under the large exponent and trace normalization. |
| dependency | [C1352 filters](Yin_C_A1352_v1.md#all-optimal-realizations) | Uniqueness up to a label unitary and private-coordinate estimate. |
| dependency | [C561](Yin_C_A0561_v1.md#the-two-lists) | Two free lists and the original pair for the universal group. |
| dependency | [Amalgam normal form](Yin_C_A0377_v3.md#normal-form-source) | Reduced syllables and vertex inclusions. |

### Decision reviewed-universal-cutoff

| Field | Value |
| --- | --- |
| date | 2026-12-23T03:15 |
| status | proved |
| reason | I accept both marking scopes and both cutoff estimates for all realizations. Propagation uses the right-invariant word metric for left convolution. The last exit bound needs no control on distortion of long powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Short-word condition, original marking, all optimal realizations, both cutoff estimates and lack of a gap. |
| argument | [Argument](#argument) | Whole proof including the four sites, the complementary form bound, transfer of the filters, last and first exits. |
| dependency | [C1352](Yin_C_A1352_v1.md#arranging-two-forced-directions) | Integral columns and the two active directions with increased private counts. |
| dependency | [C1352 selection](Yin_C_A1352_v1.md#setup) | Selection under the large exponent and trace normalization. |
| dependency | [C1352 filters](Yin_C_A1352_v1.md#all-optimal-realizations) | Uniqueness up to a label unitary and private-coordinate estimate. |
| dependency | [C561](Yin_C_A0561_v1.md#the-two-lists) | Two free lists and the original pair for the universal group. |
| dependency | [Amalgam normal form](Yin_C_A0377_v3.md#normal-form-source) | Reduced syllables and vertex inclusions. |
| review | [R1309](../audits/reviews/Yin_R_A1309_v1.md#finding) | Independent verification of the full statement and proof, including the original two-generator marking, the ambient complement, both exit arguments and the fixed input scopes. |
