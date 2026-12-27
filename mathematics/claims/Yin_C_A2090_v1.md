---
author: Yin
---

# Universal deletion of the local test is equivalent to complex strong Atiyah

A nonintegral rank anywhere on a torsion-free group forces a failure of complete deletion on a finitely generated torsion-free group.
This applies even when the original rank is rational or the original kernel projection belongs to the division closure.
The new obstruction is a rank whose negative modulo the integers is missing on the **same** group.
Allowing all complex coefficients for the proposed complement does not remove it.

A delegated strategy researcher for Yin obtained the implication on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
I checked the construction against [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions) and extended the exclusion to arbitrary fixed countable lists of target values and free factors.
The key is a family of central extensions of a single amenable quotient.
All word matrix ranks increase weakly with the parameter, and given the initial failure one integral word matrix has strictly increasing rank.

## Statement

Use the left regular representation of a countable discrete group \(J\), the group von Neumann algebra \(M_J\) with canonical trace \(\tau_J\), and the algebra \(U_J=L^0(M_J)\) of affiliated operators.
Let \(D_J,R_J\) be the actual division and star-regular closures of \(\mathbb CJ\) in \(U_J\).
Use the sum of the group traces on matrix diagonals for the rank of the range projection and the nullity \(\nu\).
Write
\[
   \mathcal S_J=\{[\operatorname{rk}_J A]:A\text{ a finite matrix over }\mathbb CJ\},
   \qquad [r]=r+\mathbb Z .
\]
Block sums give a monoid.
By [C1985, linear operations](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic), matrices over \(D_J\) have the same rank residues by Schur realization.
Thus \(D_J=R_J\) forces \(\mathcal S_J\) to be a group by taking kernel projections.

Here complex strong Atiyah means that every finite complex group-ring matrix has integer rank as in the [original question](../tasks/Yin_T_A0001_v1.md#contract).
For an arbitrary torsion-free discrete group this condition can be checked on its finitely generated subgroups, since a finite support generates one such subgroup and its regular representation repeats on the right cosets.
One has the following equivalence.
\[
 \boxed{
 \begin{aligned}
 &\text{Complex strong Atiyah for every torsion-free group}\\
 &\quad\Longleftrightarrow\quad
  D_J=R_J\text{ for every finitely generated torsion-free }J\\
 &\quad\Longleftrightarrow\quad
  \mathcal S_J\text{ is a group for every finitely generated torsion-free }J .
 \end{aligned}}                                                     \tag{1}
\]
All three assertions can also be restricted to amenable groups together.
The middle assertion is complete deletion for all affiliated inputs by [C131 v1](Yin_C_A0131_v1.md#statement).
This is a universal equivalence and allows the group to change.
The common truth value in (1) remains open.

The monoid \(\mathcal S_*\) obtained by pooling the ranks on **all** finitely generated torsion-free groups in [C2060 (4)](Yin_C_A2060_v1.md#statement) is already a group unconditionally.
Indeed [C248 v2 (1)](Yin_C_A0248_v2.md#statement) makes it either zero or the whole of \(\mathbb R/\mathbb Z\), since a matrix rank is its width minus its nullity.
Hence [C2060 (4)](Yin_C_A2060_v1.md#statement) also identifies (1) in the unrestricted torsion-free class with the assertion that the uniqueness test of C2060 on the given generator positions detects \(D_J\) for **every** finite marking of **every** finitely generated torsion-free \(J\).
The decisive requirement in (1) is that the opposite occur on the very same group as the rank.
The proof below addresses that requirement even if a fractional witness is available on a finitely presented group, removing the extra hypothesis in [C447 (1)](Yin_C_A0447_v1.md#statement) for the implication from deletion to integrality.

More precisely, take any finitely generated torsion-free \(H\), its restricted wreath product \(W=H\wr\mathbb Z\), and any finitely generated torsion-free overgroup \(P\) of \(W\), possibly \(W\) itself.
Use the two-generator locally indicable solvable groups \(L_{I_\xi}\) in (2) below and write \(\Gamma(\xi)=P\times L_{I_\xi}\) for \(0<\xi<1\).

* If a finite direct power of \(H\) has a nonintegral complex group-ring rank, there is one positive integral word matrix \(A\) whose rank \(r(\xi)\) on \(\Gamma(\xi)\) is strictly increasing as in (7).
  Outside a countable set of \(\xi\), it has no opposite as in (8).
  At each such parameter some entry of its kernel projection satisfies the unrestricted finite-rank equation of A0003 with both fractions, yet lies outside \(D_{\Gamma(\xi)}\).
* Under the same hypothesis, given any fixed countable set \(D\subset\mathbb R\), outside a countable exceptional set every sum \(m r(\xi)+\operatorname{rk}B\), with \(m\ge1\) integral and \(B\) any complex group-ring matrix on \(\Gamma(\xi)\), avoids \(D\).
  In particular for any prescribed countable list of finitely generated torsion-free groups \(K\), outside a countable exceptional set the opposite is missing even on every \(\Gamma(\xi)*K\).
* If all finite direct powers of \(H\) have integral ranks, \(D_{W\times L_I}\) is a division ring for every \(I\) in the construction.

## Argument

### A family of solvable factors

Fix a computable enumeration \((q_l)_{l\ge0}\) without repetitions of the rationals in \((0,1)\).
For \(0<\xi<1\) put \(I_\xi=\{l:q_l<\xi\}\).
For an arbitrary \(I\subseteq\mathbb N_0\) set
\[
 V=\mathbb Z^{(\mathbb Z)},\qquad
 C_I=\mathbb Z d\oplus\bigoplus_{l\in I}\mathbb Z d_l,\qquad
 f_I(v,w)=\sum_{j\in\mathbb Z}v_{j+1}w_j\,d+
          \sum_{l\in I}\sum_{j\in\mathbb Z}v_{j+l+2}w_j\,d_l .
\]
Use the group law
\[
                (v,c)(v',c')=(v+v',c+c'+f_I(v,v'))
\]
on \(N_I=V\times C_I\).
The sum is finite by finite support.
Bilinearity gives associativity, with the zero pair as identity and inverse \((-v,-c+f_I(v,v))\).
The subgroup \(C_I\) is central and the quotient by it is free abelian.
The bilateral shift of the array, fixing \(C_I\), is an automorphism since \(f_I\) is invariant under simultaneous shifts of its arguments.
Form \(L_I=N_I\rtimes\langle u\rangle\) with this shift \(e_j\mapsto e_{j+1}\) on the standard basis of \(V\).
Put \(y=(e_0,0)\) and \(Y=u^2 y u^{-2}\).
Using \([a,b]=aba^{-1}b^{-1}\), the commutator on two array elements \(v,w\) is the central element \(f_I(v,w)-f_I(w,v)\).
In multiplicative notation this gives
\[
 [u y u^{-1},y]=d,\qquad
 [u^l Y u^{-l},y]
   =
   \begin{cases}
     d_l,& l\in I,\\
     1,& l\notin I ,
   \end{cases}
 \qquad l\ge0 .                                                     \tag{2}
\]
Thus \(u,y\) generate \(L_I\).
The successive free abelian layers and the cyclic quotient give torsion-freeness and solvability.
For local indicability, project a nontrivial finitely generated subgroup first to the shift, then if necessary to the array quotient of \(N_I\), and finally use \(C_I\) if both images vanish.
The first nonzero image is free abelian of positive finite rank, so maps onto \(\mathbb Z\).
For \(I\subseteq J\), keeping \(d\) and forgetting just the \(d_l\) for \(l\in J\setminus I\) defines a homomorphism \(L_J\rightarrow L_I\) preserving the two generators.
The common quotient \(L_I/C_I\) is
\[
                 Q=V\rtimes\mathbb Z=\mathbb Z\wr\mathbb Z.
\]
Using one shared central generator as in [C248 v2 (3)–(4)](Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) would prevent these separate specializations.

### Comparing every word matrix

Fix any finitely generated discrete group \(P\).
Give \(\Gamma_I=P\times L_I\) the same formal marking for every \(I\).
For a finite matrix \(B\) of complex linear combinations of words let \(B_I\) be its evaluation.
We claim that
\[
                 I\subseteq J
       \quad\Longrightarrow\quad
           \operatorname{rk}_{\Gamma_I} B_I
              \le \operatorname{rk}_{\Gamma_J} B_J.                 \tag{3}
\]
The other factor \(P\) may be nonamenable.

Use \(H_I=P\times C_I\) and the quotient \(Q\) of \(\Gamma_I\) by \(H_I\).
Let \(S\) be a finite set in \(Q\) containing the identity and the images of the word labels.
On a nonempty finite set \(F\subset Q\) take the coset matrix \(B_{I,F}\) on inputs over \(F\), with outputs over \(SF\), using representatives with zero central coordinate and identity \(P\)-coordinate.
For a group label \(g\) sending \(v\) to \(w\) the corresponding block of its translation is \(\widetilde w^{-1}g\widetilde v\in H_I\), where the tildes denote the representatives.
The [coset trace calculation of C134](Yin_C_A0134_v1.md#finite-coset-matrices) gives
\[
 |F|\operatorname{rk}_{\Gamma_I} B_I
 \ \le\ \operatorname{rk}_{H_I} B_{I,F}
 \ \le\ |SF|\operatorname{rk}_{\Gamma_I} B_I.                        \tag{4}
\]
Indeed the kernel in the finite set of input cosets embeds in the global kernel and its projection is dominated on those cosets by the compression of the global kernel projection.
The compressed trace is \(|F|\nu_{\Gamma_I}(B_I)\), giving the first inequality by subtracting from the full input dimension.
For the second, the closed image lies in the global closed image and is supported on \(SF\).
Use the same trace bound on the output.
This part of the argument uses no regularity of \(D_{H_I}\).

Under \(H_J=H_I\times\big(\bigoplus_{l\in J\setminus I}\mathbb Z d_l\big)\) the matrix \(B_{J,F}\) gives \(B_{I,F}\) by setting the last coordinates equal to the identity.
This follows entry by entry because the quotient map preserves the representatives.
Only finitely many of the last coordinates occur.
By [the maximal torus rank in C12 v2](Yin_C_A0012_v2.md#statement) the rank on the direct product with that finite-rank lattice is at least the rank at the identity character.
Subgroup inclusions preserve ranks by the decomposition over right cosets.
Hence \(\operatorname{rk}_{H_J}B_{J,F}\ge\operatorname{rk}_{H_I}B_{I,F}\).
The group \(Q\) is solvable and amenable.
Taking \(|SF|/|F|\rightarrow1\) in (4) proves (3).

### A strictly increasing rank

Suppose \(H\) is finitely generated torsion-free and some direct power \(H^m\) has a nonintegral complex group-ring rank.
Write \(W=H\wr\mathbb Z\) for the restricted wreath product.
Here and below we may take \(P=W\) or any finitely generated torsion-free overgroup of \(W\).

Use [C248 v4 (8) and the block of lamps](Yin_C_A0248_v4.md#a-projection-in-a-block-of-lamps).
By [C96, part 2](Yin_C_A0096_v1.md#statement) some \(H^b\) has a nonintegral rank with rational coefficients.
There is a nonzero scalar \(x\) in the division closure of \(\mathbb Q[H^b]\) which is not an affiliated unit, since otherwise Gaussian elimination over that division ring would give integral ranks.
This division closure is closed under adjoints by induction on the inverse operations.
The bounded positive contraction
\[
      S_0=1-(1+x^*x)^{-1}
\]
has the same kernel by spectral calculus.
Put \(\delta=\nu(x)\) and \(\beta=1-\delta\), both strictly positive by the equality of the support traces and faithfulness.
Use a block of \(b\) lamp sites and the \(b\)-th power of the shift in \(W\) to embed \(H^b\wr\mathbb Z\).
The successive blocks are disjoint, and the height distinguishes the powers of the shift.

In this subgroup times \(L_I\) use the eight-coordinate matrix of [C248 v2 (5)–(6)](Yin_C_A0248_v2.md#a-finite-system-with-two-endpoint-conditions), with \(v=u,\ y'=Y,\ z=y\) there and \(S_0\) as weight.
We detail the change in its rank.
In the random representation of that calculation the weights \(s_j\) are independent with the spectral law of \(S_0\).
The block shift \(t\) acts by \((t\eta)_j=\eta_{j-1}\), and \(S_0\) acts at site \(j\) by multiplication by \(s_j\).
The coefficient group \(L_I\) acts by its regular representation on each site.
Independence is the product trace of separate blocks, and monomials with nonzero shift have trace zero.
This identifies the group trace on the indicated operators with the expected diagonal trace at the origin, including the kernel projections by bounded spectral calculus.

On the coordinates \(a_j=(A_{1j},B_{1j},A_{2j},B_{2j})^{\mathsf T}\), \(\lambda_j,\mu_j\) of sizes \(4,2,2\), impose
\[
 \begin{split}
   s_j(a_{j+1}-u a_j)&=0,\\
   (B_{1j}-Y A_{1j},B_{2j}-Y A_{2j})^{\mathsf T}-s_{j-1}\lambda_j&=0,\\
   (A_{2j}-y A_{1j},B_{2j}-y B_{1j})^{\mathsf T}-s_j\mu_j&=0 .
 \end{split}                                                       \tag{5}
\]
The first row block is \(S_0(t^{-1}-u)\) on four coordinates and the preceding weight in the second row block is \(t S_0 t^{-1}\).
Thus these are bounded coefficients over the division closure of the rational group ring, before the use of any information on the zeros of the weights.
Edges with \(s_j\ne0\) connect finite intervals almost surely since \(\delta>0\).
On an interval with \(l\) such edges, the first equations propagate by \(u\).
At its left endpoint the two entries of \(\lambda\) are free, and at its right endpoint the two entries of \(\mu\) are free.
Every other auxiliary entry is determined.
These statements include \(l=0\).
Transport to the right endpoint gives \(B_i=Y_l A_i\) for \(i=1,2\) with \(Y_l=u^l Y u^{-l}\).
The remaining conditions are \(A_2=y A_1\) and \((Y_l y-yY_l)A_1=0\).
For \(l\in I\) the latter coefficient is \((d_l-1)yY_l\), injective because \(d_l\) has infinite order.
For \(l\notin I\) it vanishes.
The block kernel therefore has dimension \(4+\mathbf1_{\{l\notin I\}}\) over \(L_I\).
The parametrization and coordinate inverse are bounded on each fixed finite block.
The probability of such an interval at a prescribed start is \(\delta^2\beta^l\) by independence at the two boundary edges and the \(l\) interior edges.
For each possible origin position translate the interval to the same start.
Stationarity then sums the diagonal contributions over positions into the full block dimension.
The nonnegative sum over lengths needs no uniform bound on the coordinate inverses.
The resulting nullity is
\[
            4\delta+\delta^2\sum_{l\notin I,\ l\ge0}\beta^l .         \tag{6}
\]
Only \(0<\delta<1\) is used here.
The bound \(\delta\le1/2\) for filling an interval of numerical values in C248 v2 is unnecessary.

The only inversions used in the coefficients of (5) are in the fixed lamp expression.
The [Schur realization of C248 v2 (7)](Yin_C_A0248_v2.md#integer-matrices-and-countable-simultaneous-choices) preserves (6) by adjoining a block invertible in affiliated matrices.
Its kernel columns have uniquely determined additional coordinates.
Clear rational denominators by a nonzero integer and take the adjoint square.
This gives a single positive integral word matrix \(A\) of fixed width \(n\) with
\[
       r(\xi)=\operatorname{rk}_{\Gamma_{I_\xi}} A_{I_\xi}
            =n-5\delta+\delta^2\sum_{l\in I_\xi}\beta^l .             \tag{7}
\]
Here the words for the lamps and shift are fixed in the marking of \(P\).
In particular, for \(\xi<\eta\) every index with \(\xi\le q_l<\eta\) adds the positive amount \(\delta^2\beta^l\), and there is at least one such index.

### Excluding all complex complements

Write \(\Gamma(\xi)=\Gamma_{I_\xi}\).
Fix a finite matrix template \(B(z)\) with independent complex variables for all coefficients of its finite word lists, an integer \(m\ge1\) and a real \(k\).
Set
\[
        Z_\xi=\{z:m r(\xi)+\operatorname{rk}_{\Gamma(\xi)}B_{I_\xi}(z)
                                                    \le k\}.
\]
Each set is Zariski closed by [C128](Yin_C_A0128_v1.md#statement).
For \(\xi<\eta\) we have \(Z_\eta\subseteq Z_\xi\) by (3) and (7).
If equality in the defining inequality occurs at \(\xi\), that point of \(Z_\xi\) is missing from \(Z_\eta\).
This strict inclusion holds regardless of how the coefficients might be chosen at \(\eta\).

Consequently the parameters with equality for the given template, multiplier and target contain no strictly increasing infinite sequence.
Indeed the ideals of polynomials vanishing on the corresponding sets would increase strictly at every step, in contradiction with [Noetherianity](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs).
Strictness of the ideals follows because the smaller set is algebraic and misses a point of the larger one.
The parameters with equality are countable.
Indeed each such parameter has a left neighborhood containing no other one, since otherwise one could choose an increasing sequence converging to it.
Choosing a rational in each such open interval on the left gives distinct rationals.
There are only countably many templates, positive integer multipliers and targets from \(D\), and every complex group-ring matrix at any one parameter is covered by these templates.
This proves the avoidance assertion simultaneously for all the indicated choices.
Taking \(D=\mathbb Z\) and \(m=1\) gives
\[
         [-r(\xi)]\notin\mathcal S_{\Gamma(\xi)}
                      \qquad\text{outside a countable set of }\xi.  \tag{8}
\]
In particular the projection onto the kernel of \(A_{I_\xi}\) has some entry in \(R_{\Gamma(\xi)}\setminus D_{\Gamma(\xi)}\), since otherwise its rank would supply the missing opposite.
Matrix regularity places all entries in the regular closure as in [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems).
Each such entry satisfies the original equation with both fractions by C131 v1.
More generally, for a prescribed countable list of \(K\) use the union of the sets of all integers minus a rank on \(K\), including \(\mathbb Z\).
These sets are countable by [C248 v2](Yin_C_A0248_v2.md#statement).
By [C1985 (4)](Yin_C_A1985_v1.md#matrices-on-the-whole-group) every rank in the free product agrees modulo the integers with the sum of ranks on the two factors, with the trivial factor case immediate.
Thus an opposite there would violate the avoidance assertion.

### The two universal implications

This proves the hard direction of (1) by starting with the finitely generated support subgroup of any failure and taking \(P=W\).
The restricted wreath product of a finitely generated torsion-free group by the integers is finitely generated by the shift and the original generators at one site, and is torsion-free by projection to the shift group and then inspection of the base.
The construction preserves amenability in the restricted assertion by finite products, directed unions and extensions.
Conversely, integrality implies that every nonzero scalar in \(D_J\) has rank one by Schur realization and hence is an affiliated unit.
Then \(D_J\) is a division ring, so it equals \(R_J\).

More precisely, if all powers of \(H\) have integral ranks, the base of \(W\) has integral ranks by finite support.
Apply [Jaikin-Zapirain and López-Álvarez, Proposition 6.5](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) first to the shift quotient and then to \(W\lhd W\times L_I\) with locally indicable quotient \(L_I\), as in [C248 v4](Yin_C_A0248_v4.md#the-integral-alternative-and-countability).
Thus \(D_{W\times L_I}\) is a division ring for every \(I\).
This converse concerns \(P=W\).

## Current assessment

[Selected decision](#decision-reviewed-universal-deletion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:32 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal equivalences (1), their simultaneous amenable restriction, the given-marking consequence in the unrestricted class, countable avoidance including (8) and the assertions for direct powers and fixed overgroups. |
| argument | [Argument](#argument) | Comparison (2)–(4) with common representatives and amenable quotient, the strictly varying integral rank (5)–(7), Noetherian exclusion for arbitrary changing complex coefficients, and passage to the two classes. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization for rank residues over the division closure, and the sum of the two monoids for a free product. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of the unrestricted equation for arbitrary affiliated inputs with membership in the regular closure. |
| dependency | [C2060](Yin_C_A2060_v1.md#decision-reviewed-original-generators) | The criterion (4) for all markings, and its relation to deletion with the pooled monoid. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Range and countability of nullities, the interval system and stationary block calculation, and the Schur realization over the rational group ring. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Coset trace calculation for (4), reproduced here without a rationality hypothesis. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Integrated Laurent rank is maximal among the torus fibers over an arbitrary finite tracial coefficient algebra. |
| dependency | [C248 v4](Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) | The lamp block in a power of the original group and the application of the locally indicable extension result. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 2 transfers nonintegrality to a rational matrix on some finite direct power. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels of rank at each fixed group, for commuting complex parameters. |
| dependency | [F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Only the stated Noetherianity input from Stacks 00FM for a polynomial algebra over a field. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Projections of finite systems have entries in the actual regular closure. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 for the shift and the locally indicable solvable quotient with torsion-free kernels. |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Comparison with the previous implication under the additional finite presentation hypothesis only. |

### Decision reviewed-universal-deletion

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:39 |
| status | proved |
| reason | I accept the universal equivalences and the stronger exclusions after R2057. The common quotient and independent central generators compare every fixed template. Strict gain on one template and the descending closed sets then exclude even complements with changing complex coefficients. The group may change and the common truth value remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Universal equivalences (1), their simultaneous amenable restriction, the given-marking consequence in the unrestricted class, countable avoidance including (8) and the assertions for direct powers and fixed overgroups. |
| argument | [Argument](#argument) | Comparison (2)–(4) with common representatives and amenable quotient, the strictly varying integral rank (5)–(7), Noetherian exclusion for arbitrary changing complex coefficients, and passage to the two classes. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur realization for rank residues over the division closure, and the sum of the two monoids for a free product. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Equivalence of the unrestricted equation for arbitrary affiliated inputs with membership in the regular closure. |
| dependency | [C2060](Yin_C_A2060_v1.md#decision-reviewed-original-generators) | The criterion (4) for all markings, and its relation to deletion with the pooled monoid. |
| dependency | [C248 v2](Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Range and countability of nullities, the interval system and stationary block calculation, and the Schur realization over the rational group ring. |
| dependency | [C134](Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Coset trace calculation for (4), reproduced here without a rationality hypothesis. |
| dependency | [C12 v2](Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Integrated Laurent rank is maximal among the torus fibers over an arbitrary finite tracial coefficient algebra. |
| dependency | [C248 v4](Yin_C_A0248_v4.md#decision-reviewed-fixed-nilpotent-kernel) | The lamp block in a power of the original group and the application of the locally indicable extension result. |
| dependency | [C96](Yin_C_A0096_v1.md#decision-alternating-coefficients) | Part 2 transfers nonintegrality to a rational matrix on some finite direct power. |
| dependency | [C128](Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels of rank at each fixed group, for commuting complex parameters. |
| dependency | [F91](Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Only the stated Noetherianity input from Stacks 00FM for a polynomial algebra over a field. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Projections of finite systems have entries in the actual regular closure. |
| dependency | [JZLA20 U001](../audits/literature/JZLA20/Yin_U001.md#atiyah-proof) | Proposition 6.5 for the shift and the locally indicable solvable quotient with torsion-free kernels. |
| support | [C447](Yin_C_A0447_v1.md#decision-reviewed-rank-jumps) | Comparison with the previous implication under the additional finite presentation hypothesis only. |
| review | [R2057](../audits/reviews/Yin_R_A2057_v1.md#finding) | Independent check of (1)–(8), countable avoidance, free products, the given markings, amenability, the two implications, the regular and division closures and the inputs including the finite-rank equation. |
