---
author: Yin
---
# Three homogeneous blocks over a normal subgroup

A leading cycle with infinite return in the quotient gives a lower bound with arbitrary invertible affiliated coefficients of integrable logarithm.
In the one possible cycle with trivial return the obstruction lies over the kernel and has the size of one coefficient block.
At identity return for the weighted blocks themselves, a binomial identity restores full rank and gives an exact formula.

I obtained the estimates on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) using [S49](../strategies/Yin_S_A0049.md#route).
They use [C1498](Yin_C_A1498_v1.md#statement) for the quotient and the [affiliated comparison of C1425](Yin_C_A1425_v1.md#levels-and-ordered-cosets) on the finite cover.

## Statement

Let \(\Gamma\) be a discrete group with normal subgroup \(K\) and torsion-free quotient \(Q\).
Assume \(Q=\langle x,y\rangle\) with \(1,x,y\) distinct and \(Q\) has infinite image under some homomorphism to the isometry group of the Euclidean plane.
Use \(U_J\) for the affiliated algebra of a group \(J\), \(\mathscr L_J\) for its [logarithmic ring](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), and \(\nu_J\) for kernel dimension.
Use left convolution and summed regular traces.
Ordinary logarithms \(\ell_J(D)=\operatorname{Tr}_J\log|D|\) on matrices over \(\mathscr L_J\) count a nonzero kernel as \(-\infty\).

A homogeneous block of degree \(q\in Q\) is \(a g\) with \(a\in M_n(U_K)\), \(g\in\Gamma\) mapping to \(q\) and group elements acting diagonally.
Take
\[
                       T=A+B+C
\]
with degrees \(1,x,y\), respectively.
Assume each coefficient is a unit of \(M_n(U_K)\).
For logarithmic conclusions assume they are units of \(M_n(\mathscr L_K)\).
We may right translate the labels as in C1498 by multiplying \(T\) on the right by a group unit and permuting the summands, retaining this notation for the new blocks and degrees.
Set \(X=A^{-1}B\) and \(Y=A^{-1}C\).

In the first outcome of C1498,
\[
               \nu_\Gamma(T)=0,\qquad
               \ell_\Gamma(T)\ge\min_{D=A,B,C}\ell_\Gamma(D).           \tag{1}
\]
In the second outcome \(xyx=y^2\) and
\[
                        W=Y X Y^{-2} X\in M_n(U_K).
\]
Then
\[
 \begin{split}
         6\nu_\Gamma(T)&\le\nu_K(I-W),\\
         6\ell_\Gamma(T)&\ge
             2\bigl(\ell_\Gamma(A)+\ell_\Gamma(B)+\ell_\Gamma(C)\bigr)
                          +\ell_K(I-W).                               \tag{2}
 \end{split}
\]
In the logarithmic assertion \(W\) is a unit of \(M_n(\mathscr L_K)\).
If \(W=I\), one has the stronger conclusions
\[
 \begin{split}
            \nu_\Gamma(T)&=0,\\
            \ell_\Gamma(T)
              &=\ell_\Gamma(A)+\ell_\Gamma(I+X)
                               +\tfrac12\ell_\Gamma(Y-I)
                \ \ge\ \max_{D=A,B,C}\ell_\Gamma(D).
 \end{split}                                                          \tag{3}
\]
The two terms added to \(\ell_\Gamma(A)\) are finite under the logarithmic hypotheses.
In particular no division-ring hypothesis on the kernel is needed for (1) or (3).

## Argument

### Induction and homogeneous binomials

Conjugation by a group element normalizes \(U_K\) and \(\mathscr L_K\), preserving the trace.
Thus the homogeneous units compose with the given degrees and their inverses have inverse degrees.
In degree one they are units over \(K\).
The trace of a bounded spectral function on a matrix over \(K\) is the same in \(\Gamma\), by restriction to cosets.

Use the subgroup \(H\) of index \(d\) in \(Q\) from C1498, and let \(J\) be its preimage in \(\Gamma\).
Choose representatives \(z_s\in\Gamma\) lifting those for the quotient, with \(z_1=1\) for the identity coset, adjusting the level constants for any change of representatives.
In the coordinates \(z_s h\), \(h\in J\), a homogeneous block \(D=a g\) of degree \(q\) induces the block
\[
                       z_{qs}^{-1}D z_s
              =(z_{qs}^{-1}a z_{qs})(z_{qs}^{-1}g z_s)                \tag{4}
\]
from column \(s\) to row \(qs\).
Here \(z_{qs}^{-1}a z_{qs}\) is over \(K\), and the last factor lies in \(J\).
Induction multiplies the spectral trace of \(|T|\) by \(d\).
Indeed the coordinate change is unitary and for bounded group operators the new trace sums the equal diagonal traces at the representatives.
The same coordinate change transports spectral projections of affiliated operators and the closed sums and products, proving the assertion and (4) also in that setting.
In particular a single block in (4) has the original logarithm by unitary invariance and trace restriction.

Pull the levels of C1498 back from \(H\) to \(J\), using the same levels on the \(n\) coordinates.
Comparisons are invariant under simultaneous right translation by \(J\).
All displacements in (4) obtained by left multiplying the last factor by elements of \(K\) give the same comparison at a given block.
Therefore [C1425 (5)](Yin_C_A1425_v1.md#levels-and-ordered-cosets) gives for the retained matrix \(D_0\)
\[
                 d\,\nu_\Gamma(T)\le\nu_J(D_0),\qquad
                 d\,\ell_\Gamma(T)\ge\ell_J(D_0).                     \tag{5}
\]
For the latter use the regularized comparison and subtract \(nd\log t\) before halving and taking \(t\to\infty\), with integrable upper bound from \(t=1\).

We will also use this comparison on a homogeneous unit \(L\) of infinite order degree \(q\).
For \(I+\alpha L\), \(|\alpha|=1\), work in the preimage of \(\langle q\rangle\) with the integral height of the degree.
Choosing either sign and setting the column height to the larger output height retains one block throughout.
Hence \(I+\alpha L\) is a unit of the affiliated algebra and, under the logarithmic hypotheses, of the logarithmic ring, with
\[
           \ell_\Gamma(I+\alpha L)\ge\max(0,\ell_\Gamma(L)).           \tag{6}
\]
It has the same singular law for all these \(\alpha\), by the character twist multiplying a basis vector of height \(j\) by \(\alpha^j\).
Restriction and the twist apply to the unbounded coefficients since their spectral resolutions and polar decompositions over \(K\) are preserved by the twist.
We use [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) for the logarithmic inverse criterion, ordinary multiplicativity and unit shears.

### Return products

On each cycle of the first outcome factor out a matched block permutation on the left.
Eliminating the identity pivots along the other matching as in [C1496 (2)](Yin_C_A1496_v1.md#evaluating-a-cycle) leaves \(I\) plus a signed product of the successive blocks and inverses.
This product is a homogeneous unit of nonidentity degree, by the return word and (4).
The representatives telescope to a conjugation at the starting vertex.
Since \(Q\) is torsion-free, (6) gives full rank and nonnegative logarithm for this last binomial.
The chosen permutation contributes one coefficient logarithm per column of types, as does each isolated matched edge.
This proves (1) by (5).

For the second outcome take the first permutation in [C1498 (1)](Yin_C_A1498_v1.md#statement).
It contributes each original coefficient logarithm twice.
After factoring it out there are two identity blocks and the four-column cycle.
Starting at zero, using representatives as in (4), the successive weights along the cycle before inserting the signs are
\[
             C^{-1}B,\qquad C^{-1}A,\qquad A^{-1}B,\qquad A^{-1}C
\]
up to cancellation of neighboring representatives.
The product in reverse order is \(Y X Y^{-2} X\).
Its degree is \(yx y^{-2}x=1\).
Thus the last pivot is \(I-W\) over \(K\), giving (2) by (5).
Only invertible row and column operations enter the kernel computation, including for blocks without integrable logarithms.

### Identity return

If \(W=I\) we have \(X Y X=Y^2\), so
\[
         (Y-I)(I+X+Y)=(I+X)(YX-I),\qquad (YX)^2=Y^3 .
\]
The degrees \(x,y,yx\) all have infinite order, using also \((yx)^2=y^3\).
Thus the three binomials are units by (6).
This proves full rank directly.
For the logarithms, factor \(I-(YX)^2=I-Y^3\) in each of the single variables.
The phase assertion of (6) gives
\[
                       2\ell_\Gamma(YX-I)=3\ell_\Gamma(Y-I).
\]
Using \(T=A(I+X+Y)\) gives the equality in (3).
Finally \(2\ell_\Gamma(X)=\ell_\Gamma(Y)\) by the relation.
Applying (6) to both summands beyond \(\ell_\Gamma(A)\) gives at least \(\ell_\Gamma(A)+2\max(0,\ell_\Gamma(X))\), exactly the stated maximum.

## Current assessment

[Selected decision](#decision-reviewed-homogeneous-blocks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T22:59 |
| status | open |
| reason | Induction, the return matrix and the exact formula await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and logarithmic bounds for three invertible homogeneous blocks, with one return matrix over the kernel and the identity return formula. |
| argument | [Argument](#argument) | Induce the affiliated blocks on the selected cover, use the level comparison and cyclic twists, and factor at identity return. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-initial) | Two possible level selections in the torsion-free quotient and the order-six relation. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank and regularized logarithm comparison (5) with affiliated coefficients. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Order of the cyclic pivot elimination, here with matrix blocks. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse criterion, multiplicativity and unit shears. |

### Decision reviewed-homogeneous-blocks

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:01 |
| status | proved |
| reason | I accept the proof. All coefficient displacements pass the same level test. Infinite degrees control the cycle binomials, and a phase twist gives the exact logarithm at identity return without a commutation assumption. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and logarithmic bounds for three invertible homogeneous blocks, with one return matrix over the kernel and the identity return formula. |
| argument | [Argument](#argument) | Induce the affiliated blocks on the selected cover, use the level comparison and cyclic twists, and factor at identity return. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Two possible level selections in the torsion-free quotient and the order-six relation. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Rank and regularized logarithm comparison (5) with affiliated coefficients. |
| dependency | [C1496](Yin_C_A1496_v1.md#decision-reviewed-finite-cover-assignments) | Order of the cyclic pivot elimination, here with matrix blocks. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse criterion, multiplicativity and unit shears. |
| review | [R1458](../audits/reviews/Yin_R_A1458_v1.md#finding) | Independent inspection of the full statement and argument, unbounded induction, the singular return estimate and the identity formula. |
