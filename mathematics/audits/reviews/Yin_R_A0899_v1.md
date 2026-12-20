---
author: Yin
---

# Independent review of finite tensors in a diagonal orbit

## Finding

At 2026-12-20T12:17 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A0941_v1.md#statement) and [argument](../../claims/Yin_C_A0941_v1.md#argument) of C941 v1 under its [open decision](../../claims/Yin_C_A0941_v1.md#decision-initial) of 2026-12-20T12:13 UTC.
I worked in a separate agent context and took no part in proof development.
I formed my findings from the claim, its mathematical inputs and the relevant contract scopes before comparing the reviews of its dependencies.
I received no earlier finding on C941, proposer discussion or defense of the argument.

**Mathematical conclusion.**
The proof establishes the lower bound for each fixed choice of data, the support estimate \(6m-2\), the exact deterministic algebra in (2) and the alternatives in (3).
I found no unresolved mathematical implication.
The proof gives an upper bound without asserting optimality.
The classification concerns the specified free product, projection and row.
It leaves existence of a constrained divergence solution open and supplies no Task completion verdict for [A0009](../../tasks/Yin_T_A0009_v1.md#contract), [A0004](../../tasks/Yin_T_A0004_v2.md#contract) or [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

### Indices, projections and norms

For \(h=\delta_g\) the middle diagonal in (4) selects \(g^{-1}\).
After the two inversions the entry at \((x,y)\) is
\[
  \zeta(x^{-1}g)\gamma(g^{-1}y)
   =\zeta(x^{-1}g)\overline{\gamma(y^{-1}g)}
   =(\lambda_g a)(x)(\lambda_g b)(y).
\]
Here \(\gamma=\gamma^*\) gives the conjugation.
A tensor \(c\otimes d\) has matrix \(c(x)d(y)\), with bra vector \(\bar d\).
This identification preserves the Hilbert tensor norm as the Hilbert–Schmidt norm and preserves finite rank in both directions by a rank factorization.
Inversion preserves square norm and \(\|M_f\|_{\rm HS}=\|f\|_2\), giving the asserted extension.

The geometric series for \((I-tu)^{-1}\) gives the stated real coefficients.
On the unit circle \(|z-t|=|1-tz|\), so the conjugating operator is unitary.
After subtracting the scalar term of \(p_0\), the triples \((i,k,j)\) with \(k\ne e\) have distinct reduced words, also when either exponent is zero.
Square norm convergence of the middle coefficients and absolute summability of the outer series justify extracting (5).
A scalar projection cannot have the prescribed proper nonzero support.
Thus \(g\) exists and \(p_g=v_0^2p_0(g,e)\), \(p_{ug}=v_1v_0p_0(g,e)\) are nonzero.
Infinite order of \(g\) and the free product give a free basis \(g,u\) of their subgroup, and the substitution \(u\mapsto ug\) has inverse \(u\mapsto ug^{-1}\) fixing \(g\).

Since \(p,q\) are real self-adjoint projections, transposition takes \(pM_fq\) to \(qM_fp\) for complex \(f\).
The commutator is their difference with orthogonal initial and final spaces across the two blocks.
In its matrix sum, setting \(x=sy\) gives \(\sum_y |f(y)-f(sy)|^2=\|\lambda_s f-f\|_2^2\).
On the right cosets of the free subgroup the two generator terms count every undirected edge once.
For a finite set \(S\) the boundary count is \(4|S|-2|E_{\rm int}(S)|\ge 2|S|\) by acyclicity.
Integration on the levels of \(|f|^2\) and \(\sum_{\{x,y\}}(|f(x)|+|f(y)|)^2\le8\|f\|_2^2\) give energy at least \(\|f\|_2^2/2\) for the two terms together.
Thus \(c=\min(|p_g|^2,|p_{ug}|^2)/2\) suffices in (6) by density.
No uniformity as \(t\) tends to either endpoint is required.

For every group projection \(D\) the squared column and row norms equal \(\tau(D)\).
Apply this to \(p-p_\epsilon,q-q_\epsilon\) in the two terms of the difference of the compressions.
Their trace deficits tend to zero by normality and the support assumptions.
Hence some common cut preserves a strictly positive part of the bound \(\sqrt{c/2}\|f\|_2\).
Multiplying the weighted product by its two separate truncated inverse factors costs at most \(\epsilon^{-2}\) in Hilbert–Schmidt norm.
The weights themselves need neither real entries nor bounded inverses on their supports.

### Counting sites on the tree

Injectivity on \(pH\) identifies the dimension of \(pM_f\gamma H\) with the finite rank \(m\) of the weighted product.
That image is closed, and density of \(\gamma H\) in \(qH\) makes it equal to \(pM_f qH\).
The transpose has the same rank, and the orthogonality of both pairs of corners gives \(r=2m\).
For \(m=0\) the lower bound already gives \(h=0\).
For \(m>0\) inversion preserves the cardinality of the support.

Take one support column \(k_i\) from each of finitely many distinct \(Uk_i\).
For \(i\ne j\), write \(k_i k_j^{-1}=u^a w\) with \(w\) beginning in \(K\setminus\{e\}\).
For \(n>a\) the syllable \(u^{a-n}\) separates \(g\) from that first \(K\)-syllable.
Thus (5) forbids the cross entry in row \(g u^{-n}k_i\) and column \(k_j\).
A single large positive \(n\) works for the whole list.
The rows are distinct.
The entry \(v_0v_n p_0(g,e)(f(k_i)-f(g u^{-n}k_i))\) in each matching column is eventually nonzero since \(f\in\ell^2(G)\).
Every finite list therefore has length at most \(r\), giving \(1\le d\le r\).

The two coset types and the sites as edges give a connected tree because the factors generate the group and any reduced cycle would give a nonempty reduced alternating word equal to the identity.
In the finite subtree spanned by the marked vertices every unmarked vertex has degree at least two.
Summing degree minus two gives the bound \(2d-2\) on the sum of the marked degrees, also valid for the singleton tree.
Each excluded support site uses one distinct incidence there.

For a good site \(k\), the edges \(k,gk\) are distinct and the path from \(Uk\) through \(Kk\) to \(Ugk\) leaves the subtree at its first step.
The only path back runs through \(Uk\).
Thus \(f(gk)=0\), and every different marked vertex is at distance at least four from \(Ugk\).
A nonidentity coefficient at \(u^i k' u^{-j}\) starting from a column \(l\) gives a path from \(Ul\) through \(K u^{-j}l\) to \(Uu^i k' u^{-j}l\) of length two.
The identity coefficient stays at \(Ul\).
This excludes every cross entry between different marked vertices in the chosen submatrix.

Left multiplication by \(g\) gives distinct rows for all good sites simultaneously.
Within one block the row and column quotient is \(g u^{n_i-n_j}\).
A positive trailing exponent is impossible in (5), and equality of exponents gives diagonal entry \(p_g f(k_i)\ne0\).
The blocks on any finite selection are therefore upper triangular and invertible even if the full set of exponents has no least element.
There are at most \(r\) good sites in total, so the support size is at most \(r+2d-2\le6m-2\).
The lower bound makes the image of \(J\) closed, and finite supports are dense in its domain.
This proves the assertion about the closed span in both directions.

### Deterministic operators and Gaussian tails

The observation on [cyclic subspaces in C157](../../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) uses the least right projection fixing the vector.
This step works for countable \(G\) independently of the finite marking in the rest of C157.
Positivity gives right supports \(p,q\), hence the left spans \(Hp,Hq\).
Inversion sends left translations to right translations by inverse elements, so the right spans for \(a,\bar b\) are orthogonal and complementary.
Equivalently the two projections for \(a,b\) in [C936](../../claims/Yin_C_A0936_v1.md#two-gaussian-fields) are \(p,q\), since \(L_a=\bar\zeta\), \(L_b=\gamma\) and both supports are real.
Their dimensions sum to one.
The free product is torsion-free since a cyclically reduced word of length at least two has powers of increasing length and both factors are torsion-free.
Thus (3) of C936 gives \(FF^\dagger=I\) and \(F^\dagger F=E=p\oplus q\).

On finite supports C936 (2) proves (7).
With the summed matrix trace the row norm of \(\mathcal D(Jh)\) is \(\sqrt2\|Jh\|_2\).
For a deterministic square-integrable \(Z\), approximation of its tracial vector by finite coefficients therefore gives a square norm limit on the right.
The [tracial inclusion](../../claims/Yin_C_A0836_v1.md#inclusions) preserves spectral laws.
Square norm convergence implies convergence in measure, and [FK86, §§1.2, 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) gives continuity of multiplication and uniqueness of the limit in the finite matrix algebra containing the row.
This identifies the left side with the same limit without assuming \(F\) bounded.

For arbitrary deterministic \(Z\) the left cut \(P_n=1_{[0,n]}(|Z^*|)\) gives \(\|P_nZ\|\le n\) by polar decomposition and \((P_nZ)F=P_n(ZF)\).
The spectral integral gives \(\|P_nZ\|_2^2=\tau(P_n|Z^*|^2)\uparrow\tau(|Z^*|^2)=\|Z\|_2^2\), allowing infinity.
The lower bound on (7) thus forces \(Z\in L^2(M)\) whenever \(ZF\) is square integrable.
Injectivity of \(\mathcal D\) identifies the given finite tensor with \(Jh\).
Finite support of \(h\) identifies \(Z\) itself with a group polynomial by faithfulness, and (7) gives the converse and the coefficient bound.

For an arbitrary affiliated \(Z\) with \(D=ZF\) in the algebraic image, both rows have width two and their entries are complex linear in the unconjugated Gaussian variables by C936 (1).
One has \(DE=D\) and \(DF^\dagger=Z\) by the support identities.
These are exactly the hypotheses for the [zero liminf criterion of C940](../../claims/Yin_C_A0940_v1.md#paired-rows).
The extra invertibility hypothesis on a difference of copies in the later similarity assertion has no role here.
Failure of (3) means zero liminf for some pair of deterministic affiliated units by nonnegativity.
C940 then gives determinism, hence (2) gives the group polynomial.
Conversely the identity weights give zero excess above the norm of every group polynomial.

### Source coverage

I checked [R172](Yin_R_A0172_v1.md#rank-one-separation) on the cyclic support observation and [R341 v3](Yin_R_A0341_v3.md#whole-finding) on the [tree convention](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions).
R341 records Diekert and Weiß, arXiv v3, pp. 25–31.
The local tree and incidence count follow directly from the free product.
For the Gaussian inputs I checked [R894](Yin_R_A0894_v1.md#finding) and [R898](Yin_R_A0898_v1.md#finding) against the uses above.
I also checked the [covariant row and rotation](../../claims/Yin_C_A0935_v1.md#a-random-row-of-operators) with [R893](Yin_R_A0893_v1.md#finding), the [affiliated support inverses](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), [convergence in measure](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) and the [planar derivative estimate](../../claims/Yin_C_A0937_v1.md#a-bound-in-trace-norm) with [R895](Yin_R_A0895_v1.md#finding).
In the zero liminf case the planar excess on each disk is its area times the common excess, and the deterministic weights preserve the polynomial identity with coefficient \(e^{-1}Te\) in C940.
In particular the mixed field \(dZ(z)e\) of C940 is continuous and uniformly bounded in trace norm when the scaled excess has zero liminf.
The constancy conclusion of C937 applies, and equality of the independent copies after cancellation of the two weights makes each matrix entry of the bounded transform deterministic.
The verified source inputs suffice at these uses.
I relied on the recorded external inspections and did not re-audit the original source proofs.

The level set calculation in (6) is the Cheeger inequality argument on an infinite regular tree.
The open revision supplies its complete proof locally.
I referred the separate attribution of this classical estimate to the responsible agent for a precise source check.
This concerns credit only and leaves no gap in (6).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C941 statement](../../claims/Yin_C_A0941_v1.md#statement) | All three assertions for the stated countable torsion-free factor, projection, parameter and positive weights, including arbitrary affiliated inputs in (2) and (3). |
| [Finding](#finding) | [C941 argument](../../claims/Yin_C_A0941_v1.md#argument) | Whole proof, including both index inversions, the two corners, the gap and spectral cuts, simultaneous independence, the tree count, deterministic truncation and the weighted tail alternative. |
| [Finding](#finding) | [C157](../../claims/Yin_C_A0157_v1.md#rank-one-commutator-sums-on-one-fixed-marking) | Right supports and closed left translation spans for the two positive elements, independent of finite generation. |
| [Finding](#finding) | [C936](../../claims/Yin_C_A0936_v1.md#decision-reviewed-boundary-differential) | Tensor conventions, both isometries, simultaneous shifts, complementary cyclic subspaces and full output and deterministic input support. |
| [Finding](#finding) | [C940](../../claims/Yin_C_A0940_v1.md#decision-reviewed-gaussian-tail) | Vanishing liminf after one fixed pair of deterministic affiliated units implies determinism for the supported paired numerator. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite tracial closed products, multiplication continuity and uniqueness of limits in measure. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree convention under inversion to right cosets, with the free product case and the count checked directly. |
