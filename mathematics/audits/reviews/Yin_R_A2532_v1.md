---
author: Yin
---
# Removing identity summands and testing the remainder by positive definite functions

## Finding

At 2026-12-30T13:53 UTC I independently checked the full statement and argument of Yin_C_A2553_v1 as an isolated agent who took no part in developing the proof.
I received the fixed mathematical sections, the two cited mathematical inputs and the original Task contract for comparison.
I consulted no earlier review, development discussion or defense of the argument.
I find (1)–(4) and the associated extension and rank assertions valid for every allowed finite sequence, including the empty sequence.
For each resulting form the same choices work for all the tests in (4).

**Removal of identity summands.**
Passage to an overgroup repeats the original operator on the right cosets with the original trace at the identity.
Pulling a row back through a congruence by \(V\) replaces it by the integral row obtained by right multiplication by \(V^{-1}\).
This works for every invertible integral change with integral inverse, without needing preservation of its logarithmic determinant.
The final strict inequality tested at an added coordinate bounds the sum of squares of all coefficients there by a number strictly below one.
Thus all those columns vanish, and the remaining stack satisfies \(\|S\|_{\ell^1}\le\mathrm t(S^*S)\le\mathrm t X\).

I checked the primitive restriction estimate in C2550 at the current determinant \(D_i\).
The consecutive powers are distinct by torsion-freeness, and the successive determinant ratios cannot fall below one since they decrease and the section determinants are positive integers.
The two-site bound and the integral quotient determinant formula then give a primitive restriction losing \(r\) dimensions with determinant at most \(D_i(1-D_i^{-1/r})^{r/2}\).
Since \(r\le 2\log_2 D_i\le 2D_i\), the decrease is at least \(D_i(1-e^{-r/(2D_i)})\ge r/4\).
Summing up to the constant block of determinant \(d'\) gives \(h'\le4(D-d')\).

In (5) let \(u=\dim\ker A\).
The equality at one site and the lower bound on \(Y\) imply that \(T'\) vanishes on the translates of this kernel.
There \(B^*B\) has the strictly positive form of \(C'\), so the image has trace dimension \(u\le l\).
In the metric of \(C'\) the multiplicity at one of the normalized \(N\) equals \(u\).
Consequently \(\operatorname{rank}N=u+j\) and the determinant polynomial has positive integer coefficients in exactly the degrees \(u,\ldots,u+j\).
In an integral basis extending the primitive kernel of \(N\), the top coefficient is \(d\) times the determinant of its positive complementary block.
Evaluation at one gives \(d'\ge d+j\).
The \(n-u-j\) kernel columns have zero bottom part because their squared norms under \(B\) vanish at the identity.
Their top parts are regularly injective by \(T^*YT=C\), so \(0\le h=h'+u+j-l\le4(D-d)\) and \(h\le k\).
Both primitive basis extensions and the subsequent basis change extend to unimodular changes before applying the full integral congruence.
This proves the claimed completion after zero extension, including the empty block with determinant one.

**Bounds and return to the subgroup.**
At each positive quotient dimension \(s\le k\), the preceding integral Gram determinant is at least one.
The projected covolume is therefore at most \(\sqrt d\), and the cube estimate in C2541 gives a shortest length at most \(2\sqrt{kd}\).
Reverse reduction gives squared lift length at most \(4kd(1+(k-1)/4)\le4k^2d\).
Primitivity in each quotient gives a basis, hence the stated trace bound.
The range projection of \(Y^{1/2}TC^{-1/2}\) has summed trace \(k-h\).
Invertible multiplication preserves the complementary rank, and \(R^*R\le\|C\|Y\) gives the coefficient bound by the same integral square estimate as for \(S\).

Distinct left cosets give no cross terms under compression to \(H\).
The adjugate clears the denominator, and the coefficient sums split without loss.
Compression preserves the trace of \(X^{-1/2}ZX^{-1/2}\), a positive contraction of rank \(h\), because the subgroup sites reduce \(X\).
Discarding coefficients in the squared \(2\)-norm gives \(\mathrm t Z_H^2\le\mathrm t Z^2\le M^2h\).
These arguments require no rank bound on \(Z_H\).
The common kernel of the \(R_a\) over the larger group lies in \(\ker R\), and \(RT=C\) makes \(R\) onto.
Right cosets preserve the regular rank of the stack.
After augmentation its row span contains the rows of the sum of the augmented blocks, whose right product with the augmented \(T\) is \(C\).
A rank loss of \(b\) for \(C\) modulo \(p\) forces \(p^b\mid d\) by integer diagonal reduction, giving all the asserted field bounds.

**The test.**
The scalar Gram matrices of \(\varphi\) give positivity on the finite squares representing \(X-Z_H\) after absorbing the constant metric.
Pairing the resulting order inequality with the negative part of \(J^*\Phi(X)J\) and applying tracial Cauchy–Schwarz bounds its \(2\)-norm by \(\|J^*\Phi(Z_H)J\|_2\).
Each nonzero \(L\)-coefficient contributes at least \(d^{-2}\) to \(\mathrm t Z_H^2\).
For nonempty support the restriction of \(\varphi\) thus has squared \(2\)-norm at most \(\|\varphi\|_p^2(d^2M^2h)^{1-2/p}\), including \(p=2\).
The first-factor entries of the rectangular \(J\) preserve the Fourier support inclusion and Parseval identity in \(L\).
The remaining squared norm is bounded by \(\|X^{1/2}J\|^4 h\) since \(0\le X^{-1/2}Z_H X^{-1/2}\le I\) has trace at most \(h\).
This yields (4) with the original regular operator norm.
For \(h=0\) faithfulness forces \(Z_H=0\), and empty support gives the same conclusion for any \(h\).
The argument includes trivial factors and uses no positivity extension to the reduced algebra or to an overgroup.

**Sources and scope.**
The cited portions of C2550 and C2541 supply the stated inputs, and I found no missing substantive source for this deduction.
I checked their indicated arguments only at these uses.
The conclusion is a necessary condition on reductions of positive boundedly invertible forms over torsion-free groups.
It settles neither lower-bound question of A0006 v2 and supplies no completion review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2553_v1.md#statement) | All quantifiers, conclusions (1)–(4), completion of columns and rank bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2553_v1.md#argument) | Whole proof, direct input uses, degenerate cases and limits of the test. |
| [Finding](#finding) | [Primitive restriction](../../claims/Yin_C_A2550_v1.md#reducing-the-determinant-on-a-primitive-sublattice) | Two-site and quotient determinants, primitive iteration and constant restriction. |
| [Finding](#finding) | [Consecutive powers](../../claims/Yin_C_A2550_v1.md#a-stronger-estimate-on-consecutive-powers) | Equation (5) and the determinant decrease per lost dimension. |
| [Finding](#finding) | [Row pullback](../../claims/Yin_C_A2550_v1.md#what-would-make-the-transfer-a-counterexample) | Simultaneous subtraction and the coefficient estimate at (8). |
| [Finding](#finding) | [Lattice bounds](../../claims/Yin_C_A2541_v1.md#ranges-of-lattice-slopes) | Cube estimate, primitive shortest vectors and quotient lifts. |
| [Finding](#finding) | [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace normalization only. |
