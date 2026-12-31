---
author: Yin
---

# Detecting an analytic zero divisor by a finite test in prime characteristic

For [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), [C2660](Yin_C_A2660_v1.md#statement) asks for a kernel still present when every fixed word ball is free of nontrivial torsion.
This test controls scalar kernels even when a normal subgroup has arbitrarily large finite subgroups.
The size entering the estimate is the least common multiple of the finite subgroup orders **after** division by that normal subgroup.

## Statement

### A finite witness over a field

Let \(Q\) be a countable elementary amenable group with no nontrivial finite normal subgroup and with finite least common multiple \(m\) of its finite subgroup orders.
Let \(k\) be any field.
For nonempty finite \(S\subset Q\) and a finite \(L\subset Q\) containing the identity put
\[
       B_L(S)=LS\setminus\{t:L^{-1}t\subseteq S\}.
\]
Suppose \(x,y\in kQ,\ y\ne0,\ xy=0\).
For restriction of coefficients to \(S\), write \(\pi_S\).
Then
\[
          \dim_k \pi_S(y kQ)\ge |S|/m .                               \tag{1}
\]
If \(\operatorname{supp}x\subseteq L\), then
\[
  \dim_k\{z\in k[S]:xz=0\}\ge |S|/m-|B_L(S)|,                        \tag{2}
\]
where \(k[S]\) denotes the span of \(S\).
In particular, when \(|B_L(S)|<|S|/m\), a nonzero right annihilator is detected on \(S\).

### Passing through a normal subgroup

Let \(E\lhd G\) be a locally finite \(p\)-group for a prime \(p\) in a countable discrete group, with \(\rho:G\to Q=G/E\) and \(Q\) as above.
Use left convolution and the usual group trace.
Let \(W\subset G\) be finite and mapped injectively by \(\rho\).
Use \(L\supseteq\rho(W)\cup\{1\}\) and \(S\) satisfying the strict boundary inequality above.

If some nonzero \(a\in\mathbb C[W]\) has nonzero kernel on \(\ell^2(G)\), there exist a field \(k\) of characteristic \(p\) and
\[
              0\ne x\in k[\rho(W)],\qquad 0\ne z\in k[S],
                               \qquad xz=0.                          \tag{3}
\]
Consequently the absence of (3) over every field of that characteristic gives injectivity for **all** nonzero complex scalars on \(W\), and hence invertibility in the affiliated algebra.
Only the multiplication table for the indicated finite sets is needed in (3).
The support of \(x\) may be a proper subset of \(\rho(\operatorname{supp}a)\).

## Argument

### Length of the right quotient

By [Kropholler, Linnell and Moody, Theorem 1.3](../literature/pdf/KLM88.pdf#page=2), the right quotient of \(kQ\) is \(A=M_m(D)\) over a division ring \(D\).
Here the absence of nontrivial finite normal subgroups is the condition \(\Delta^+(Q)=1\).
See [the statement and characteristic convention](../audits/literature/KLM88/Yin_U001.md#the-matrix-size-of-the-right-quotient).
Write regular for an element of \(kQ\) which is a non-zero-divisor on both sides.
The ring embeds in \(A\), the regular elements become units, and every element is a right fraction with regular denominator.

The right regular module of \(A\) has length \(m\), by decomposition into its \(m\) simple row ideals.
The sum \(\sum_{g\in Q}g y A\) is a nonzero right ideal invariant by left multiplication from \(kQ\).
Each regular left multiplier maps that sum injectively into itself, hence onto by finite length.
The sum is thus stable by the inverse multipliers as well and is a two-sided ideal of \(A\).
By simplicity it is \(A\).
We need only \(r\le m\) translates \(g_1,\ldots,g_r\), since while the partial sum is proper we can make a strict increase.

Write \(1=\sum_{j=1}^r g_j y a_j\) with \(a_j\in A\).
Take a common regular right denominator \(d\).
Indeed if several entries have been cleared by \(d_0\), write the next \(a_j d_0\) as \(u v^{-1}\) and replace \(d_0\) by \(d_0 v\).
Then
\[
                       d\,kQ\subseteq\sum_{j=1}^r g_j y kQ .           \tag{4}
\]
For every finite \(T\subset Q\), restriction of \(d\,kQ\) to \(T\) is onto \(k[T]\).
Otherwise a nonzero linear functional on \(k[T]\) would vanish on all restrictions of \(d g\), \(g\in Q\).
Write the functional as the coefficient of the identity after left multiplication by a fixed nonzero \(u\) supported on \(T^{-1}\).
Every coefficient of \(u d\) would vanish, contradicting regularity.

### From many translates to the chosen finite set

Put \(V=y kQ\) and \(r(T)=\dim_k \pi_T V\).
By (4),
\[
                       |T|\le\sum_{j=1}^r r(g_j^{-1}T).
\]
Choose a left Følner sequence \(T\) in \(Q\), using amenability.
The difference of restriction dimensions for two sets is at most the size of their symmetric difference.
Thus \(r(T)\ge |T|/m-o(|T|)\) along this sequence.

For any finite nonempty \(S\) we have
\[
                         |S| r(T)\le |S^{-1}T| r(S).                 \tag{5}
\]
Indeed select \(r(T)\) linearly independent coordinate functionals on \(V\) at positions in \(T\).
In \(S h\) at most \(r(S)\) of the selected positions occur by right invariance of \(V\).
As \(h\) ranges over \(S^{-1}T\) each selected position is covered \(|S|\) times.
This proves (5).
Divide by \(|T|\) and take the Følner limit to obtain (1).

For any \(v\in V\), the restriction to \(S\) extended by zero still solves the equations of \(xv=0\) at \(t\) with \(L^{-1}t\subseteq S\).
Its image is supported in \(LS\), so at most \(|B_L(S)|\) additional scalar equations are needed.
This proves (2).

### Reduction of the coefficients

The locally finite kernel is elementary amenable, hence \(G\) is amenable.
If \(a\) has positive kernel dimension, [C1 v2 (3)](Yin_C_A0001_v2.md#rational-kernel-localization) gives \(0\ne v\in\mathbb CG\) with \(a v=0\).
A nonzero kernel has positive dimension by faithfulness.

For clarity we give a coefficient reduction for arbitrary complex coefficients.
Choose by Zorn's lemma a maximal subring \(\mathcal O\subseteq\mathbb C\) containing \(\mathbb Z\) in which \(p\) is not a unit.
Unions of chains retain the property.
Localization at a maximal ideal containing \(p\) cannot enlarge this ring by maximality, so it is local with residue field \(k\) of characteristic \(p\).
For any \(z\notin\mathcal O\) we have
\[
                     1=p\sum_{j=0}^n a_j z^j,\qquad a_j\in\mathcal O .
\]
As \(1-pa_0\) is a unit, multiplication by \(z^{-n}\) gives a monic equation for \(z^{-1}\) after division by this unit.
Then \(\mathcal O[z^{-1}]\) is a finite module and \(p\) is still a nonunit there.
Indeed if its generators were combinations of themselves with coefficients in \(p\mathcal O\), the determinant of the identity minus the coefficient matrix would be a unit annihilating the module.
Thus \(z^{-1}\in\mathcal O\).
For each finite nonzero list of coefficients, successive comparisons of two ratios now choose a nonzero member dividing every member in the sense that all quotients belong to \(\mathcal O\).
Rescale \(a,v\) separately by their respective choices and reduce to obtain \(\bar a,\bar v\in kG\), both nonzero, with \(\bar a\bar v=0\).
The image \(x\) of \(\bar a\) in \(kQ\) is nonzero since the support lies in \(W\).

### Preserving a nonzero annihilator

The image of \(\bar v\) in \(kQ\) could vanish.
Choose representatives \(r_s\in G\) for \(s\in Q\) and write \(\bar v=\sum_s r_s v_s\) with \(v_s\in kE\).
For \(g\) in the support of \(\bar a\) and \(s\) with \(v_s\ne0\), write
\[
                  g r_s=r_{\rho(g)s}\,c(g,s),\qquad c(g,s)\in E .
\]
Take the finite subgroup \(P\le E\) generated by these \(c(g,s)\) and the supports of the \(v_s\).
It is a finite \(p\)-group.
The augmentation ideal \(I\) of \(kP\) is nilpotent.
Indeed in a nontrivial finite \(p\)-group the conjugacy class count leaves center of order divisible by \(p\).
Take a central element \(u\) of order \(p\) by powering a nonidentity central element.
The kernel on passing to \(P/\langle u\rangle\) is generated by \(u-1\), by summing coefficients on its cosets.
Induction puts a power of \(I\) in this ideal, whose \(p\)-th power is zero.

Take \(j\ge0\) largest with every \(v_s\in I^j\), using \(I^0=kP\).
Modulo \(I^{j+1}\) one has \(c(g,s)v_s=v_s\).
Choose a linear functional \(\lambda\) on \(I^j/I^{j+1}\) nonzero on at least one of the classes.
In each coset equation for \(\bar a\bar v=0\), apply this functional to the coefficient in \(kP\) after removing the representative on the left.
The result is
\[
                 x y=0,\qquad
                 y=\sum_s\lambda(v_s+I^{j+1})s\ne0 .
\]
No invariance of \(P\) under \(G\) is used.
Applying (2) to this \(x,y\) gives (3).
For a square injective convolution operator, polar decomposition gives dense range in the finite algebra, so the final assertion on the affiliated inverse follows.

## Current assessment

[Selected decision](#decision-reviewed-modular-witness)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:49 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower bound for all finite restrictions of a generated right ideal, finite localization with an explicit boundary error, and a characteristic p test for analytic injectivity over a locally finite extension. |
| argument | [Argument](#argument) | Length in a simple Artinian right quotient, right translations of independent coordinates, finite support localization, a local coefficient reduction and a finite augmentation filtration. |
| dependency | [KLM88, Theorem 1.3](../audits/literature/KLM88/Yin_U001.md#the-matrix-size-of-the-right-quotient) | Precise size of the simple Artinian right quotient, in arbitrary field characteristic, and the convention on regular denominators. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Finite-support kernel localization on amenable groups. |
| support | [C2660](Yin_C_A2660_v1.md#decision-reviewed-disappearing-kernel) | Question about a disappearing kernel motivating this test. |

### Decision reviewed-modular-witness

| Field | Value |
| --- | --- |
| date | 2026-12-31T03:53 |
| status | proved |
| reason | R2646 verifies finite restriction on every set, the right quotient size, reduction over an arbitrary coefficient list and the surviving augmentation layer. For countable groups the finite-support step of C1 v2 applies on the finitely generated support subgroup by right cosets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A lower bound for all finite restrictions of a generated right ideal, finite localization with an explicit boundary error, and a characteristic p test for analytic injectivity over a locally finite extension. |
| argument | [Argument](#argument) | Length in a simple Artinian right quotient, right translations of independent coordinates, finite support localization, a local coefficient reduction and a finite augmentation filtration. |
| dependency | [KLM88, Theorem 1.3](../audits/literature/KLM88/Yin_U001.md#the-matrix-size-of-the-right-quotient) | Precise size of the simple Artinian right quotient, in arbitrary field characteristic, and the convention on regular denominators. |
| dependency | [C1 v2](Yin_C_A0001_v2.md#decision-reviewed-complete-localization) | Finite-support kernel localization on amenable groups. |
| support | [C2660](Yin_C_A2660_v1.md#decision-reviewed-disappearing-kernel) | Question about a disappearing kernel motivating this test. |
| review | [R2646](../audits/reviews/Yin_R_A2646_v1.md#finding) | Independent full review, including the stated scope of KLM88 Theorem 1.3 and a direct check of the finite-support step. |
