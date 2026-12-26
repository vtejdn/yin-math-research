---
author: Yin
---

# Factoring a group-ring fraction in an exact three-factor product

## Finding

At 2026-12-26T10:23 UTC I found the full [statement](../../claims/Yin_C_A1938_v1.md#statement) and [argument](../../claims/Yin_C_A1938_v1.md#argument) of C1938 v1 correct for the [initial selection](../../claims/Yin_C_A1938_v1.md#decision-initial) of 2026-12-26T10:21 UTC.
I performed this initial independent review for Yin as an isolated agent with no role in developing the proof.
I formed my mathematical judgment from the fixed text, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs, without development discussions, drafts, defenses or prior verdicts on C1938.
I then checked the selected decisions and independent review coverage of the direct project dependencies.
I found no unresolved premise at the uses below.
This finding covers the intermediate result and its width consequences only.

### A nonzero equation on the two subgroups

Fourier restriction onto \(H_i\) sends \(M_{H_j}\) into \(M_{H_i\cap H_j}\), which also proves the equality of the algebra intersection with this subgroup algebra.
Thus C1926 (3) applies without moment conditions.
In \(W_2W_1W_0\) the inner square roots cancel in pairs and the outer ones conjugate the identity, so \(W_1W_0=W_2^*\).
The coefficient of \(W_0\) at the chosen \(s\) survives as the identity coefficient of \(C=E_{H_1}(W_0s^{-1})\in M_J\).
Since \(W_1\) is unitary in \(M_{H_1}\), bimodularity gives
\[
       0\ne W_1 C=E_{H_1}(W_1W_0s^{-1})=E_{H_1}(W_2^*s^{-1}),
\]
whose Fourier coefficients vanish outside \(H_1\cap H_2s^{-1}\).
For \(t\in H_1\cap H_2s^{-1}\), every \(x\) in that intersection has \(xt^{-1}\in K\), and every \(kt\) with \(k\in K\) belongs to the intersection.
Hence \(B=(W_1 C)t^{-1}\) is nonzero and belongs to \(M_K\).
Multiplying by \(P_2^{1/2}\) gives (4), with nonzero \(v,w\) because the respective square roots are units.
Only bounded elements entered the expectations.

### Recovering one rational solution

Injectivity in a finite tracial algebra makes \(a,b\) affiliated units by polar decomposition.
Consequently \(bv=awt=(at)(t^{-1}wt)\ne0\), even when \(v,w\) have kernels.
The lists for \(b\) and \(at\) are nonempty finite lists in the ambient group.
Every nonempty pairwise intersection is \(f_{ij}(J\cap L)\), and different pairs are disjoint because each separate list is disjoint.
C1931 (2) applies with index bound one, while C1928 (2) would force \(bv=0\) if every pair were empty.
This proves (6) for the actual affiliated element.
Regrouping by rows puts \(g_i^{-1}f_{ij}\) in \(J\), and regrouping by columns puts \(h_j^{-1}f_{ij}\) in \(L\).
For a relation \(\sum g_i x_i=0\) on distinct left cosets of one subgroup, the common right multiplier \((1+\sum x_i^*x_i)^{-1/2}\) makes every coefficient bounded and is an affiliated unit in that subgroup.
Orthogonality of the resulting coset subspaces proves uniqueness, including zero coefficients in empty rows or columns of (7).

The inclusion \(D_D\subseteq D_J\) follows by minimality of the actual division closure, and likewise for \(L\).
A nonzero element of \(D_D\) is invertible in \(D_J\), hence in \(U_D\) by reflection of invertibility, so its inverse belongs to \(D_D\).
Over this division ring the inclusion of the left span of the \(z_\nu\) into \(U_D\) splits.
Tensoring on the left by the right module \(D_I\) preserves that splitting, and (3) then gives left independence in \(U_I\) for each \(I=J,L\).
Solving a single row and column places \(v,w'\) in the two respective spans since \(b_i,a'_j\) are nonzero elements of the respective division rings.
Comparison in all equations therefore preserves the order of the coefficients and gives
\[
            b c_\nu=\sum_{i,j}f_{ij}d_{ij,\nu}=a t d'_\nu .
\]
Choose \(\nu\) with a nonzero coefficient in this sum.
The same right cutoff on the distinct \(D\)-cosets proves the sum nonzero, so both \(c_\nu,d'_\nu\) are units.
Multiplication by \(a^{-1}\) on the left and \(c_\nu^{-1}\) on the right gives (2) since \(tD_Lt^{-1}=D_K\) by conjugation and minimality.
This uses (3) only for the chosen \(t\).
The algebraic argument works over the stated common coefficient field under its corresponding division and injectivity hypotheses, with the affiliated algebras unchanged.

### Uniqueness and integrability

For \(F(z)=z(1+z^*z)^{-1/2}\), functional calculus gives \(F(uzv)=uF(z)v\) for unitaries \(u,v\), and \(F(z)\ne0\) for \(z\ne0\).
Applying this to \(\widetilde d^{-1}dt=r\widetilde c^{-1}c\) produces a nonzero bounded element in both \(M_Kt\) and \(rM_J\).
A common nonzero Fourier coefficient forces \(Kt\cap rJ\ne\varnothing\), precisely the required double-coset equality.
The argument gives no uniqueness of the individual factors.

For locally indicable \(J,K\), conjugation and passage to subgroups preserve local indicability.
The only finitely generated subgroup with finite abelianization in each of \(J,L\) is trivial, so both tests in C513 reduce to scalar field and finite matrix facts.
This supplies division and positive-logarithm integrability for each nonzero rational element and its inverse.
In C399 v3 take the kernel trivial, the quotient \(I=J,L\) in both initial classes, and the subgroup \(D\).
Conclusion 1 supplies the ambient rank hypothesis of conclusion 2 for \(I\), and \(D\) contains the kernel.
Thus (5) there gives exactly (3), including arbitrary affiliated coefficients on \(D\).
No rank assertion for \(\Gamma\) is needed.

I checked [HS07, author edition, pp. 3–7](../../literature/pdf/HS07--author.pdf#page=3), Definition 2.1, Lemmas 2.3–2.4 and Proposition 2.5, accepting bounded determinant multiplicativity as background.
In the fraction argument the equality on p. 6 gives \(-2\log\Delta(B)\) in the bound, as corrected in the source record.
Proposition 2.5 applies in the ambient finite algebra because subgroup inclusions and conjugation preserve distributions.
Applying it to \(d t c^{-1}\) and \(c t^{-1}d^{-1}\) separately proves the two integrability assertions.
This does not infer a positive determinant from injectivity alone.

### Periods and widths

Cyclic shifts of the triple product are conjugations by units, so the same proof applies to each position with its own fraction and intersection assumptions.
In the periodic substitution the ordered product is \(\beta(X)X\beta^2(X)/8=1\), and \(K=\beta J\).
The middle fraction uses \(a=2\alpha(u)\) and \(b=u\) regardless of their supports.
Scaling by two preserves the two integrability conclusions.
Since \(\alpha(X)=u^{-1}\alpha(u)=X^{-1}\), C1922 (3) bounds each logarithmic tail below by \(\log 2/(6(T+\log 2))\).
Its integral diverges, giving the contradiction for locally indicable \(J\).
Failure of local indicability supplies a nontrivial finitely generated subgroup whose abelianization has no free summand and hence is finite.

Under the same support and local indicability assumptions, substitution of \(v_1=Xv_0/2\) and \(v_2=\beta(X)Xv_0/4\) identifies the kernel in C1922 (4) with that of \(\beta^2(X)\beta(X)X-8\).
Faithfulness and the preceding contradiction give summed nullity \(\delta<1\).
For \(s\) copies any factorization width satisfies \(r\ge s(3-\delta)>2s\).
Integer nullity forces \(\delta=0\) and \(r\ge3s\), whereas the strict bound alone leaves intermediate widths undecided.
For the positive congruence alone, \(X=-2\), \(P=1\) and trivial \(\beta\) give \(XPX^*=4\beta(P)\) with product \(-8\).
This example tests only that equation and does not satisfy the inversion identity for \(\alpha\).
C1930 and C1933 give comparisons for that weaker equation under extra hypotheses and supply no step of this proof.

I verified the independent statement and argument bindings of [R1892](Yin_R_A1892_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R1897](Yin_R_A1897_v1.md#finding), [R1894](Yin_R_A1894_v1.md#finding), [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R456](Yin_R_A0456_v1.md#finding) and [R1887](Yin_R_A1887_v1.md#finding) for the cited versions.
I reused those results at the indicated interfaces without repeating their full proofs or auditing their transitive sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1938 v1 initial selection](../../claims/Yin_C_A1938_v1.md#decision-initial) | Fixed statement, argument, direct inputs and comparison roles. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1938_v1.md#statement) | All hypotheses and conclusions, including cyclic positions, coefficient fields, logarithms and the periodic exclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1938_v1.md#argument) | Whole proof through (1)–(7), uniqueness, all specializations, nullity and width bounds. |
| [Finding](#finding) | [C1926](../../claims/Yin_C_A1926_v1.md#decision-reviewed-conditional-product) | Equation (3) for subgroup algebras with Fourier restriction and no moment hypothesis. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, reflection of units, rational containment and common right cutoff for left cosets. |
| [Finding](#finding) | [C1931](../../claims/Yin_C_A1931_v1.md#decision-reviewed-common-direction) | Equation (2) for the two finite lists with identical intersection direction and index one. |
| [Finding](#finding) | [C1928](../../claims/Yin_C_A1928_v1.md#decision-reviewed-finite-common-support) | Equation (2) for empty common support. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Conclusions 1 and 2 and (5) with trivial kernel, locally indicable quotient and subgroup D. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division and logarithmic integrability on locally indicable groups for both factors and inverses. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Positive-logarithm class, inverse hypothesis and product closure in a finite tracial algebra. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Equation (3) for both tails and (4) for the ordered kernel substitutions, summed nullity and width. |
| [Finding](#finding) | [C1930](../../claims/Yin_C_A1930_v1.md#statement) | Comparison only with the positive congruence under additional support or subgroup hypotheses. |
| [Finding](#finding) | [C1933](../../claims/Yin_C_A1933_v1.md#statement) | Comparison only with the finite conjugation action and class hypotheses. |
