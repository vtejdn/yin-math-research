---
author: Yin
---
# Signed monomial approximations of the power tests in C2565

## Finding

On 2026-12-30T15:24 UTC an isolated agent for Yin independently checked the full statement and argument of C2565 v1.
The reviewer had no role in proof development and received the fixed mathematical text, the indicated C641, C708 and C736 inputs, the A0006 v2 contract and the applicable rules.
No prior review of this proof, development discussion or author defense was supplied or used.
The argument establishes (1), the length consequences and the equivalence as stated.
The template and the positive lower bound are fixed before choosing \(N\), whereas convergence and the eventual estimates are for each fixed \(N\).

### The witness and the single measure

The singular mass of the witness \(B\) is its order, including its kernel, and the coefficient sum bounds its norm under every unitary substitution.
Convergence of all positive Gram moments therefore suffices by approximation of \(t\mapsto f(\sqrt t)\) on the squared interval.
The upper semicontinuity in C641 (a) excludes a sequence of nonnegative logarithms even if the witness logarithm is \(-\infty\).
In its regularization proof, the upper limit of the zero masses is at most the limiting zero mass, which gives the required direction because \(-\log\varepsilon\ge0\).
Thus finitely many moments separate the witness, and the signed version of the C708 distance gives the claimed perturbation tolerance by telescoping.
Indeed the labels can be taken in \(\{\pm1\}\times H\), and a changed column changes its diagonal trace contribution by at most two before normalization.

If every nontrivial word survived with some positive moved fraction, for any finite list one could first choose the replication counts to make the individual fixed fractions small.
One could then make the relator errors as small as needed after summing over those copies.
The product acts on a finite set and yields the regular word traces in the diagonal limit.
The first nonzero Gram characteristic coefficient gives a nonnegative logarithm on each such finite model, contradicting separation.
The same countable exhaustion for relators gives the finite test for the resulting word \(s\).

The disjoint intervals admit continuous cutoffs recovering each block measure.
Right multiplication by the common \(U_e^*\) preserves these measures and makes each diagonal shift scalar.
The variable contribution to the fourth moment of (2) is \(4\lambda\operatorname{Re}\tau((V_uV_v)^*V_w)\), counting both off-diagonal positions.
Its maximum forces vanishing column error since a nonidentity signed column loses at least one unit of trace.
Inverse and prefix tests therefore allow evaluation on the generators, with vanishing errors in every fixed moment.
Coincidences of labels respect the same tests, whose positive entries survive collection even if contributions cancel in \(B\).
The shifts exceed the unshifted norm bounds, so translation recovers the selfadjoint laws after this replacement.
Reality of signed traces and the recurrence for \(t^p+t^{-p}\) yield all the required trace limits.

### Recovering the powers

For each fixed pair of indices the multiplication and inverse constraints on the signed returns fail on a set of probability tending to zero by the commutation tests.
Thus any subsequential joint limit satisfies all countably many constraints almost surely, including \(f(0,0)=1\).
The factorial test removes horizontal periods even with a negative sign, since eventually the quotient by any fixed nonzero period is even.
Bounded convergence then identifies the probability of a horizontal period as zero.
For a cyclic return subgroup, averaging the \(b\) roots kills frequencies with \(b\nmid v\), and integration in \(\theta\) leaves precisely \(u=av/b\) with the prescribed sign.
This works also for nonprimitive generators.
Expanding powers with the same two monomials gives a common mixture for all three laws.

The edge limit is taken in these identified laws.
The uniform marginal of \(\theta\) bounds the scaled probability independently of the component, and the independent component has unscaled probability \(O(u)\).
A negative component misses the maximum by compactness for that component.
For positive sign the unique local branch through the maximum has weight \(1/b\) and angular half-width asymptotic to \(\sqrt{u}/\sqrt{1+ca^2/b^2}\).
This gives (5) with the stated normalization, including \(a=0\).
After weighting at \(c=2\), the two other ratios give the stated strictly convex combination with its unique minimum at \(x_0\).
The weight is strictly positive on every positive cyclic component, hence \(|a|=Nb\) there.
The original probability then satisfies \(\mathbb E(\mathbf 1_+/b)=1\), forcing full mass at positive sign and \(b=1\).
A positive identity return of \(t^{\pm N}z\) on a column is precisely equality of that column of \(z\) with the corresponding column of \(t^{\mp N}\), including its sign.
This finite-coordinate event has probability tending to one along the full sequence by the subsequence argument.

### Length and the factor estimates

For a nonelliptic label \(h\) the stable syllable length is at least two by cyclic reduction, so \(|h^{\pm N}|_*\ge 2N\).
On a fixed site the monomial power takes the power of the label.
For \(V_g=U_gU_e^*\), length at least \(2N\) requires length at least \(N\) for one of the two original labels at the permuted input site.
This justifies the bound \(2q\) before any change of vertex coordinates.
The finite-order tests already exclude nonelliptic labels on fixed sites up to vanishing error.

The action on two signs bounds both the moved sites and the negative fixed sites together by \(\epsilon\).
The trace limit of \(s\) then bounds the positive identity sites by \(\epsilon+o(1)\).
At two good endpoints the conjugate of the source label and the target label are nonidentity elliptic elements.
If their product fixes \(p\), the two paths from \(p\) to its common image under one element and the inverse of the other have the same midpoint.
Trivial edge stabilizers identify that midpoint with each unique fixed vertex, also when the product is the identity.
The union bound for the endpoints and product gives \(4\epsilon+6q+o(1)\) per generator.
After diagonal conjugation the retained arrows stay within types, and injectivity permits completion within each type.
The repaired witness splits into integral factor matrices with summed trace scaled by \(1/|X|\), so its logarithm is nonnegative.
On the proposed subsequence the error is at most \(\delta/2+o(1)\), contradicting moment separation and proving the uniform choice \(\eta=\delta/16\).

The finite template bounds order and total absolute coefficient sum, and collection can only decrease that sum.
Each tail contributes at least \(N\) times its probability to the mean.
The original one-site labels have total length \(O(N)\) in a fixed ambient free product by subadditivity.
For C736 (5) the unit column and row norms force signed monomials over each factor, so a positive tail eventually forces some \(L_g\ge N\) with \(\operatorname{rank}_{\mathbb Q}A_g\ge1\).
This uses one replacement per actual support element.
Right cosets preserve the regular singular measures, so a sign failure in an ambient product gives the same tests there from a finitely generated subgroup, preserving torsion-freeness when required.
Conversely the one-factor construction under the sign costs at most the support size, bounded by the integral coefficient sum.

### Sources and limits

The three cited project inputs match their uses.
I checked C641 (a) and the C708 distance directly and used the free product estimate of C736 (1) at the fixed matrix \(B\), with finite syllable lengths, and the model definition of C736 (5).
I found no missing substantive source for these deductions and did not re-audit the underlying proof chain of C736.
The shifted blocks have singular values above one, so the resulting family is bounded below by the fixed finite \(\mathcal P_G(B)\) in this subgroup case.
The obstruction there is conditional on failure of the sign.
It gives neither such a failure on these free products nor a resolution of the individual and uniform lower-bound questions in A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2565 statement](../../claims/Yin_C_A2565_v1.md#statement) | All hypotheses, quantifiers, length bounds and the equivalence, including the torsion-free case. |
| [Finding](#finding) | [C2565 argument](../../claims/Yin_C_A2565_v1.md#argument) | Entire proof through the final scope discussion and direct applications. |
| [Finding](#finding) | [C641 singular limits](../../claims/Yin_C_A0641_v1.md#singular-limits) | Upper semicontinuity in (a) for the full compactly supported singular measures. |
| [Finding](#finding) | [C641 argument](../../claims/Yin_C_A0641_v1.md#removing-the-kernel-hypothesis) | Regularization and zero masses for (a). |
| [Finding](#finding) | [C708 column distance](../../claims/Yin_C_A0708_v1.md#column-distance) | Bi-invariance, signed extension and passage to permutations. |
| [Finding](#finding) | [C736 statement](../../claims/Yin_C_A0736_v1.md#statement) | Applicability of the free product bound (1) to the fixed witness. |
| [Finding](#finding) | [C736 products](../../claims/Yin_C_A0736_v1.md#eliminating-the-word-variables) | Model hypotheses, trace scaling and rank-weighted lengths in (5). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison with the stated determinant and coefficient conventions and the scope of the open questions only. |
