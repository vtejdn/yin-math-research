---
author: Yin
---

# Independent review of the mean bound and the strict gap for tensor intersections

## Finding

At 2026-12-26T08:05 UTC I reviewed the full [C1923 v1 submission](../../claims/Yin_C_A1923_v1.md#decision-initial) of 2026-12-26T08:00 UTC for Yin.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed mathematical inputs and review instructions without development dialogue, drafts, defenses or prior conclusions on C1923.
I formed my findings from the statement, argument, [Task contract](../../tasks/Yin_T_A0003_v3.md#contract) and mathematical passages used in the proof.
I then checked the six specified dependency decisions against their selected findings and bindings at the scopes below.

**The argument proves the sharp mean estimate and the strict improvement for long tensor arrays under the stated approximation hypothesis.**
The improvement is uniform in the sizes of the approximating matrices and in the opposite tracial algebras.
The group application uses the canonical group trace.
The permutation calculation establishes the indicated limitation of the rank estimate.
General smaller gaps and the deletion question of A0003 remain open here.

### The mean and the quantifiers

In the diagonal inclusion into the equally weighted direct sum, matrix ranks agree after dividing the common trace by \(k\).
The zero algebra would give the inequality immediately.
For a projection the objective in [C984](../../claims/Yin_C_A0984_v1.md#conditional-spectral-projections) has zero as its sole optimizer above level one.
Thus \(D\) is a contraction, and equality on the closed upper cuts gives \(\int_0^1\alpha(W_t)\,dt=\mathrm t(D^2)\) in the original trace.
The trial bound at every \(Q_j\) bounds the mean by \(\int_0^1\beta(W_t)\,dt\).
The two intersections in \(W\) have join below \(W\) and meet \(C_i\wedge W\le WC_iW\).
Consequently the mean minus \(d\) is at most \(\mathrm t(D-D^2+CD-C)\).
Cyclicity justifies the completion of the square in the proof of (1) without requiring \(C\) and \(D\) to commute, and \(\mathrm t((I-C)^2)\le k-d\).
For \(d<k\), two distinct nonzero binary linear forms are independent under uniform measure, giving excess \((1-1/n)(k-d)/4\) for \(n=2^m-1\).
Identities cover \(d=k\).

Normal inclusions preserve the meets in the finite product of all factors.
For either margin the off-diagonal lower bound forces \(d\le k/n+4(1-1/n)\xi\).
At fixed \(s\) one may make this less than \(1/(32s)\) for arbitrarily large lengths, retaining at least half the indices with diagonals below \(1/(16s)\).
Taking also \(\xi\le1/(2s)\) leaves room for the error \(1/(32s)\) in each entry.
After transposition if needed, a single approximant for each retained column works against all retained rows.
This reduction only uses the absolute off-diagonal lower bound after thinning, so both orientations give the same contradiction.

### Scalar tests and the amplified trace

For a plane of dimension \(l\), the complementary ranks sum to \(2l-e_i(L)-f_j(L)\).
On the diagonal this sum is at least \(l-b_{ii}\) by the dimension formula inside the projection on \(L\).
The [separation bound](../../claims/Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations) applies to the two linear contraction matrices separately, in sizes fixed by \(k,l\), including rank threshold zero.
Rounding the two ranks upwards on a violation gives sum below \(l-3/(4s)\).
Conversely, a solution for a threshold sum at most \(l-1/(2s)\) gives sum at most \(l-1/(4s)\), impossible on the diagonal.
The contraction minors in the [incidence argument](../../claims/Yin_C_A0541_v1.md#a-finite-dimensional-test-for-free-intersections) force a nonzero solution to represent an actual \(l\)-plane.
Projective elimination gives finitely many polynomials in separate row and column coefficient tuples with degrees and tuple lengths bounded in terms of \(k,s\).
Their monomial expansions bound the ranks uniformly.
This uses no free formula for a tensor meet.
On a homogeneous subset for the two ordered violation bits, either positive bit makes each array triangular.
Its nonzero diagonal entries then number at most its rank.
Taking the subset longer than the sum of those bounds forces both bits to vanish, giving (3).

For \(v>0\), the largest amplified optimizer is fixed by all unitaries on \(V\).
It therefore has form \(L\otimes V\), and the normalized objective there is exactly \(e_i(L)-t\dim L\).
Comparison with every amplified scalar optimizer identifies \(L=L_t\), including at ties.
Multiplying the trial bound by \(v\) gives
\[
 m_i(U)\le\int_0^1\dim(U\cap(L_t\otimes V))\,dt
 \le\operatorname{Tr}((D_i\otimes I_V)\pi_U).
\]
In particular \(m_i(F_j)=d_jb_{ij}\).
Applying (3) inside the first integral for \(j\ne i\) and using equality at \(L_t\) gives \(k/4-1/s\le\operatorname{Tr}(D_i-D_i^2)+1/s\).
Hence \(\operatorname{Tr}((D_i-I/2)^2)\le 2/s\).
Replacing \(D_i\) by \(I/2\) in the upper trace bound changes that bound by at most \(\sqrt{2v/s}\sqrt{kv}=\epsilon v/2\) by Cauchy–Schwarz.
This yields the lower defect estimate in (4), while \(|e_i(H)-k/2|\le\epsilon/2\) follows from the trace identity at \(H\).
Now (3) at \(H\) bounds \(f_j(H)\) from above, and \(k/4-1/s\le f_j(H)/2+\epsilon\) supplies the uniform lower bound.
In (5) dropping the diagonal contribution to the mean of \(m_i(F_j)/d_j\) leaves at least \((1-1/s)(k/4-1/s)\).

### An endomorphism algebra from small subspaces

The intersection defining \(m_i\) preserves meets and sends a sum to a space containing the closed sum of the two intersections.
This proves submodularity of the defects.
For \(I_H\otimes T\) the kernel on the intersection is exactly the intersection over \(U\cap(H\otimes\ker T)\), and its closed image lies in the intersection for \(TU\).
Additivity of trace dimension on kernel and closed image yields (6).
On a full inverse image splitting off \(\ker T\) gives equality because the remaining coefficient map is invertible onto its image.
This also gives invariance under coefficient isomorphisms and enlargement of the ambient space.
The quotient \(U\to U/U_0\) on the same intersections bounds the increase of \(m_i\) by \(\dim(U/U_0)\), giving (7).

Under \(H\otimes H^*=\operatorname{End}(H)\), evaluation at \(w\) acts by \(I_H\otimes T_w\).
In forming its inverse image of \(U\cap K\), the two terms \(\delta(K)\) and \(-\delta(U+K)\) cost at most \(k\epsilon\) each and the full kernel costs at most \(k\epsilon\).
At most \(k^2\) strict drops suffice to impose all the requirements.
Each further intersection costs at most another \(k\epsilon\) from the sum in the submodular inequality, verifying (8).
If there is no drop, the full-space bound suffices.

For a witness \(w\in Q\) with \(Xw\notin Q\), the space \(Q_0\) contains \(w\) and fails invariance, hence has \(\delta(Q_0)>\theta\).
The quotient by its coefficient support \(\operatorname{im}T_w\) reduces the defect by more than \(\theta\) by (6).
The map from \((Q+XQ)/Q\) onto \((\overline Q+X\overline Q)/\overline Q\) has kernel of dimension at most \(k\dim\operatorname{im}T_w\).
The final defect is at least \(-\epsilon v\), so summing the losses gives (9).
A basis of \(R\) now gives the factor \(k^4\) in (10), and \(\theta=\sqrt{\epsilon}\) makes the normalized growth tend uniformly to zero.

Choose a row with \(\delta_i(R)\le\delta(R)\).
The kernel of evaluation on \(R\) has defect at least \(-k\epsilon\), as does each intersection of the preceding sum with the next \(Rw\), since the latter intersection uses at most \(k\) coefficient dimensions.
Thus every added summand costs at most \(\delta_i(R)+2k\epsilon\), a nonnegative upper bound even when \(\delta_i(R)<0\).
With at most \(kd_i\) summands, (8) gives \(\limsup\delta_i(RF_i)/d_i\le0\).
Since \(I\in R\), (7) and (10) instead give the same limit as for \(\delta_i(F_i)/d_i=f_i(H)/2-b_{ii}\), namely \(k/4>0\).
All errors are uniform in the chosen row and its corresponding column dimension.

### Finite sections and the permutation count

Taking left supports of matrix approximants works by continuity of relative inversion in [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits).
Tensoring preserves the rank error and intersecting with the kernel of the difference bounds the loss of meet trace in both directions.
For a projection in the regular closure, the [coordinate construction](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) represents it by the left support of \(A\pi_{\ker B}\).
Normal inclusion preserves this support after adding the row factor.
On affiliated columns every element in the meet lifts to \(\ker B\) and its lift satisfies \((I-P_i)A x=0\).
The kernel of the coordinate map \(x\mapsto Ax\) on this constrained module is \(\ker B\cap\ker A\).
This verifies the order of subtraction of the two nullities even for a nonclosed Hilbert space image.

The [row section comparison](../../claims/Yin_C_A1474_v1.md#a-whole-row-section) motivates the input restriction, whose extension to arbitrary row coefficients can be checked directly.
The compression of the full initial support is a positive contraction vanishing on \(\ker Z_F\), and the compressed full final projection is the identity on the closed image of \(Z_F\).
These give the two order bounds on the respective finite coordinate spaces.
Right translation makes each global diagonal constant in the group variable, giving factors \(|F|\) and \(|SF|\) with the canonical group trace.
Both stacks have all input coordinates on \(F\), so dividing their nullities by \(|F|\) gives the claimed limits by the left Følner condition.
One set \(S\) works for the finite row list, and \(A\ker B_F\) is independent of the row.
The lower blocks vanish outside \(F\), so the finite subtraction computes the meet traces for the same finite projection against all the rows.

Finally \(X_{ij}\) has input dimension \(a_i d_j e_i(H)\) and kernel dimension \(a_i d_j b_{ij}\).
Reordering factors after the permutation pairs each inclusion with its assigned quotient, including when indices repeat.
Injectivity on equal labels and multiplicativity of rank give the product bound.
In the auxiliary matrix identity the diagonal entry at a basis word retains precisely its stabilizer.
The probability that \(\sigma\) fixes a uniform word is \(k^{c(\sigma)-m}\), at most \(k^{-|\operatorname{supp}\sigma|/2}\).
If every \(q_i\ge k^{-1/2}\), this is at most \(u_\sigma\) even after equal labels remove factors.
Averaging rank subadditivity over the words gives the same inequality without the array, which explains the limitation at every degree.

### Scope of the prerequisite checks

The selected independent findings cover the spectral cuts in [R942](Yin_R_A0942_v1.md#lattice-and-spectral-cuts), [separation](Yin_R_A0484_v1.md#uniform-separation) and [incidence](Yin_R_A0484_v1.md#free-intersections) in R484, and [rank loss](Yin_R_A1883_v1.md#rank-loss-and-integration) and [finite colorings](Yin_R_A1883_v1.md#quantization-and-counting) in R1883.
I also checked [R359](Yin_R_A0359_v1.md#rank-limits-and-extrema), [R172 v2](Yin_R_A0172_v2.md#relative-inverses-coordinates-and-tensor-relations) and [R1431](Yin_R_A1431_v1.md#the-two-traces) for the group and section inputs.
I found no unresolved dependency at these uses.
This review takes the established source inputs of those arguments at their recorded scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1923 v1 input](../../claims/Yin_C_A1923_v1.md#decision-initial) | Mathematical inputs of 2026-12-26T08:00 UTC. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1923_v1.md#statement) | Mean bound and sharpness, both margins and either approximable side, amenable group case and permutation limitation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1923_v1.md#argument) | Whole proof through (1)–(10), including uniformity, the invariant subspaces, finite sections and every tensor degree. |
| [Finding](#finding) | [C984 v1](../../claims/Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | Largest optimizers, closed levels and the trial inequalities (1)–(3) for the direct sum, scalar and amplified inclusions. |
| [Finding](#finding) | [C541 v1](../../claims/Yin_C_A0541_v1.md#decision-reviewed-central-descent) | Uniform rank separation, contraction minors and projective elimination on scalar subspaces. |
| [Finding](#finding) | [C1918 v1](../../claims/Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | Finite homogeneous subsets and stability of meet traces under rank perturbation. |
| [Finding](#finding) | [C417 v1](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity of relative inverses and approximation by projections over the regular closure. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite group-ring equations, coordinate images on affiliated columns and the associated supports. |
| [Finding](#finding) | [C1474 v1](../../claims/Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | Section method and the two traces, with the input restriction for arbitrary finite tracial coefficients verified in C1923. |
