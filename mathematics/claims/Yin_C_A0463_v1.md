---
author: Yin
---

# A determinant of two thirds on a finitely presented torsion-free group by HNN extensions

## Statement

Let \(H=\langle T\mid R\rangle\) be a finitely presented torsion-free group.
Suppose \(X,Y\in\mathbb Z[H]\) and a finite list \(s_1,\ldots,s_m\in H\setminus\{1\}\), with \(m\ge1\) and repetitions allowed, satisfy
\[
 Z=1+\sum_{i=1}^{m}s_i,\qquad XY\equiv1,\qquad XZ\equiv0
 \pmod{3\mathbb Z[H]}.                                                  \tag{1}
\]
Choose words for the \(s_i\) in the generators of \(H\).
The presentation
\[
 G=\left\langle T,t,z_1,\ldots,z_m\ \middle|\
 \begin{array}{l}
 R,\quad [t,x]=1\quad(x\in T\cup\{z_1,\ldots,z_m\}),\\
 [z_i,z_j]=1\quad(i<j),\qquad z_i s_i z_i^{-1}=t s_i\quad(1\le i\le m)
 \end{array}\right\rangle                                             \tag{2}
\]
defines a torsion-free group containing \(H\times\langle t\rangle\) with \(t\) of infinite order.
The [recursion](#the-recursion-modulo-three) and [matrix formula](#the-integral-matrix) below give
\[
 B\in M_2(\mathbb Z[G]),\qquad B^{-1}\in M_2(\ell^1(G)),\qquad
 \det_{\mathcal N(G)} B=\frac23.                                       \tag{3}
\]
Matrices act by left convolution.
We use the group trace \(\tau_G\) extended by the sum of the diagonal traces, so for an invertible operator \(V\) in \(M_k(\mathcal N(G))\) we write
\(\log\det_{\mathcal N(G)} V=(\operatorname{Tr}_k\otimes\tau_G)(\log |V|)\), with \(\operatorname{Tr}_k(I_k)=k\).

The [finite graph input](#obtaining-the-initial-data) of Mghirbi and Douglas in characteristic three supplies (1).
Subject to the external results specified there, a terminating search followed by this construction specifies a single example of (3).
The example violates the lower bound in the [original determinant question](../tasks/Yin_T_A0006_v1.md#original-question) with a finite logarithmic determinant.

## Argument

### The stable letters

Start with \(G_0=H\times\langle t\rangle\), where \(\langle t\rangle\cong\mathbb Z\).
Let \(G_i\) have just the first \(i\) stable letters and their relations in (2).
Killing \(t\) and the stable letters gives a retraction \(\pi:G_{i-1}\to H\).
The subgroup
\[
 K_i=\langle s_i,t,z_1,\ldots,z_{i-1}\rangle\le G_{i-1}
\]
maps onto \(\langle s_i\rangle\cong\mathbb Z\), since \(s_i\) is nontrivial in the torsion-free group \(H\).
Thus \(\pi(k)=s_i^{\chi_i(k)}\) defines a homomorphism \(\chi_i:K_i\to\mathbb Z\).
As \(t\) is central and \(\chi_i(t)=0\), the map \(k\mapsto t^{\chi_i(k)}k\) is an automorphism of \(K_i\), with inverse \(k\mapsto t^{-\chi_i(k)}k\).
The relations for \(z_i\) prescribe precisely this automorphism by conjugation on the displayed generators of \(K_i\), hence on all of \(K_i\).

Consequently \(G_i\) is an HNN extension of \(G_{i-1}\) and contains the latter by the [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=24) (Diekert and Weiß, arXiv v3, Proposition 3.3, Example 3.12 and Remark 3.13(ii), pp. 22–25).
To see why torsion cannot appear, take a reduced word with the fewest stable letters in its conjugacy class.
If it has positive stable-letter length, a Britton pinch across the junction of two copies would give a shorter conjugate by cyclic permutation and reduction.
All its positive powers therefore retain stable letters in reduced form.
Every element of finite order is consequently conjugate into \(G_{i-1}\).
Induction proves that \(G=G_m\) is torsion-free and that \(t\) still has infinite order.
Only the finitely many relations in (2) are needed.

### The recursion modulo three

Work in \(\mathbb Z[G]\) and take
\[
 (a_0,b_0,f_0,w_0)=(X,Y,1-YX,Z).
\]
At step \(i\), write \(a,b,f,w\) for the four entries at step \(i-1\) and set
\[
 a_i=a^2,\qquad b_i=b^2,\qquad
 f_i=z_i f-tfa,\qquad w_i=w z_i^{-1}+bw.                              \tag{4}
\]
Write \(D_i(u)=z_iuz_i^{-1}-tu\).
In \(\mathbb F_3[G]\), (1) gives \(a_0b_0=1\), \(a_0w_0=f_0b_0=0\) and \(f_0w_0=Z\).
If \(ab=1\) and \(aw=fb=0\) in that ring, then
\[
 \begin{aligned}
 a_i b_i&=a(ab)b=1,\\
 a_i w_i&=a(aw)z_i^{-1}+a(ab)w=0,\\
 f_i b_i&=z_i(fb)b-tf(ab)b=0,\\
 f_i w_i&=z_i f w z_i^{-1}+z_i(fb)w-tf(aw)z_i^{-1}-tf(ab)w
          =D_i(fw).
 \end{aligned}
\]
The endomorphisms \(D_i\) of the additive group commute because the \(z_i\) commute and \(t\) is central.
For each \(s_i\), the corresponding factor \(D_i\) kills it by (2).
Each factor acts on polynomials in \(t\) by multiplication by \(1-t\).
Hence
\[
 f_mw_m\equiv D_m\cdots D_1(Z)=(1-t)^m\pmod 3.
\]
Let \(n\) be the least power \(3^k\ge m\), with \(k\ge0\), and put
\[
 a=a_m,\quad b=b_m,\quad f=(1-t)^{n-m} f_m,\quad w=w_m,\quad h=1+2t^n.
\]
Since \((1-t)^n\equiv 1-t^n\pmod3\), we have
\[
 ab\equiv1,\qquad aw\equiv fb\equiv0,\qquad fw\equiv h\pmod3.           \tag{5}
\]

### The integral matrix

Define
\[
 d=\frac{ab-1}{3},\qquad e=\frac{aw}{3},\qquad j=\frac{fw-h}{3},
 \qquad
 B=\begin{pmatrix}3-bf&w-bj\\ a-df&e-dj\end{pmatrix}.                 \tag{6}
\]
All three divisions are exact in \(\mathbb Z[G]\) by (5).
Even when the input consists of words, one can produce word sums for these quotients.
Enumerate consequences of the finite relators proving equalities among the finitely many words in each expanded numerator.
Merge classes as equalities are found and stop as soon as every class has coefficient sum divisible by three.
This suffices for exact division, and the search terminates because all true equalities among those words have finite proofs.

For the determinant calculation consider
\[
 A=\begin{pmatrix}3&b&w\\ a&d&e\\ f&1&j\end{pmatrix}.
\]
Putting its rows in order \(3,1,2\) and columns in order \(2,1,3\) gives
\[
 \begin{pmatrix}1&f&j\\ b&3&w\\ d&a&e\end{pmatrix}.
\]
Eliminating the first column and first row with the unit pivot subtracts
\(\binom b d\begin{pmatrix}f&j\end{pmatrix}\) from the lower right block, giving \(\operatorname{diag}(1,B)\).
Eliminating instead at the original pivot \(3\) gives \(\operatorname{diag}(3,S)\), where
\[
 S=
 \begin{pmatrix}d&e\\1&j\end{pmatrix}
 -\frac13\binom a f\begin{pmatrix}b&w\end{pmatrix}
 =
 \begin{pmatrix}-1/3&0\\1-fb/3&-h/3\end{pmatrix}.
\]
These factorizations use permutation matrices and block shears, invertible over \(\ell^1(G)\).
The series
\[
 h^{-1}=\sum_{\nu=1}^\infty (-1)^{\nu-1}2^{-\nu}t^{-n\nu}
\]
converges absolutely, so \(S\), \(A\) and \(B\) are invertible over \(\ell^1(G)\).

Use [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) with the unnormalized matrix trace, which makes the determinant multiplicative on block direct sums.
Permutations are unitary and each shear is conjugate to its inverse by a diagonal sign, giving determinant one as in the [triangular factorization](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
Eliminating the lower left entry of \(S\) now gives
\[
 \det_{\mathcal N(G)}B=\det_{\mathcal N(G)}A
 =3\cdot\frac13\cdot\frac{\det_{\mathcal N(G)}h}{3}.
\]
Every nonzero power of \(t^n\) has trace zero, so its spectral law is Haar probability on the unit circle.
The mean of \(\log|1+2e^{i\theta}|\) is \(\log2\), since after factoring out \(2e^{i\theta}\) the real part of the uniformly convergent series for \(\log(1+e^{-i\theta}/2)\) has mean zero.
This proves (3) and agrees with the [omitted-zero convention](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) since \(B\) is invertible.

### Obtaining the initial data

We use Mghirbi and Douglas, [arXiv:2611.04599v1](../audits/literature/MD26/readme.md#yin), version 1.0.3.
The required finite data can be specified by checking a labelled graph, without deciding a word problem.
Take a finite immersed graph \(\Gamma=\Gamma_A\sqcup\Gamma_B\) over a finite signed alphabet with inverse letters, with a root \(r\) on the first side and \(o\) on the second.
Write \(A',B'\) for the vertex sets of their respective components.
Require the following.

* The graph with both roots is pattern-free in [Definitions 3.2–3.3 and (2), p. 10](../literature/pdf/MD26.pdf#page=10), for integers \(L\ge3\), \(d_*,\lambda_*,u\ge1\), using parameters \((1/u,d_*,\lambda_*)\) at scale \(L\).
* On \(A'\) a sign function \(\sigma\) changes sign at each edge, with \(\sigma(r)=1\).
  Writing \(S_x\) for the outgoing labels at \(x\), require for \(x,x'\in A'\) and \(y\in B'\)
  \[
     |S_x\cap S_{x'}|\equiv 1+\mathbf 1_{\{x=x'=r\}},\qquad
     |S_x\cap S_y|\equiv1\pmod3.                                       \tag{7}
  \]

For existence use their characteristic-three model in §7.
The two-colour matching and the unique exceptional type give the signs and (7) by [Lemma 7.2, p. 24](../literature/pdf/MD26.pdf#page=24) and [§7.5, p. 30](../literature/pdf/MD26.pdf#page=30).
To use integral search parameters in [Corollary 7.10](../literature/pdf/MD26.pdf#page=30), first round the diameter and size constants up to integers and choose \(1/u\) at most the positive tolerance in [Proposition 7.9(c), pp. 28–29](../literature/pdf/MD26.pdf#page=29).
Recompute the three bounds \(K_0,C,I\) of (2) in that paper with these fixed parameters.
Proposition 7.9(c) holds for every fixed such triple at its original tolerance, so it excludes the required pairings also at \(1/u\) with probability tending to one.
The girth, degree, diameter and size conditions hold simultaneously for some outcome by the same argument as Corollary 7.10.

Enumerate finite encodings of the graph, sign function and integer parameters in length-lexicographic order, using numbered vertices and inverse-letter pairs.
Take the first passing tuple in any fixed such encoding.
All tests are finite, including the integer size bound \(|V(\Gamma)|\le 2^{\lambda_* L}\) and the bounded path and interval tests with the computable algebraic constants in (2) of that paper.
The preceding existence argument proves termination.

Choose a spanning tree in each component and let \(T\) contain one generator per inverse-letter pair.
Let \(R\) consist of the labels of the fundamental cycles of the non-tree edges, as in [§3.1, p. 9](../literature/pdf/MD26.pdf#page=9).
For \(H=\langle T\mid R\rangle\), write \(g_x,h_y\) for labels of tree paths to \(x,y\) from their respective roots.
Closed path labels represent the identity in \(H\), so any path from the same root gives the same element.
[Theorem B, p. 5](../literature/pdf/MD26.pdf#page=5) gives a finite aspherical two-complex for \(H\) and protects the roots.
Thus \(H\) is torsion-free as in the proof of Theorem C, and \(h_y\ne1\) for \(y\ne o\).
The degree and girth conditions give \(|B'|\ge2\).
For the integer lifts of [Proposition 7.11, p. 30](../literature/pdf/MD26.pdf#page=30), take
\[
 X=\sum_{x\in A'}\sigma(x)g_x,\qquad Y=-\sum_{x\in A'}g_x^{-1},\qquad
 Z=\sum_{y\in B'} h_y^{-1}.
\]
List the \(h_y^{-1}\) for \(y\ne o\) in vertex order as \(s_1,\ldots,s_m\).

For completeness, the signed cancellation of [Lemma 6.1, p. 18](../literature/pdf/MD26.pdf#page=18) applies directly to the search conditions.
In the sum over pairs \(x,y\) and shared outgoing labels, a simultaneous step with the shared label and its reverse cancel because \(g_xh_y^{-1}\) is unchanged and \(\sigma(x)\) changes sign.
Thus \(\sum_{x,y}|S_x\cap S_y|\sigma(x)g_xh_y^{-1}=0\) in \(\mathbb Z[H]\).
The same pairing on \(A'\times A'\) gives the identity with \(g_{x'}\) in place of \(h_y\).
By (7) the two sums reduce respectively to \(XZ\) and \(-XY+1\) modulo three, proving (1).

## Sources and scope

This project deduction for Yin on 13 December 2026 answers the request for a separate construction at the single prime three.
It adapts the [central coordinate](Yin_C_A0434_v1.md#a-central-coordinate-and-an-absolutely-summable-inverse) and [unit pivot](Yin_C_A0434_v1.md#integral-elimination-to-two-rows) of C434.
Here commuting stable letters implement the cancellations using only finitely many relations, and (4) performs them recursively.
The deduction of (3) from (1) uses the displayed construction directly and requires no universal embedding.

We accept the cited geometric and probabilistic results of Mghirbi and Douglas at statement level for the existence and properties of the initial graph.
The tests, signed identities and application of the graph criteria are given above.
The source proof of those external results, its formalization and an actual run of the graph search lie outside this argument.
The [existing source inspection](../audits/literature/MD26/Yin_U001.md#published-package-executability) records the distinction between the finite type data and an instantiated matching.
The normal form and analytic inputs are used at their cited scope.

## Assessment history

### Decision fixed-prime

| Field | Value |
| --- | --- |
| date | 2026-12-13T12:55 |
| status | open |
| reason | The direct finite presentation, determinant calculation and graph input await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer from (1) to (2)–(3) and existence of input by a terminating finite-data search with the cited external theorems. |
| argument | [Argument](#argument) | HNN extensions, recursion (4), congruences (5), integral word sums and matrix (6), both eliminations, inverse, determinant and construction of (1) from (7). |
| dependency | [Mghirbi and Douglas](../literature/pdf/MD26.pdf#page=5) | ArXiv v1, Theorem B and §§3.1–3.2 for a finite aspherical presentation and protection of roots, pp. 5, 9–10. |
| dependency | [Characteristic three](../literature/pdf/MD26.pdf#page=28) | ArXiv v1, Lemmas 6.1 and 7.2, Proposition 7.9, Corollary 7.10 and Proposition 7.11, pp. 18, 24 and 28–30. Existence for fixed pattern bounds and the signed identities. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=24) | Diekert and Weiß, arXiv v3, Proposition 3.3, Example 3.12 and Remark 3.13(ii) for each base embedding and reduced words. |
| dependency | [Multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible operators with the group trace extended by the unnormalized matrix trace. |
| dependency | [Shears](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant one for triangular eliminations at both pivots. |
| dependency | [Trace convention](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Agreement on invertible operators with the original omitted-zero determinant. |
| support | [C434](Yin_C_A0434_v1.md#integral-elimination-to-two-rows) | Origin of the integral pivot and central lift, with the finite presentation and recurrence proved here. |

### Decision reviewed-fixed-prime

| Field | Value |
| --- | --- |
| date | 2026-12-13T13:03 |
| status | proved |
| reason | Independent review verified the finite presentation, word-sum construction, two pivots and determinant, including the terminating graph selection under the cited geometric and probabilistic theorems. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Transfer from (1) to (2)–(3) and existence of input by a terminating finite-data search with the cited external theorems. |
| argument | [Argument](#argument) | HNN extensions, recursion (4), congruences (5), integral word sums and matrix (6), both eliminations, inverse, determinant and construction of (1) from (7). |
| dependency | [Mghirbi and Douglas](../literature/pdf/MD26.pdf#page=5) | MD26, arXiv v1, Theorem B and §§3.1–3.2 for a finite aspherical presentation and protection of roots, pp. 5, 9–10. |
| dependency | [Characteristic three](../literature/pdf/MD26.pdf#page=28) | MD26, arXiv v1, Lemmas 6.1 and 7.2, Proposition 7.9, Corollary 7.10 and Proposition 7.11, pp. 18, 24 and 28–30. Existence for fixed pattern bounds and the signed identities. |
| dependency | [HNN normal form](../literature/pdf/DW13--arxiv-v3.pdf#page=24) | Diekert and Weiß, arXiv v3, Proposition 3.3, Example 3.12 and Remark 3.13(ii) for each base embedding and reduced words. |
| dependency | [Multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Invertible operators with the group trace extended by the unnormalized matrix trace. |
| dependency | [Shears](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Determinant one for triangular eliminations at both pivots. |
| dependency | [Trace convention](../audits/literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) | Agreement on invertible operators with the original omitted-zero determinant. |
| support | [C434](Yin_C_A0434_v1.md#integral-elimination-to-two-rows) | Origin of the integral pivot and central lift, with the finite presentation and recurrence proved here. |
| review | [Independent finding R405](../audits/reviews/Yin_R_A0405_v1.md#finding) | Whole statement and argument in the fixed candidate at bfdf98c. The source theorems were checked for applicability. The existence proof supplies a search prescription without a computed matching. |

## Current assessment

[Selected decision](#decision-reviewed-fixed-prime)
