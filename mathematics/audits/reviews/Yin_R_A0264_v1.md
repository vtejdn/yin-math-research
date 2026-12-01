---
author: Yin
---

# Independent review of character-based repeated-label recovery

Review time: 2026-12-01T19:22 UTC.
Human record author: Yin.
The reviewer was outside the substantive development of C193 v6 and read no D3, development draft, proof-generation discussion or author explanation for its new proof.
Earlier independent inspections of the preceding fixed versions were available.
The complete statement and argument were checked and an initial judgment was formed before the candidate assessment was read.

## Inputs and scope

The target is the worktree revision of [C193 v6, Statement](../../claims/Yin_C_A0193_v6.md#statement) and [Argument](../../claims/Yin_C_A0193_v6.md#argument) inspected at the review time.
Coverage is the entire statement and argument: ascending and reverse-ascending cases, the full allowed matrix change, homogeneous affiliated eigenmodules, both matrix pivots, ordered scalar denominator clearing, return to the original simultaneous coordinates, the actual commensuration character and all scope qualifications.
The exact mathematical and accepted-source interfaces are identified in the bindings.
This is no review of A0003 completion or proof of a strictly enlarged named group class.

## Actual character and local scalar recovery

The complete bounded result is mathematically supported under its stated hypotheses.
No unresolved mathematical gap was found.
The character is required on the actual \(K=\langle h,g\rangle\), and the scalar hypothesis is regular analytic injectivity on the actual \(L=\langle h,ghg^{-1}\rangle\).
Neither is replaced by a statement about an abstract presentation, finite group-ring annihilators or a hypothetical division closure.

### Ascending and reverse-ascending coverage

The actual coefficient-field description in v5 implies that \(C_g=B\) has intersection exponent \(m=1\): the fixed field \(\mathbb C(h^m)\) is a proper subfield of \(\mathbb C(h)\) for \(m>1\).
Thus \(g^{-1}hg=h^n\) for a nonzero integer \(n\).
For \(h_j=g^jhg^{-j}\), the identity \(h_j=h_{j+1}^{\,n}\) gives the asserted increasing chain of cyclic subgroups even when \(n<0\).

The union over \(j\ge0\) is abelian, because any two members lie in one cyclic subgroup.
It contains every negative-index conjugate by the same nesting.
Conjugation by \(g\) or \(g^{-1}\) merely shifts the index and preserves the union.
Since \(h\) lies in the union, it is normal in \(K\), and the quotient is cyclic.
These facts concern the actual group and survive any additional relations.
The argument proves torsion-free abelian-by-cyclic structure directly; it does not rely on local indicability passing to a quotient.

For \(|n|=1\), the displayed commensuration relation instead gives \(ghg^{-1}=h^{\pm m}\).
Applying the same argument with \(g^{-1}\) proves the same structure for the unchanged \(K\).
The marked witness label need not be replaced.

Lin93, Theorem 1.3, has precisely the torsion-free, normal-free-subgroup and elementary amenable quotient hypotheses recorded in its accepted source inspection.
Taking the trivial normal free subgroup applies it to these elementary amenable \(K\), and supplies \(D_K\) as a division ring in the actual affiliated algebra.
The source inspection's original external-foundation limits remain in force; its paper was not newly re-audited here.
The v3 pair-subgroup criterion then absorbs the two repeated terms into this same \(K\), leaving at most one original external rank-one term.
This checks both already-covered cases independently of the new character/scalar argument.

### The full allowed matrix change

For \(M\in\operatorname{GL}_r(C)\), entrywise \(\sigma(M)\) is invertible over \(\sigma(C)\), since \(\sigma(\det M)\ne0\).
No surjectivity of \(\sigma\) onto \(B\) is needed.
Writing \(r'=\sigma(M)^{-1}r_0\) gives
\[
 r_i=\sum_j\sigma(m_{ij})r_j'.
\]
The new boundary sum minus the old one is therefore
\[
 \sum_{i,j}
 \bigl(\Psi_g(l_i m_{ij},r_j')
       -\Psi_g(l_i,\sigma(m_{ij})r_j')\bigr).
\]
Using \(m_{ij}g=g\sigma(m_{ij})\) in each summand yields exactly equation (2), with the indicated order of every factor.

Each coefficient differential is a finite sum of \(h\)-boundaries by the rational derivation and inverse identities already checked in v4.
The error is cancelled by the negative of that finite subgroup contribution.
Common outer affiliated-unit denominators restore bounded original witnesses for the same \(u\).
There are at most \(r\) new external simple tensors in the block; only the finite subgroup contribution may grow.
This is a complex tensor argument before balancing.

A nonzero right dependence among the \(l_i\) over \(C\) can be extended to a column basis of \(C^r\); the corresponding invertible \(M\) makes one first factor zero.
A nonzero left dependence among the \(r_i\) over \(\sigma(C)\) can likewise be a row of an invertible matrix over \(\sigma(C)\).
Every such left transformation is of the form \(\sigma(M)^{-1}\), since \(\sigma:C\to\sigma(C)\) is an isomorphism onto its image.
It makes one second factor zero.
Either case leaves at most two nonzero external terms and invokes the unchanged two-term recovery theorem.
Thus the stated independence constraints follow under hypothetical nonmembership.
The remaining claims about every permitted orbit point reuse v2 only under that same nonmembership premise; no orbit-existence assertion is inferred.

### Homogeneous affiliated matrices and the two singular coefficients

An actual character of \(K\) gives the trace-preserving automorphisms of \(U_K\) and its matrix amplifications.
They fix \(B\).
Suppose \(V\in M_2(U_K)\) has nonzero integer weight under that action.

For finitely many distinct eigenvalues, the algebraic right kernels of \(V-\lambda I\) form a direct sum.
Applying the product of the other eigenvalue factors to a finite relation isolates each component with a nonzero complex scalar multiplier.
These are affiliated-module identities, so no common pointwise domain of unbounded compositions is being assumed.
The sum of their dimensions is at most the unnormalized dimension two of the ambient column module.
Equivalently, the addition map from the finite direct sum of their projection modules is injective into that column module, and the finite-trace rank formula gives the same bound.

The circle action makes the dimensions equal along the full circle through each nonzero \(\lambda\).
Arbitrarily many distinct points on that circle force the common dimension to be zero.
In particular the kernel of \(I+V\) has zero trace.
Faithfulness and finite matrix amplification give zero kernel, zero adjoint-kernel and an affiliated inverse.
This proves the claimed matrix version without normality or boundedness of \(V\), and with the correct dimension normalization.

If \(M_0\) is invertible over \(B\), the factorization
\[
 \mathcal M=M_0(I+M_0^{-1}gM_1)
\]
has a homogeneous summand of weight \(\chi(g)\).
If \(M_1\) is invertible, the factorization
\[
 \mathcal M M_1^{-1}
 =g(I+g^{-1}M_0M_1^{-1})
\]
has homogeneous weight \(-\chi(g)\).
Both give invertibility in the actual \(M_2(U_K)\).
Subgroup embedding preserves and reflects this matrix invertibility in \(U_G\).
Thus a nonunit \(\mathcal M\) forces both coefficient matrices to be singular over \(B\).

### The Schur residual and right multiplication by \(Q_1^{-1}\)

The pivots \(d_1,d_2\) are actual units.
Gaussian elimination at \(d_1\) has residual
\[
 n_2-d_2d_1^{-1}n_1=d_2(f_2-f_1),
\]
so the matrix is a unit if and only if the fractional difference is a unit.

If the difference is a nonunit, both \(M_0,M_1\) are singular.
Every row of each is nonzero because the two rows of every \(Q_i\) are nonzero.
They therefore each have rank one over \(B\), giving the unique nonzero \(\alpha,\beta\) with the stated row relations.
One has
\[
 (d_1,n_1)=(1,g)Q_1,\qquad
 (d_2,n_2)=(\alpha,g\beta)Q_1.
\]
Right multiplication by \(Q_1^{-1}\) consequently gives exactly
\[
 \begin{pmatrix}1&g\\ \alpha&g\beta\end{pmatrix}.
\]
It does not commute \(Q_1^{-1}\) or its entries past \(g\).
The remaining scalar Schur residual is \(g\beta-\alpha g=(g\beta g^{-1}-\alpha)g\), as in (7).

### Ordered denominator clearing and the precise zero case

The scalar \(S=g\beta g^{-1}-\alpha\) belongs to \(U_L\).
Choose the two ordinary Laurent fractions inside their own cyclic fields.
The order of the clearing factors is essential:
\[
 s(h)S\,gq(h)g^{-1}
 =s(h)gp(h)g^{-1}-r(h)gq(h)g^{-1}.
\]
The first cancellation uses \(q^{-1}q\) within the conjugated cyclic field.
The second uses \(sr s^{-1}=r\) within \(B\).
No commutation between the two cyclic fields is used.
The result is a scalar element of the actual \(\mathbb CL\), and both clearing factors are affiliated units.

If that scalar is nonzero, the assumed regular injectivity makes it an affiliated unit in \(U_L\), hence also in \(U_G\).
Undoing the ordered clearing then makes \(S\), the scalar Schur residual and \(\mathcal M\) units, a contradiction.
Therefore the scalar is zero and \(S=0\).
It follows that
\[
 \alpha=g\beta g^{-1}\in B\cap gBg^{-1}=C_g,
 \qquad \beta=\sigma_g(\alpha).
\]
The second row of the reduced matrix is now \(\alpha\) times the first.
Multiplication back on the right by \(Q_1\) gives \(d_2=\alpha d_1\) and \(n_2=\alpha n_1\), hence \(f_2=f_1\).

The separate equality assertion under the character alone is also valid.
If \(f_2=f_1\), the second original row is \(d_2d_1^{-1}\) times the first.
After the already justified reduction by \(Q_1^{-1}\), the first column identifies this multiplier as \(\alpha\), and the second gives \(g\beta=\alpha g\).
No scalar-injectivity hypothesis is used in this special equality deduction.

### The original simultaneous coordinates give the intersection

Under \(u\notin D_G\), the v2 construction supplies exactly three terms, both complementary endpoint triples, and the same simultaneous coordinates (11).
For the repeated labels, \((d_i,n_i)\) are right bases of the same \(B+gB\), with unit denominators, so the preceding two-fraction calculation applies to these actual coefficients.
Their difference is a nonunit by v2.
The local scalar condition therefore supplies the specific relation \(d_2=\alpha d_1\) with \(\alpha\in C_g\), not merely equality of unrelated fractional expressions.

Keeping those same coordinates gives
\[
 w_3=w_1+w_2=(l_1+l_2\alpha)d_1=l_3d_3\ne0.
\]
This is a nonzero vector in the new first plane and the unchanged third plane after the legal shear with coefficient \(\alpha\).
If a term vanishes, the original external budget falls to at most two and recovery follows.
Otherwise this actual intersection contradicts the necessary disjointness for a nonmember.
The finite \(h\)-correction and any common outer denominator clearing preserve the same detected \(u\) and this argument.

All character and matrix calculations took place in \(K\); the first factors \(l_i\) may lie in \(U_G\).
The third label need not lie in \(K\) and needs no extension of \(\chi\).
Its original binomial-unit assumptions are retained.
This proves the claimed original-witness recovery without assuming division of \(D_K\) or \(D_L\).

### The commensuration character and remaining boundary

A nontrivial intersection of the two infinite cyclic subgroups has finite index in both.
Thus \(g\) and \(h\) commensurate \(H\), and every element of the actual \(K\) does.
If two exponent pairs represent the same conjugation, raising them to common powers and using infinite order of \(h\) gives the same rational ratio.
For composition, taking common multiples makes the two conjugations composable on a common power and multiplies the ratios.
Therefore \(\Delta:K\to\mathbb Q^\times\) is an actual homomorphism, with
\(\Delta(h)=1\) and \(\Delta(g)=m/n\).

When \(m\ne|n|\), this rational has absolute value different from one.
A prime valuation is nonzero on it, and \(\nu_p\circ\Delta\) is the stated integer character.
Signs cause no problem, since prime valuations are homomorphisms on \(\mathbb Q^\times\) and vanish on \(-1\).
The construction uses actual conjugation identities and respects every additional relation in \(K\); it does not assume an exponent-sum map descends from a presentation.

Only this general ratio calculation is reused from C240.
Its special relation forcing a unimodular ratio in that earlier problem is not imported.
For trivial intersection or \(m=|n|>1\), the present proof correctly retains the additional character requirement.

The scalar condition remains an analytic zero-divisor hypothesis on the actual \(L\), not a consequence of merely being a torsion-free quotient of a two-cyclic amalgam.
Lin93 gives it for independently established free or torsion-free elementary amenable \(L\), within the accepted source scope.
The artifact identifies no explicit strictly new group class beyond existing \(D_K\)-division coverage.
Without an actual character the homogeneous-matrix step is unavailable, and without the scalar condition a nonzero nonunit in (8) is not excluded.
These are genuine unproved boundaries, not claims that the full orbit question or A0003 is settled.

### Source and verification limits

All noncommutative identities, matrix orders, original-rank interfaces and group-theoretic constructions above were checked directly.
The finite-tracial affiliated-algebra and dimension foundations were reused at their accepted scope.
Lin93's exact hypotheses and conclusion were checked against its retained complete internal-proof inspection, including the recorded external foundations that inspection did not recursively reprove.
No new full source audit, numerical evidence, formal verification, strict novelty result or Task-completion review is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v6 statement](../../claims/Yin_C_A0193_v6.md#statement) | Entire local recovery criterion, actual character and analytic scalar condition, ascending coverage, automatic nonunimodular character and remaining scope. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v6 argument](../../claims/Yin_C_A0193_v6.md#argument) | Whole argument and equations (1)--(12), including the full matrix orbit, affiliated dimensions, both ordered reductions and return to the original coordinates. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v2 statement](../../claims/Yin_C_A0193_v2.md#statement) | Original finite-rank equation, both individual binomial-unit assumptions and at most three external rank-one terms. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v2 disjointness](../../claims/Yin_C_A0193_v2.md#a-necessary-four-dimensional-configuration) | Necessary pairwise disjointness under nonmembership and recovery from the actual changed-plane intersection. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v2 simultaneous coordinates](../../claims/Yin_C_A0193_v2.md#the-remaining-differences-of-two-subgroup-fractions) | Exact simultaneous bases, actual unit denominators, subgroup embeddings and the nonunit differences, including zero differences. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v1 one term](../../claims/Yin_C_A0193_v1.md#one-rank-outside-the-subgroup) | Zero- and one-external-term recovery and the original-rank balancing interface. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v1 two terms](../../claims/Yin_C_A0193_v1.md#two-ranks-outside-the-subgroup) | Recovery when a legal transformation removes an external factor, under the retained binomial assumptions. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v1 circle argument](../../claims/Yin_C_A0193_v1.md#rotation-of-a-binomial) | The eigenmodule rotation argument, checked here in the two-coordinate affiliated module with unnormalized dimension two. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v3 pair-subgroup criterion](../../claims/Yin_C_A0193_v3.md#pair-subgroup-division-already-suffices-without-an-intersection-assumption) | Recovery from D_K being a division ring after absorbing two actual repeated-label terms. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v4 legal correction](../../claims/Yin_C_A0193_v4.md#proof-of-the-coefficient-change) | Coefficient conjugation order, finite original h-boundary compensation, bounded reconstruction and the external complex-rank budget. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C193 v5 coefficient field](../../claims/Yin_C_A0193_v5.md#the-actual-coefficient-field) | Actual cyclic-intersection description and the implication C_g=B gives m=1, with no general division-closure intersection claim. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [C240 commensuration ratio](../../claims/Yin_C_A0240_v1.md#the-common-rational-matrix-on-neighboring-cyclic-groups) | Only the well-defined actual rational commensuration ratio and multiplicativity; not that problem's special unimodular conclusion. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [Lin93 exact theorem](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Accepted Theorem 1.3 and elementary amenability definition, applied to the actual ascending groups and the stated scalar-injective examples. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [Lin93 source scope](../literature/Lin93/Yin_U001.md#source-and-inspection-scope) | Reuse of the retained complete internal-proof inspection with its explicit uninspected external-foundation limits. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [Lin93 rank conventions](../literature/Lin93/Yin_U001.md#affiliated-closure-and-rank-conventions) | Actual affiliated matrix rings, unnormalized trace dimension and rank invariance under invertible factors. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [MSY23 finite-trace foundations](../literature/MSY23/Yin_U004.md#msy23-u004) | Reused affiliated algebra, matrix amplification, faithful support dimensions and equivalence between zero kernel and affiliated invertibility. |
| [Actual character and local scalar recovery](#actual-character-and-local-scalar-recovery) | [Common denominators](../literature/Lin00/Yin_U001.md#bounded-fractions-and-common-denominators) | Accepted simultaneous outer denominators for the finite corrected original tensor identity, without increasing its number of external simple tensors. |
