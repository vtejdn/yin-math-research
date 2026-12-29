---
author: Yin
---

# Transfer matrices and the loss from completing a block of rows

## Finding

At 2026-12-29T21:18 UTC an isolated agent for Yin reviewed the entire [initial proposal](../../claims/Yin_C_A2459_v1.md#decision-initial) in C2459 v1.
The reviewer took no part in development and received the fixed proposal and its cited inputs without development dialogue, author defenses or prior reviews of the proposal.
The rank formula and maximality, denominator assertions, comparisons (5) and (6), and lower bound in (3) pass.
The argument for the upper bound in (3) has a false intermediate inequality.
This leaves the proof of that bound and the sufficiency direction of the resulting cut tests incomplete in this version.

### Failed implication

In [the passage from partial to full blocks](../../claims/Yin_C_A2459_v1.md#passing-the-logarithmic-tests-through-the-cuts), the upper count estimate after (12) is valid.
Duplicating existing rows costs a bounded operator norm, and adjoining the missing coordinate rows costs at most their number in rank.
But the next claim \(D_I(u)\le D_{I'}(u+\log c_0)\) is false.
At threshold \(e^{-v}\) the count on the right of the count estimate uses \(e^{-(v+\log c_0)}\).
Thus the shift is in the argument of the partial selection's integrand.

Take the trivial group, one relay, \(m_1=2\), \(n_1=d_1=a=b=1\), \(A=D=0\), \(B=[1\ 0]\) and \(C=[4/5]\).
Both cuts have rank one.
For \(I=\{1\}\) the stack on columns \(x,y_1,y_2\) has the coordinate row of \(y_1\) twice and the row \((-4/5,0,0)\) once.
Its positive singular values are \(\sqrt2,4/5\).
For \(I'=\{1,2\}\) the second copy of the last row and the coordinate row of \(y_2\) give positive singular values \(\sqrt2,4\sqrt2/5,1\).
Formula (11) therefore gives
\[
 D_I(1)=\log(5/4)>0,\qquad D_{I'}(1+\log c_0)=0\quad(c_0\ge1).
\]
This example refutes the indicated step only.
The upper estimate from C2449 sums losses along chains containing partial selections, so their control with uniform additive error still needs justification.
The example does not refute (3).

### Checks of the remaining argument

The finite list of Fourier supports lies in a countable subgroup, and coset decomposition preserves the trace in the corresponding wreath inclusion.
The free abelian lamp kernel and the extra cyclic factor preserve torsion-freeness.
After factoring out \(J\), the mixed derivative from C468 is a trace of a positive square by cyclicity.
The regularized circle means decrease from a common upper bound and count any kernel in the limiting logarithm.
The common character twist fixes the coefficients and \(HH^*\), hence gives the same distribution for every auxiliary phase for either choice.
The squared modulus difference \((1-s^2)^2\) proves contractivity off the null circle point, and the scalar circle mean gives \(2\log^+s\) for the corresponding factor of \(E\).
Integrating yields (7) and the squared entry bound for \(\beta\).
Unit triangular shears have zero logarithm in the acyclic case.

In (8), \(WK^{-1}L_h=[0\ h^{-1/2}I_M]\) and the log determinant of \(K^{-1}L_h\) is \(-\mathcal P(Q)-(M/2)\log h\).
The triangular inverse has finite positive logarithm by the hypothesis on \(Q\).
The bottom identity in \(S_h\) and the bound on \(K\) give the lower bound \(\min(1,\min(1,\epsilon)/\|K\|^2)\) for \(h\ge1\) in positive dimension.
The singular function bound by that of \((K^{-1})^*JK^{-1}\) plus one dominates the positive logarithm integrably.
Convergence in measure therefore suffices for the first limit, and the first block between the identity and its value at \(\epsilon=1\) gives the second.

Each phase row \(Z\) has length \(1+n_i\), satisfies \(\mathbb E Z^*Z=I\) and has logarithmic cost at most \(48+1\) by C2452 and C2449.
The repeated input stacks contribute exactly \(a_iL_i^*L_i\) before the factor \(h\) in (9).
Removing a row weight differentiates the trace logarithm by the trace of a positive contraction of rank at most one.
For the remaining comparison the positive part of \(U^*U-I\) retains precisely the excess over one of \(UU^*\), and compression by \(Z\) cannot increase its singular values.
The trace of each block of \(UU^*-I\) is at most \(\operatorname{Tr}S_i/a_i=d_i^2\), giving the stated Jensen allowance after division by two.
The second comparison uses \(E(Y_0-VL)\) with both internal blocks multiplied by \(E\), adding exactly \(\beta\) in (8).
Both comparisons precede the limits and require no uniform inverse norm.
The numerical allowances follow from \(\log(1+t)\le t\) and \(n_i\le\lceil\sqrt{n_i}\rceil^2\le4n_i\).

The scalar difference between the two regularizations has total variation \(\log2\).
The rank perturbation from \(A\) thus costs at most \(M\log2\) per transfer.
The threshold infimum gives the prefix integral also at ties, with the empty prefix obtained at negative infinity and the full or longer prefix at positive infinity.
Finite \(L_+\) and monotone truncation of the negative part allow infinite loss at the endpoint.
Comparison in both directions for \(H,V\) forces equal ranks by testing strictly between any two unequal ranks.

In (10) completing each selected block adds at most one rank per new coordinate.
Eliminating the coordinates gives the announced direct sum with the cut and proves the rank formula.
Factorization of the retained equations for arbitrary \(X\) gives maximality with affiliated invertibility alone.
For full selections the bounded row operations and their bounded inverses preserve each log singular value up to uniform error, and the extra units at one give exactly the prefix loss of the cut after elimination.
This verifies (12) and supplies the lower bound from C2449 without the disputed step.
For integral coefficients and \(d_i=1\), (4) has integral entries, and zero padding leaves the positive singular values unchanged.

The two shears for (4) have the indicated signs.
Their restrictions to the support spaces and the corresponding inverse restrictions have uniformly bounded positive logarithms by compression.
C2452 (6) thus bounds the change in \(J_u\) independently of \(u\), including when the transfer has infinite negative logarithm.
The denominator contributes bounded loss by its bounded norm and nonnegative logarithm.
With equal transfer ranks, (5) at \(X=V\) and the scalar regularization error likewise compare both transfer losses uniformly.
Monotone convergence and the positive lower cutoff for a prefix strictly shorter than the rank justify the stated endpoint deductions conditional on the missing upper estimate.

### Source scope

The declared project inputs were checked at the interfaces used here.
The HS07 unit supplies the logarithmic ring and multiplicativity for finite tracial corners with the trace scaled back to its original mass.
The recorded PS13b inspection supports the commuting finite-dimensional comparison only.
I found no missing source input at these interfaces.
This review did not re-audit the source papers, the complete proofs of the input Claims or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2459_v1.md#statement) | All hypotheses, ranks, finiteness tests, comparison inequalities and endpoints. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2459_v1.md#argument) | Whole proof, with a failed implication after (12) affecting the upper cut bound. |
| [Finding](#finding) | [C2449](../../claims/Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Phase rows, wreath realization, variational and chain estimates, and rank. |
| [Finding](#finding) | [C2452](../../claims/Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Absolute row cost and logarithmic estimates (6)–(8) on supports. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#a-local-logarithmic-comparison) | Mixed derivative for the regularized circle mean. |
| [Finding](#finding) | [C2423](../../claims/Yin_C_A2423_v1.md#singular-counts) | Count inequalities, rank perturbation and convergence in measure. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated operations and coset inclusions. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Propositions 2.5 and 2.6 for the logarithmic ring and multiplicativity. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Corner traces and triangular elimination under explicit logarithmic bounds. |
| [Finding](#finding) | [PS13b](../literature/PS13b/readme.md#yin) | Theorems 1 and 2 as a finite network precedent only. |
