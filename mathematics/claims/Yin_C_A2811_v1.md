---
author: Yin
---

# How many long row relations an arithmetic transfer needs

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), the common output difference gives a full inverse identity after dividing suitable combinations of rows.
We measure the support required in those combinations when the ratio of logarithmic depth to occupied positions is large.
The test still applies when the projected inverse in [C2804](Yin_C_A2804_v1.md#a-matrix-factor-and-the-commensurator) loses rank.

## Statement

Take a torsion-free discrete group \(G\), \(1\ne z\in G\), and matrices as in [C2809 (1)](Yin_C_A2809_v1.md#statement),
\[
                  Y A=(1-z)I_k,\qquad
                  Y\in M_k(\mathbb ZG),\quad A\in M_k(\mathbb QG),
                  \qquad\|Y\|_{\ell^1}\le B.
\]
Use any subgroup \(H\), \(M\ge1\) pairs in the input, columns \(W_j\) with private coordinates \(d_j\), and the section bound \(L\) of [C2810](Yin_C_A2810_v1.md#statement).
In particular at most \(L\) group labels in any one column at one pair can belong to a left coset of an infinite cyclic subgroup.
Use the summed coefficient norm and assume
\[
                            \|Y W_j\|_{\ell^1}\le e^{-a}\qquad(j\in J)
\]
for a common \(a>0\).

For every choice of representatives and admissible \(p\) in [C2809 (5) and (6)](Yin_C_A2809_v1.md#testing-private-coordinates), use \(\mathcal S=\mathcal R_{p,s}\) for \(s\ge1\).
Thus the quotient used in (6) kills all relations on \(Z_p\backslash G\) spanned by relations supported on at most \(s\) pairs of a coordinate and a right coset.
Write \(r_s\) for the rational rank of the resulting list \((\gamma_j)_{j\in J}\).
Then
\[
 \boxed{\quad a(|J|-r_s)
      \le C_B M s\big(\log(2+s L)+
                     \min\{\log(2+M),s\log(2+s)\}\big).\quad}            \tag{1}
\]
If the whole relation space is spanned by those short relations, \(r_s=0\).
The same bound with \(r_s=0\) holds whenever \(Y\) together with the rows obtained by the divisions in C2810 (1) with this \(s\) generates the identity rows over \(\mathbb QG\).
Generation means taking finite sums with coefficients on the left.

### Transfer of the equal weights

Use the equations in [C2808](Yin_C_A2808_v1.md#consequences-for-a-common-output) with \(z=\zeta\), all rows used and the row normalization there, requiring total coefficient sum at most \(B\).
Use \(H\) the data group and \(D\) the maximum of the internal word lengths at the \(M\) sites in its edge and central generators.
At sufficiently large stages (1) holds with
\[
                        a=(\log 2)P/2,\qquad L=C(1+D)^2.                 \tag{2}
\]
In particular, for fixed \(B,s\) and internal labels taken from arbitrary scalar combinations of the actual simultaneous gate values, \(P(|J|-r_s)\le C_{B,s}M\).
All assertions allow the other entries of the columns to overlap outside the private positions, subject to the stated label and site conditions.

Let \(B\) be fixed and \(M,D\) polynomially bounded in \(P\).
For \(J\ne\varnothing\) suppose
\[
                        P |J|/M\ge c P^\eta,\qquad c,\eta>0              \tag{3}
\]
along an unbounded sequence.
Then for every \(s=o(P^\eta/\log P)\) one has \(r_s/|J|\to1\), uniformly in the choices of admissible powers and representatives.
Even \(r_s\le(1-\delta)|J|\) for a fixed \(\delta>0\) requires \(s\ge c'P^\eta/\log P\) eventually, with \(c'>0\) allowed to depend on the fixed parameters and polynomial bounds.
In particular the shortest support allowance sufficient to generate the identity rows as above satisfies the same lower bound.
This tests **both** the number of independent obstructions and the support needed to eliminate them.
No estimate on the total spectral mass outside the trial space is asserted.

## Argument

Take the kernel \(\mathcal K_s\) of C2810 on the input sites with the permutation action on \(G/H\).
For a relation in \(\mathcal R_p\) with at most \(s\) terms, choose a lift \(T\) taking one representative per term.
By [C2809 (2)](Yin_C_A2809_v1.md#divided-relations), \(T Y=(1-z^p)V_T\) with \(V_T\) finite.
Thus \(V_T\) is among the tests of C2810.
Every vector of \(\mathcal K_s\) is killed by these rows and by \(Y\), hence belongs to \(\mathcal K_p(\mathcal R_{p,s})\) by linearity and independence of the lifts.
By C2809 (7) the rank \(q_s\) of its projection on the private coordinates is at most \(r_s\).
Use [C2810 (2)](Yin_C_A2810_v1.md#statement), in which the sum after discarding \(q_s\) terms is at least \(a(|J|-q_s)\).
This proves (1).
If the relation space is spanned, each \(\gamma_j\) is zero.
If the identity rows are generated, \(\mathcal K_s=0\) directly by the left action of the group algebra, so no coordinates need be discarded.

For the transfer the normalization in C2804 gives \(Y A=(1-z)I_k\) without the factor assumption.
The [section count and prime product](Yin_C_A2808_v1.md#counting-the-sections) give (2).
Indeed \(g^{-1}\langle h\rangle x\) is a left coset of \(x^{-1}\langle h\rangle x\), and [C2806 (2)](Yin_C_A2806_v1.md#statement) bounds the count in each such section using \(D\).
The residual norm \(2D_0/Q\) is at most \(2^{-P/2}\) eventually.
For the gate values the internal length can be taken to be two, so the second choice in the minimum gives the bound for fixed \(s\).

Finally \(M\ge |J|\) implies \(\eta\le1\) in (3).
For \(s\le P\), (1) with the first choice in the minimum gives
\[
             1-\frac{r_s}{|J|}\le C\,\frac{s\log P}{P^\eta}.
\]
The same argument bounds one by the right side when the identity rows are generated.
These inequalities give the asserted asymptotics, since \(s>P\) already exceeds the required lower bound at large stages.
An allowance sufficient for the identity exists by C2809 (3), taking lifts of its finite list of projected rows.

## Current assessment

[Selected decision](#decision-reviewed-long-relations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:36 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projected long relations, size of the tests generating the identity, and comparison at all scales with the prescribed weights. |
| argument | [Argument](#argument) | Kernel inclusions, private-coordinate rank, arithmetic section bounds and the two choices of logarithmic estimate. |
| dependency | [C2809](Yin_C_A2809_v1.md#decision-reviewed-cyclic-relations) | Lifts of relations, the identity for admissible p and the coordinate bound (7). |
| dependency | [C2810](Yin_C_A2810_v1.md#decision-reviewed-short-combinations) | All tests of bounded support and inequality (2). |
| dependency | [C2808](Yin_C_A2808_v1.md#decision-reviewed-internal-labels) | Length of the gate values and the trial residual norm. |
| dependency | [C2806](Yin_C_A2806_v1.md#decision-reviewed-uniform-powers) | Counting infinite cyclic sections in the data group. |
| dependency | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Normalization of the transfer when every row is used. |

### Decision reviewed-long-relations

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:39 |
| status | proved |
| reason | I accept the proof. A short relation has a short lift at every admissible power. The projection comparison leaves precisely the stated lower bound on the number of terms retained. Generation of the identity is a separate sufficient condition, which requires no vanishing of the relation quotient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Projected long relations, size of the tests generating the identity, and comparison at all scales with the prescribed weights. |
| argument | [Argument](#argument) | Kernel inclusions, private-coordinate rank, arithmetic section bounds and the two choices of logarithmic estimate. |
| dependency | [C2809](Yin_C_A2809_v1.md#decision-reviewed-cyclic-relations) | Lifts of relations, the identity for admissible p and the coordinate bound (7). |
| dependency | [C2810](Yin_C_A2810_v1.md#decision-reviewed-short-combinations) | All tests of bounded support and inequality (2). |
| dependency | [C2808](Yin_C_A2808_v1.md#decision-reviewed-internal-labels) | Length of the gate values and the trial residual norm. |
| dependency | [C2806](Yin_C_A2806_v1.md#decision-reviewed-uniform-powers) | Counting infinite cyclic sections in the data group. |
| dependency | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Normalization of the transfer when every row is used. |
| review | [R2800](../audits/reviews/Yin_R_A2800_v1.md#finding) | Independent review of the inequalities, common output normalization, asymptotics and quantifiers. |
