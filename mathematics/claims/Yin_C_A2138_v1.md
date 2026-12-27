---
author: Yin
---

# Rational spectral projections on the original group from a lifted inverse with finitely many discrepancies

Under the [finite discrepancy test of C2136](Yin_C_A2136_v1.md#statement), every spectral projection at a point of the Gram spectrum belongs to the **actual division closure on the original group**.
This holds with torsion allowed and without any assumption about integer ranks.
The linear realization of each entry can be chosen with size at most linear in the total length of the exceptional sites, at a fixed free matrix.

I obtained the proof for Yin on 27 December 2026 UTC for [A0003](../tasks/Yin_T_A0003_v3.md#contract), [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions), [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For the comparison between formal words and evaluation see [L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-convergent-quotient-realizations-radial-limits-and-geodesic-sections).
The [finite Hankel reconstruction in C406 v2](Yin_C_A0406_v2.md#statement) treats a free quotient with coefficient operators.
Here the free group maps **onto** the group under test.
We must still obtain an actual invertible pencil downstairs.
For this we use a bound on the number of words with the same image on the support of a square summable series.

## Statement

### Square summable word coefficients

Take a finite alphabet \(T\), its free monoid \(T^*\) with empty word \(\varnothing\), a discrete group \(G\) and a monoid homomorphism \(\rho:T^*\to G\).
Let \(f:T^*\to\mathbb C\) be square summable, with
\[
  \sup_{x\in G}\#\{w:\rho(w)=x,\ f(w)\ne0\}<\infty,\qquad
          h=\operatorname{rank}(f(uv))_{u,v\in T^*}<\infty .         \tag{1}
\]
The rank here is the supremum of the ordinary ranks of finite submatrices.
Sum \(f(w)\) over each fiber to obtain Fourier coefficients of \(Y\in L^2(\mathcal N(G))\), viewed in the affiliated algebra.
Then \(Y\) belongs to the division closure \(D_G\) of \(\mathbb CG\).
For \(h>0\) it has the form
\[
               Y=\lambda\left(I_h-\sum_{a\in T}M_a\rho(a)\right)^{-1}
                      \gamma                                        \tag{2}
\]
with constant complex matrices and an inverse whose entries are square summable.
The series of nonnegative powers of \(\sum_a M_a\rho(a)\) converges to this inverse in the summed square norm, with exponentially small tails.
For \(h=0\) the element is zero.
If the image of the letters generates \(G\), the Fourier coefficients of \(Y\) have exponentially small square norm tails in the corresponding symmetric word length.

### Spectral projections

Take the entire setting of [C2136](Yin_C_A2136_v1.md#statement) with finite-rank free group \(F\), quotient \(\pi:F\to G\), signed alphabet \(T\), matrices \(A_F,A_G\) of width \(b\), Gram matrices \(X_H=A_H^*A_H\), and the test at a single transcendental \(t_0>0\).
Use its total number \(p\) of extra sites and length bound \(R\ge1\).
Let \(r\ge1\) be an integer bounding the lengths in \(X_F\), and \(B_r\) the word ball in \(F\).
Then for each real \(\xi\), every entry of
\[
                            \mathbf1_{\{\xi\}}(X_G)
\]
has a representation as in (2) or is zero.
Here \(\rho\) takes the letters to their images in \(G\), and one can use
\[
                        h\le 2+2pR+ |T| b |B_r| .                  \tag{3}
\]
The same bound works for the entries of each \(R_G(t)=(I+t X_G)^{-1}\), \(t\ge0\), without a uniform assertion about their rates of decay.
In particular \(\pi_{\ker A_G}\), the support projections and \(A_G^\dagger\) have entries in \(D_G\).
Thus the extra group hypothesis for the division closure conclusion in C2136 is unnecessary in this case.
We do not infer integer rank for arbitrary torsion-free groups from the existence of these representations.

## Argument

### Recovering all entries of the linear system

Assume \(h>0\).
Use the finite space spanned by the rows \(f_u(v)=f(uv)\) in (1), as in [Berstel and Reutenauer, Proposition 5.1 and Corollary 5.4](../audits/literature/BR10/Yin_U001.md#br10-u001).
Its dimension is \(h\) since any finite independent list of functions can be distinguished on finitely many arguments, by taking a basis of the coordinate evaluations on that span.
Choose row basis \(f_{u_i}\) and words \(v_j\) so \(H=(f(u_i v_j))_{ij}\) is invertible.
The operator \(g(v)\mapsto g(av)\) preserves the span and has matrix \(M_a\) acting on **row** coordinates on the right.
Indeed it sends \(f_u\) to \(f_{ua}\).
For \(w=a_1\cdots a_m\) set \(M_w=M_{a_1}\cdots M_{a_m}\), with empty product \(I_h\).
Use \(\lambda\) the row for \(f\) and \(\gamma\) evaluation at the empty word.
Then
\[
       f(w)=\lambda M_w\gamma,\qquad
                  M_w=(f(u_i w v_j))_{ij} H^{-1}.                    \tag{4}
\]

Put \(c_m=\sum_{|w|=m}\|M_w\|_{\rm HS}^2\) with ordinary matrix Hilbert–Schmidt norm.
By (4), \(\sum_m c_m<\infty\), since for each \(i,j\) the words \(u_i w v_j\) are distinct as \(w\) varies.
Moreover \(c_{m+n}\le c_m c_n\) by splitting every word after \(m\) letters and using submultiplicativity.
Some positive \(m\) has \(c_m<1\), so division with remainder gives exponential decay, including the case of eventual zeros.

Let the first bound of (1) be \(k\).
For a fixed \(x\in G\), at most \(k h^2\) words \(w\) with \(\rho(w)=x\) have \(M_w\ne0\).
Indeed each needs some nonzero \(f(u_i w v_j)\), and for each pair the images of the latter words are fixed.
For the group-ring matrix \(B=\sum_a M_a\rho(a)\), Cauchy–Schwarz in each fiber gives
\[
                        \|B^m\|_2^2\le k h^2 c_m
\]
using the summed regular trace.
Thus the geometric series converges exponentially in square norm to a matrix \(U\).
Multiplication by \(I_h-B\) is continuous on either side in that norm, since it is a bounded matrix.
Telescoping gives \((I_h-B)U=U(I_h-B)=I_h\).
Hence these identities hold in the affiliated algebra and \(U\) has entries in the actual division closure by [the Gram elimination in C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic).
This argument uses only a finitely generated subgroup of \(G\), with the same inverses on right cosets if \(G\) is larger.
Applying \(\lambda,\gamma\) on the two sides sums exactly the proposed Fourier coefficients by (4).
We get (2) and the tail assertion because powers through degree \(m\) use words of length at most \(m\).
No convergence in operator norm was required.

### A uniform bound from one cut in the free tree

Fix an output column \(\alpha\) of the inverse downstairs and use its chosen lifted support \(S\) in [C2136](Yin_C_A2136_v1.md#restoring-the-inverse-equation).
Use the finite set of free group positions \(P\) consisting of the identity and the positions of all members of multiple output fibers in that column.
A fiber with \(j\ge2\) members contributes at most \(2(j-1)\) members.
Thus the sum of the word lengths in \(P\) is at most \(2pR\).

Suppose for now that a square summable column \(Y\) on \(F\) satisfies
\[
           (I+tX_F)Y=C,\qquad
                        \operatorname{supp} C\subseteq P ,           \tag{5}
\]
with \(t\) nonnegative real or nonreal complex.
For one component \(Y_j\) let \(f(w)\) be its Fourier coefficient at a reduced word \(w\), extended by zero to nonreduced words.
We prove the rank bound (3) for its Hankel matrix, independently of \(t\) and of the values in \(C\).

Only columns indexed by reduced words \(v\) can be nonzero.
Separate out the suffixes \(v\) of words in \(P\), including the empty word.
There are at most \(1+2pR\) of these.
For any remaining \(v\), put \(Y_v(x)=Y(xv)\).
By right translation this column satisfies (5) with right side supported in \(P v^{-1}\).
Every word there ends in the inverse of the first letter of \(v\), since cancellation of the whole \(v^{-1}\) would mean that \(v\) was one of the excluded suffixes.

As in C2136 use the tree with edges given by left multiplication.
Cut it at the identity, and let \(U_a\) be the component of words ending in the signed letter \(a\).
If \(a\) is the inverse first letter of \(v\), all the entries in the Hankel column on these rows are zero since the concatenations are not reduced.
On every other \(U_a\) they are the \(j\)-th component of \(Y_v\) there.
For such an \(a\) the translated right side vanishes on \(U_a\), so
\[
  \big(I+t (X_F)_{U_a U_a}\big) (Y_v)_{U_a}
       =-t (X_F)_{U_a,U_a^c}(Y_v)_{U_a^c} .
\]
The left block is invertible by the spectral theorem since the compression of \(X_F\) is bounded positive.
Only the values outside \(U_a\) in \(B_r\) can contribute on the right, by propagation and the cut at the identity.
Thus for fixed \(a,t\) the space of possible column restrictions to those rows has dimension at most \(b|B_r|\), also allowing the zero restriction.
The empty row adds at most one dimension and all nonreduced rows vanish.
Adding over \(a\) and including the excluded columns gives (3).

### Passing to an atom

For each column the formula [C2136 (5)](Yin_C_A2136_v1.md#restoring-the-inverse-equation) gives a free column \(Z(t)\) with
\[
  \operatorname{supp}Z(t)\subseteq S,\qquad
  \operatorname{supp}\big((I+tX_F)Z(t)\big)\subseteq P .
\]
Its isometric transport on \(S\) is \(D(t)R_G(t)e_\alpha\), with \(D(0)=1\) and \(D\) the finite determinant in that formula.
All these identities extend to complex \(t\) off the nonpositive real axis by analytic continuation.
Indeed both resolvents there are holomorphic by positivity of the Gram matrices.
The free coordinate vanishings and the equalities on the specified positions continue from the positive ray, and the transport on the closed subspace of columns supported on \(S\) is fixed.
There is no need to divide at any zero of \(D\).

When \(D(t)\ne0\), \(Z(t)/D(t)\) satisfies (5).
Thus the lifted column on \(S\) of \(R_G(t)e_\alpha\) has entry series of Hankel rank at most (3).
The same is true for any scalar multiple.
Along the nonnegative axis the conclusion at a zero of \(D\) follows by continuity from nearby parameters with nonzero determinant.
Indeed each Fourier coordinate has a limit by isometry, and the same bound on all finite matrix ranks passes to a pointwise limit by vanishing of minors.

For real \(\xi\), put \(z=\xi+\mathrm i\epsilon\) and \(t=-1/z\) with \(\epsilon>0\).
Take a sequence \(\epsilon\downarrow0\) avoiding the isolated zeros of the finitely many determinants at these \(t\).
Then
\[
        \frac{\mathrm i\epsilon}{z}\,R_G(-1/z)
                 =\mathrm i\epsilon(zI-X_G)^{-1}
                  \longrightarrow \mathbf1_{\{\xi\}}(X_G)
\]
strongly, since the functions on the spectrum are bounded by one and converge pointwise to the indicator of the singleton.
In particular the columns at the identity converge in square norm.
Their lifts converge on \(S\) by isometry since the projected support subspace is closed.
By the same minors argument their limiting entries have Hankel rank bounded by (3).
Only reduced words were used, and on the lifted support of each individual entry at most one such word projects to each group label.
Thus (1) holds with fiber bound one and (2) gives the claimed entries in \(D_G\).

Use \(\xi=0\) for the kernel projection of \(A_G\).
By [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), inverting \(X_G+\pi_{\ker A_G}\) and multiplying by \(A_G^*\) gives the relative inverse over \(D_G\).
Both support projections are obtained by multiplication.
This conclusion uses only the finite discrepancy hypothesis.
No arithmetic property of atoms or transfer of a rational formula through singular pivots is required.

## Current assessment

[Selected decision](#decision-reviewed-projection-series)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:02 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fiber and Hankel criteria, square integrable inverse (2), exponential tails, the spectral projection and resolvent realizations of size (3), and rationality in the original group. |
| argument | [Argument](#argument) | The finite row construction, geometric series in square norm, the suffix count at the tree cut, continuation of the lifted support and the limit at every real point. |
| dependency | [BR10 U001](../audits/literature/BR10/Yin_U001.md#br10-u001) | Proposition 5.1 and Corollary 5.4 on finite stable row spaces and linear representations, with the construction given here. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion and recovery of the relative inverse on affiliated columns. |
| dependency | [C2136](Yin_C_A2136_v1.md#decision-reviewed-finite-discrepancies) | Column construction (5) with fixed sites, fixed possible sources and analytic coefficient identities on the positive ray. |
| support | [L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-convergent-quotient-realizations-radial-limits-and-geodesic-sections) | Previous operator-norm and geodesic section comparisons. |
| support | [C406 v2](Yin_C_A0406_v2.md#statement) | Earlier crossed product result in the other direction of the quotient map. |

### Decision reviewed-projection-series

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:07 |
| status | proved |
| reason | I accept the transfer in square norm from a word series with bounded fibers and finite Hankel rank, and the application on the original group to every point projection. No hypothesis on the torsion of that group or the ranks of other matrices enters the proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The fiber and Hankel criteria, square integrable inverse (2), exponential tails, the spectral projection and resolvent realizations of size (3), and rationality in the original group. |
| argument | [Argument](#argument) | The finite row construction, geometric series in square norm, the suffix count at the tree cut, continuation of the lifted support and the limit at every real point. |
| dependency | [BR10 U001](../audits/literature/BR10/Yin_U001.md#br10-u001) | Proposition 5.1 and Corollary 5.4 on finite stable row spaces and linear representations, with the construction given here. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational Gram inversion and recovery of the relative inverse on affiliated columns. |
| dependency | [C2136](Yin_C_A2136_v1.md#decision-reviewed-finite-discrepancies) | Column construction (5) with fixed sites, fixed possible sources and analytic coefficient identities on the positive ray. |
| support | [L95](../ledger/Yin_L_A0095_v1.md#formal-noncommutative-rational-series-convergent-quotient-realizations-radial-limits-and-geodesic-sections) | Previous operator-norm and geodesic section comparisons. |
| support | [C406 v2](Yin_C_A0406_v2.md#statement) | Earlier crossed product result in the other direction of the quotient map. |
| review | [R2107](../audits/reviews/Yin_R_A2107_v1.md#finding) | Independent verification of the full inverse, word-series and projection arguments, including the column size bound and limits at spectral points. |
