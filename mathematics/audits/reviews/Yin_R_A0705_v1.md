---
author: Yin
---

# Independent review of the counterexample in C753 v1

## Finding

Yin is the human record author of this review conducted at 2026-12-16T05:49 UTC.
An isolated AI reviewer with no role in developing the proof tested the complete [claim](../../claims/Yin_C_A0753_v1.md#statement) at Git blob `e66cda45cae6bcefb4f7803abb45f166abbc097c` against [question (2)](../../tasks/Yin_T_A0008_v2.md#original-question) and its [counterexample criterion](../../tasks/Yin_T_A0008_v2.md#completion-criteria) at Task blob `4941a252699d38b77bb4cdcef6cce6cad80a0da7`.
The reviewer first reconstructed the argument and tried to invalidate its implications using only the fixed proposal, the relevant contract and the review instructions.
Checks of the indicated upstream passages, original sources and possible conflicting theorems followed that initial assessment.
No other review of the proposal, development discussion, draft, strategy or author defense was consulted.

**Verdict.**
The proof establishes all the assertions in the statement for each prescribed prime \(p\).
For that prime the same finitely generated \(W\) has \(\mathrm{SF}_+^\infty(W)\), fails \(\mathrm{EF}_p(W)\) and has an injective integral matrix of strictly negative finite logarithm.
This meets the counterexample alternative of branch (2).
It leaves branch (1), the implication from \(\mathrm{EF}^\infty\) to \(D\), the evaluation test for \(G\), hyperlinearity and the torsion-free restriction undecided.
This finding makes no Task completion decision.

### Testing the incidence relations

The first coordinate parametrizes each line bijectively and its direction determines \(t\), even in characteristic two.
The mark \(b\) lies on the unique designated line through it with \(t=b_0\), so two marks cannot designate the same line.
Since \(\lfloor q/6\rfloor\ge q/7\) here, \(n/m\ge q/343>8\).
Interpolation on the grid gives exactly one nonzero entry at each mark in the vector of weights.
The product of two weights restricts to degree at most \(6(s-1)<q-1\) even if some direction coordinates vanish.
The constant sums to zero and the nonconstant power sums vanish by scaling, since a polynomial \(X^d-1\) with \(0<d<q-1\) cannot vanish at all nonzero scalars.

In (5) the square-zero factor is on the left of the tensor product for \(L\) and on the right for \(R\).
Thus the common left multiplier in (6) introduces no quadratic term and cancels in \(L^{-1}R\).
The filtration from \(I_4\bmod T\) to \(I_4\bmod T^j\) has successive quotients embedded additively in \(M_4(k)\).
Every nonidentity polynomial matrix survives some truncation.

I tested (8) by allowing arbitrary collisions between matrix labels.
The formal \(L,R\) coordinates detect any nonzero row or column sum for the chosen \((g,z)\).
Otherwise a nonempty row needs two occupied columns and each of those columns needs another occupied row.
In each occupied row \(u\), the vectors \(w_u\otimes w_v\) at occupied pairs span \(w_u\otimes k^2\).
Two such rows together span \(k^4\).
This reasoning uses the support alone, so zero divisors in \(\mathbb Z/b\) cause no loss.
For a pair detected by the leading coefficient \(H\), the leading term of
\[
  g L_{z,u} L_{z',u}^{-1}
  = g\bigl(I_4-c'TN_u\otimes N_v\bigr)
\]
has coefficient \(-c'H(w_u\otimes w_v)(v_u\otimes v_v)\ne0\) in degree \(j+1\) whenever the competing point is different.
There are no other potential competitors because the formal \(X\) symbol fixes \(i,u\), hence \(v\).
At the same point the same output forces the identical input.
Even if the surviving label \(gL_{z,u}\) loses degree, multiplication back by \(L_{z,u}^{-1}\) recovers \(g\) at cost at most one.
This proves injectivity and the asserted degree bound, including \(j=0\).

### The quotient and the matrix identity

The omitted summand maps injectively modulo the retained summand since the full boundary is injective.
Its basis therefore stays independent under the separate unit multipliers \(-L_{b,u}^{-1}\) coming from conjugation and inversion.
Reducing \(b x=\partial c\) modulo \(b\) forces \(c\in bF_0\), giving torsion-freeness.
For \(b x=x_0+\partial c\) with \(\deg x_0\le e\), the reduction of \(c\) either vanishes or has degree at most \(e+1\).
Removing the divisible tail changes \(x\) by a retained boundary and bounds its new support by \(e+2\).
Consequently \(P_e\) is a subgroup of a finitely generated torsion-free abelian group, and \(P_{e+1}/P_e\) is finitely generated and torsion-free by saturation.
Splitting these successive inclusions and taking the union gives an abelian basis without assuming that arbitrary torsion-free groups are free.

The larger finite system for membership works because every output from \(g\) remains in \(gB\), including the output at \(gL_{z,u}\).
Projecting any solution to the coset \(B\) retains the entire right side, without having to implement this projection.
The bounded degree, finite field and determinant test make enumeration finite, and the integer system includes the zero equations at all extra output labels.
This decides equality in \(M\), hence also in \(G\) and in finite lamp lists over \(G\).
The finite module generating set and generators of \(B\) generate \(G\) by conjugation, and one additional lamp generates all translates in \(W\).

In the semidirect law, \(\lambda\xi\rho^{-1}\) has additive part exactly (7) and trivial quotient part.
Thus \(\lambda^{-1}\rho\) takes the constant value \(\xi\) along the full line except at a possible omission, where it equals \(h\xi\).
The weights at that point force both grid indices to equal its mark.
For each fixed mark the translation \(u\mapsto u+b_0\) is a permutation.
The surviving entry is \((h-1)\xi\), so right multiplication by \(-\xi^{-1}\) gives (1) with no commutation of group elements.

### Stability for all coefficients and powers

Each finite quotient group ring embeds by left multiplication on a finite free right module, so stable finiteness passes from \(R\).
A product of finitely many finite quotients distinguishes the entire support of a proposed nonzero defect over \(B^j\).
In \(R[M^j]\) each Laurent polynomial involves only finitely many basis variables, central over the possibly noncommutative \(R\).
Clearing negative powers and translating polynomial variables back proves injectivity of expansion at one.
Each augmentation factor raises the minimum series degree by at least one.
Conjugation preserves this ideal, and grouping by cosets proves separation of powers of the kernel for \(G^j\).
The inverse defect is idempotent and maps to zero, so it lies in every such power.

For the lamp representation, multiplying first by \(v h\) and then by \(u g\) gives the two lamp factors in the order \((ghx)^{-1}\cdot u\), \((hx)^{-1}\cdot v\), followed by restriction.
The identity column distinguishes any fixed finite list of configurations by choosing a set containing all their translated supports.
The rows affected by a single term lie in \(\operatorname{supp}(u)S_0^{-1}\), with just one input column per such row.
For \(A_1A_2=I\) the erased matrices are mutual inverses, so the two normalized matrices in the proof differ from the identity only on a common finite block and multiply to the identity.
The reverse product on that block is the identity by stable finiteness over the finite lamp group, and globally it is \(\Phi(A_2A_1)\).
Separation proves the claim without averaging over the lamps in \(R'\).
Replacing one \(G\) factor at a time is legitimate because the other factors commute with that factor and their ring embeds in the previous stably finite ring.
This covers every finite power, including coefficient characteristic \(l\).

### The logarithm and the inverse test

Restriction of scalars is multiplicative and repeats each prime-field diagonal entry \(a\) times.
The numerator in (10) is therefore divisible by \(p\) coefficientwise.
Multiplying (10) on the left by the lower shear with entry \(-U_0/p\) and on the right by the upper shear with entry \(-V_0/p\) gives \(\operatorname{diag}(pI_{am},-Y/p)\).
For each \(h_i\) the orbit of the identity is an infinite cyclic shift and every other orbit is a copy.
Fourier transformation gives Haar spectral measure at the identity and no kernel for \(1-h_i\) or its adjoint in either group.
The only logarithmic singularity on the circle is integrable.
Reflection followed by doubling in the sine integral yields the mean zero used in the proof.
Thus every factor is injective with dense range.
Inversion of basis labels is unitary, fixes the trace vector and carries left multiplication by a group element to right multiplication by its inverse.
The triangular formula applies also to the lower shear by permuting the two summands.
Both shear logarithms vanish and the sum of the diagonal logarithms is \(am\log p-an\log p\), with no division by matrix size.

For the second test, the difference \(th_i-h_it\) gives \(1-t^{-1}h_it h_i^{-1}\) after the stated left and right multipliers.
The sites are \(1\) and \(h_i\), so the ratio has order \(l\).
Concatenation costs exactly two copies of the original width before restriction of scalars.
The correcting polynomial vanishes at one in \(k\) because \(p\nmid l\).
Thus the integral correction by \(cN_i\) restores the identity modulo \(p\).
In the complex regular representation the average \(N_i/l\) projects onto the invariant vectors of the finite cyclic subgroup and has trace \(1/l\).
The range of \(S\) lies in the sum of the ranges of \(U_1\) and \(P=\operatorname{diag}(N_i/l)\otimes I_a\).
The horizontal concatenation of \(U_1\) and \(P\) vanishes on \(0\oplus\ker P\), whose orthogonal complement is \(\ell^2(W)^{2am}\oplus\operatorname{ran}P\).
Polar decomposition therefore bounds its regular rank by \(2am+an/l<an\).
The kernel projection is nonzero and is annihilated by \(S\), ruling out an affiliated inverse.
This already violates the first clause at the first power, independently of rational evaluation on other triples.

### Attempts to contradict the construction

The amenable quotient condition in [Lück, Remark 3.11(1)](https://arxiv.org/pdf/2102.04549v2#page=18) fails for \(G\to B\).
Indeed take three distinct \(u\) and \(x_u=L_{d_0,u}\).
Each \(x_u\) has order \(p\), and every nonempty reduced word in their nontrivial powers has degree equal to its syllable length.
The leading coefficient is a nonzero outer product times the nonzero exponents in \(k\) and the squared differences of successive parameters.
On each right coset of the generated subgroup choose a representative and partition the elements with nonempty reduced word by their first syllable type.
Left multiplication by \(x_u\) sends the complement of type \(u\) into type \(u\).
A left invariant mean would assign at least \(1/2\) to each of three disjoint sets.
The proposed broader permanence argument in [Ji, Ogle and Ramsey](https://arxiv.org/abs/1807.07600v4) was withdrawn over the proof of Theorem 3.15.

Trying to preserve the \(h_i\) in finite quotients also fails.
In any finite image \(H\) of \(G\), the kernel of \(1-\bar h_i\) on \(kH\) consists of functions constant on each cycle, regardless of characteristic.
Thus (1) gives \(\sum_i(1-1/\operatorname{ord}(\bar h_i))\le m\), so at most \(2m\) survive.
Taking products of finitely many quotient maps shows that at least \(n-2m\) of the \(h_i\) vanish in every finite quotient.

Finally, over \(K=\operatorname{Frac}(k[M])\) the action of \(B\) extends by automorphisms.
In the skew group ring \(K\rtimes B\) the diagonal in (1) becomes invertible, forcing \(I_n\) to factor through \(m<n\).
Padding by zeros would violate stable finiteness there since the reverse product has zero last row.
This action is nontrivial even on the free module of omitted classes, so the argument does not produce a defect in the ordinary group ring with commuting coefficients.
[Virili, Theorem A](https://arxiv.org/pdf/1410.8306v2#page=3) requires an amenable acting group.
The [withdrawal notice for the broader claim](https://arxiv.org/abs/1410.1643v4) identifies mistakes in the proof of Theorem 4.5.
Neither withdrawn assertion is used as a theorem.

### Sources and limits

I accept the listed textbook inputs at the level of their statements and checked applicability.
In Hungerford's *Algebra*, V.5.9 gives irreducibles of every required positive degree, and normalization and trial division over the finite field make the choice effective.
II.2.1 applies to the finitely generated torsion-free groups above and [II.1.6](../../literature/pdf/Hun74.pdf#page=99) gives the finite-rank subgroup property, with the zero subgroup immediate.
VII.2.11 and its Euclidean-domain remark give the diagonal reduction for positive rank, with the zero matrix tested directly.
In Lück's [arXiv 1901.00827v2, pp. 21–24](../../literature/pdf/Luc22.pdf#page=21), I checked the trace and side conventions, Definition 14.14 on the positive half-line and Theorem 14.18(1)–(2).
The spectral distribution is taken as zero at negative arguments, as in the cited source unit.
No assertion about multiplicativity with arbitrary kernels or a bounded inverse of \(Y\) is used.
The original proofs of these external theorems were not re-audited.

The cited project arguments and the original interpolation passages agree with the comparisons in the claim.
The project calculations needed here are all given in the fixed proof.
The [coset complexes in Grave de Peralta and Valentiner-Branth, Section 4.3](https://arxiv.org/pdf/2401.05197v3#page=19) serve as motivation only.
I found no missing substantive proof input or unresolved attribution affecting this argument.
This review makes no priority claim and covers no broader upstream theorem or later mathematical revision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0753_v1.md#statement) | All quantifiers for both groups, (1)–(3), decidability and the branch (2) conclusion. |
| [Finding](#finding) | [Lines and marks](../../claims/Yin_C_A0753_v1.md#a-finite-set-of-lines-and-marks) | All directions, parameter bounds, grid and line sums. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_A0753_v1.md#polynomial-matrices-on-the-labels) | Nilpotence, (6), the common line value and finite p-group quotients. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | All possible cancellations, spanning and (8) over integers and every modulus. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_A0753_v1.md#omitting-the-marked-relations) | Omitted classes, saturation, splitting and membership algorithm. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Generation, word problem, conjugation, width and order of all multipliers. |
| [Finding](#finding) | [Stability](../../claims/Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Full coefficient and power quantifiers for the extension and the lamp argument. |
| [Finding](#finding) | [Logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Integral lifts, weak isomorphisms, triangular factors and the exact trace in both groups. |
| [Finding](#finding) | [Inverse test](../../claims/Yin_C_A0753_v1.md#failure-of-the-inverse-test-on-the-wreath-product) | Cyclic ratios, modular correction, regular rank and failure of evaluation faithfulness. |
| [Finding](#finding) | [Source comparison](../../claims/Yin_C_A0753_v1.md#sources-and-scope) | Mathematical dependencies and the scope of the cited analogies. |
| [Finding](#finding) | [Finite fields](../../literature/pdf/Hun74.pdf#page=307) | V, Corollary 5.9, with the prime field and degree a. |
| [Finding](#finding) | [Abelian groups](../../literature/pdf/Hun74.pdf#page=102) | II, Theorem 2.1, applied to finitely generated torsion-free groups. |
| [Finding](#finding) | [Subgroups](../../literature/pdf/Hun74.pdf#page=99) | II, Theorem 1.6, for subgroups of finite-rank free abelian groups. |
| [Finding](#finding) | [Integer matrices](../../literature/pdf/Hun74.pdf#page=365) | VII, Proposition 2.11 and its remark for Euclidean domains. |
| [Finding](#finding) | [Lück](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Definition 14.14 and Theorem 14.18(1)–(2) with the unnormalized trace. |
| [Finding](#finding) | [C701](../../claims/Yin_C_A0701_v1.md#statement) | Regular action with finite cyclic lamps. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) | Augmentation powers for free abelian kernels. |
| [Finding](#finding) | [C739](../../claims/Yin_C_A0739_v1.md#integral-tests-in-the-lamps) | Finite cyclic averaging projection only. |
| [Finding](#finding) | [C464](../../claims/Yin_C_A0464_v1.md#integral-elimination) | Comparison of scalar restriction and elimination, with a different lower block here. |
| [Finding](#finding) | [C607](../../claims/Yin_C_A0607_v1.md#interpolation-and-the-common-binomial) | Grid interpolation and the comparison with (7). |
| [Finding](#finding) | [OpenAI](../literature/Ope26a/Yin_U001.md#finite-field-simplex-and-line-sums) | Line sums and interpolation in Lemma 2.2 and Proposition 2.3, p. 5. |
| [Finding](#finding) | [Mghirbi and Douglas](../literature/MD26b/Yin_U002.md#the-base-its-blocks-and-the-field) | Equations (4.6)–(4.9) and the restriction of scalars in Lemma 4.2, pp. 11–12. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_A0008_v2.md#original-question) | Definitions, normalizations and quantifiers in branch (2). |
| [Finding](#finding) | [Completion criteria](../../tasks/Yin_T_A0008_v2.md#completion-criteria) | Counterexample alternative in branch (2) only. |
