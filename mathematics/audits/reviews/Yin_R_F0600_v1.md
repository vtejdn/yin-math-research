---
author: Yin
---

# Independent review of the affine edge criterion with omitted variables

<a id="finding"></a>
## Finding on the fixed argument

At 2026-12-26T12:04 UTC an isolated agent working for Yin reviewed the complete [statement](../../claims/Yin_C_F0596_v1.md#statement) and [argument](../../claims/Yin_C_F0596_v1.md#argument) of the offsets candidate.
The reviewer had no part in developing the proof and read the candidate, its specified mathematical inputs and the relevant Task question without proposer discussions, defenses or prior review findings.

**The proof is valid.**
It establishes the equivalence, uniqueness up to scalar, invertibility of each nonzero solution, generic nullity one in the singular case and absence of nonzero constant linear relations on the generic kernel vector.
I found no remaining gap for the stated complex offsets, present nonzero multipliers, at most \(n/20\) omissions and \(n\ge100(q+1)^6\).
The result extends the range of allowed entries at this larger size threshold.
Its contribution to the rational denominator question is a finite algebraic criterion for a strictly expanding block.
The review makes no conclusion about probabilities, convergence or Task completion.

### Comparing solutions with a bounded symmetric part

Write \(W=\sum_j\operatorname{ran}B_j\).
If \(W\) were proper, \(D^{-1}W\) would have dimension at least \(\dim W>0\) and its joint image would lie in \(W\), contradicting strict expansion or fullness.
Replacing \(D\) by any element of \(D+\mathcal B\) preserves the joint image of each subspace.
Strict expansion also persists over the rational function field \(F\).
A basis witnessing failure in dimension \(s\) would specialize with one basis minor of order \(s\) still nonzero and all joint image minors of order \(s+1\) still zero.

For \(P_i=S_iB_j\) at fixed color, a third site \(b\) gives \(P_i=(a_{ib,j}/a_{lb,j})P_l\).
The direct equation then fixes a common transpose sign whenever this color can be nonzero.
Thus \(\mathcal A\) is independent of the site and closed under transpose, and a zero site forces the zero family.
Each functional annihilating \(\mathcal A\) sends the defect blockwise to a diagonal matrix of rank at most \(q^2\cdot 2q^2\), by restricting to pairs of internal coordinates and summing.
A basis of the annihilator therefore excludes at most \(2q^6\) sites, including the case of an empty basis.
At a remaining site the symmetric projection retains just the symmetric generators of \(\mathcal A\).
Subtracting half the represented defect from \(S_i D_i\) produces a skew product with a shifted drift.
That drift and all the \(B_j\) send \(\ker S_i^{\mathsf T}\) into \(\ker S_i\), of equal dimension.
Expansion forces invertibility for a nonzero family, and the common joint range of the products propagates it to every site.

For two such families put \(L=S_i'S_i^{-1}\) at one site.
The same color ratios yield \(S_l'=L S_l\) everywhere since \(W=\mathbb C^q\).
The common signs cancel the off-diagonal blocks of \(H(S')-(I_I\otimes L)H(S)\).
Rank at most \(4q^2<|I|\) leaves a zero diagonal block, so the intertwining relation there holds for the actual drift as well as the noises.
If \(L\) were nonscalar, any eigenspace of \(L^{\mathsf T}\) would be nonzero and proper.
Each \(S_l A\) for \(A=D_l,B_1,\ldots,B_g\) maps it into the corresponding eigenspace of \(L\), of the same dimension by invariance of rank under transpose.
This contradicts strict expansion because \(S_l\) is invertible.
This comparison requires no closure of the rank bound under addition.
Over \(F\), one can specialize away from the zero sets of all denominators, specified nonzero entries and any minor witnessing nonproportionality.
Rank upper bounds and singularities persist by vanishing minors.
A single nonzero specialization is itself a constant solution of the same restricted equations with the same bound, so comparison over \(F\) gives one common scalar.

### Free coordinates and the omitted variables

For \(N=|\mathcal P|\), the free entries of \(x\) give injectivity of \(d(t,x)\) on \(F^{N+r}\).
Thus \(dt\) embeds \(\ker dx\) into \(\ker A_x\), and surjectivity of \(dt\) on the full domain gives the left kernel inclusion in (3).
In the full edge map at the same \(x\), a functional on \(V^n\) killing the image is determined by its rows at \(s\) reference sites.
Indeed, (4) gives each other row on the spanning list \(B_jx_l\) with \(l\) a reference site, leaving at most \(sb\) parameters.
Deleting one column per omission loses at most \(n/20\) in rank and requires no kernel equation for an augmented pencil.
Differentiating each nonreference column in the reference basis adds at most \(s\) independent rows per column beyond the \(sq\) reference rows.
As \(DU\subseteq V\), a proper \(U\) would give \(19n/20+r\le s(q-s)+sb\le2q^2\), impossible.
Thus \(s=b=q\), giving \(a\le q^2+n/20-r\).
A deficient span on the \(N_0\) sites without incident omissions would force
\[
 a\ge(q-s_0)(N_0-s_0)\ge N_0-q^2>q^2+n/20.
\]
Thus one can choose \(q\) independent reference columns with every color present on their incident edges, giving \(c\le q^2\) and \(a\le c-r\).

After solving for nonreference rows, each scalar constraint uses at most two further sites.
Selecting independent constraints over \(F\) preserves their rank over the subfield generated by the selected coordinates, where elimination gives the required basis.
Each added deficient singleton or pair increases the differential deficit by at least one.
Including all endpoints first leaves at least \(9n/10-q-4q^2>4q^6+3\) outside sites after enlargement.
The differentials of coefficients in \(\mathbb C(x_E)\) vanish modulo the rows of \(dx_E\).
Independence of the tested differentials modulo those rows would force all partial derivatives of a relation of least total degree to vanish at the tested columns.
In characteristic zero some such derivative is a nonzero polynomial of smaller degree, contradicting minimality.
This permits coefficient comparison on the chosen basis before taking arbitrary \(F\)-linear combinations.
Every edge from \(I\) to \(E\) is complete, so (6) and \(W=\mathbb C^q\) prove injectivity of \(v\mapsto S(v)\).

### The gradient and restoration

Put \(Y=dx_I(\ker dx_E)\).
Projecting the image of \(dx\) onto its \(E\)-coordinates gives \(\dim Y=q|I|-a+a_E\).
Differentiating the constant-term identity on each basis vector gives both cross terms in (7), since only \(x_I\) and \(z_I^k\) vary there.
Thus \(\operatorname{im}G\subseteq Y^\circ\) and \(\dim\ker G\ge r+a_E\).
For an actual left kernel vector, (6) replaces each variable contribution by the negative of the corresponding term of \(S((M-M^0)x)_I\), giving \(Gv=0\).

If \(Gv\) is constant, intersecting \(\ker dx_E\) with \(\ker dv\) decreases the dimension of its image under \(dx_I\) by at most \(c\).
On this intersection the differential of (7) is \(H(S)dx_I\), even when \(v\) depends on every parameter.
Hence \(\operatorname{rank}H(S)\le a-a_E+c\le2q^2\).
Injectivity and pairwise proportionality force \(1\ge\dim\ker G\ge r+a_E\), giving \(r=1\), \(a_E=0\) and \(\operatorname{rank}G=c-1=a\).
The same comparison with a nonzero kernel element forces any \(v\) with constant \(Gv\) into \(\ker G\).
Now \(Y^\circ=\operatorname{im}G\) contains no nonzero constant column.
Differentiating a constant relation on \(x\) eliminates its \(I\)-part by this equality and its \(E\)-part by full row rank of \(dx_E\).

Writing the outside family as \(\gamma\) times its nonzero specialization, divide the left kernel vector by \(\gamma\) to make those matrices constant.
For each \(l\in E\), (6) gives \(B_j^{\mathsf T}z_l=-a_{il,j}^{-1}S_i B_j x_l\) for all colors at one outside \(i\).
A constant left inverse recovers \(z_l=S_l^{\mathsf T}x_l\).
Full differential rank on \(E\) and independence modulo its rows give pair independence throughout, so (4) enforces (2) exactly where variables occur.
The remaining constant defect kills \(x\) and therefore vanishes row by row, including at omitted positions.
There are at least \(9n/10\) sites without incident omissions.
Restriction of solutions of (1) to these sites is injective by the pair equations and the noise image span.
The signed transpose products there have full joint range for a nonzero solution, forcing invertibility also at every excluded site.
The full solution space thus has dimension at most one.
Even rank of the resulting alternating matrix proves singularity in odd order, and in the converse direction forces \(qn-1\) even.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Affine criterion](../../claims/Yin_C_F0596_v1.md#statement) | All hypotheses and conclusions, including uniqueness, generic nullity and constant rows. |
| [Finding](#finding) | [Rank comparison](../../claims/Yin_C_F0596_v1.md#argument) | Whole argument, including bounded-rank uniqueness, specialization, global restriction and sufficiency. |
| [Finding](#finding) | [Reference sites](../../claims/Yin_C_F0596_v1.md#incidence) | Differential ranks, size estimates, omitted endpoints, basis selection and equations (3)–(6). |
| [Finding](#finding) | [Constant gradients](../../claims/Yin_C_F0596_v1.md#gradient) | Both differentiations, equality of annihilators and exclusion of constant relations in (7)–(10). |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0596_v1.md#restoration) | Full alternating identity, missing positions, invertibility and parity. |
| [Finding](#finding) | [Expansion](../../claims/Yin_C_F0424_v1.md#statement) | Definition, fullness and joint image of the noises. |
| [Finding](#finding) | [Complete case](../../claims/Yin_C_F0595_v1.md#statement) | Comparison with the homogeneous off-diagonal model and its size bound. |
| [Finding](#finding) | [Three sites](../../claims/Yin_C_F0595_v1.md#argument) | Noise span, specialization, color ratios, signs and alternating rank. |
| [Finding](#finding) | [Kernel differentials](../../claims/Yin_C_F0595_v1.md#first) | Free coordinates, differential inequalities and reference-site rank bound. |
| [Finding](#finding) | [Site selection](../../claims/Yin_C_F0595_v1.md#parameters) | Rational basis, differential enlargement and least-degree independence argument. |
| [Finding](#finding) | [Denominator question](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of finite-dimensional well-posedness only. |
