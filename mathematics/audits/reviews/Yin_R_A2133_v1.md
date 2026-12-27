---
author: Yin
---

# Positive singular counts from a relative inverse on double cosets

## Finding

At 2026-12-27T23:34 UTC I independently reviewed for Yin the entire statement and argument of [C2164 v1 as submitted](../../claims/Yin_C_A2164_v1.md#decision-initial).
I worked in an isolated agent context and took no part in developing the proof.
I formed my mathematical judgment from the fixed proposal, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary mathematical inputs before checking the selected decisions and review coverage of the five dependencies.
I received no development discussion, author defense or prior verdict on this proposal.

The proof establishes (2) and the stated logarithmic and power consequences under the respective hypotheses, including for rectangular matrices with nonzero kernel.
The approximation in (1) is a premise about the actual relative inverse.
The result therefore covers a restricted class in A0006.

### Separating the bounded part

For \(A=0\) zero comparison matrices suffice.
Otherwise \(h\le s\), and separating the coefficient labels by \(a_iH\) gives \(|D|_1=|A|_1\) without increasing the number of terms.
Every \(Z_i=A_iT\) is an \(m\)-square matrix in the supported measure closure by left \(H\)-invariance.
In C2161 (5) take common right cut \(q\) by joining the finitely many right projections.
For \(i\ne l\), put \(a=a_i^{-1}a_l\notin H\).
With the pair coloring bound \(d_a\) and \(e_a=|H\cap aHa^{-1}|\), the calculation in C2161 bounds the product of the translated left projections in norm by
\[
  \sqrt{d_a e_a}\big(\sqrt{\mathrm t(p_i)}+\sqrt{\mathrm t(p_l)}\big).
\]
Thus the Gram of addition on their direct sum can be made within \(1/2\) of the identity.
For \(h=1\) addition is already isometric.
Subtracting the bounded pieces from \(F(I-q)\) and applying the bounded left inverse recovers the remaining pieces in the affiliated ring.
Bounded membership gives Fourier support in \(\Omega\) for each \(Z_i(I-q)\).

C2159 (1) applies to \(a_i^{-1}F\) without a support restriction, and the Fourier restriction is an orthogonal projection in trace Hilbert norm.
Consequently \(\|R\|_2^2\le h\,\mathrm t(F)\le hm\), regardless of the coloring bounds.
Restriction commutes with right \(K\)-multiplication because each column coset is preserved.
On \(a_i\Omega\) the difference \(a_i(Z_i-R_i)(I-q)\) is the negative of the restriction of the other summands.
Each shared coset \(zK\) of \(a_i\Omega\) and \(a_l\Omega\) corresponds to a common neighbor \(Kz^{-1}\) of the distinct vertices \(Ha_i^{-1},Ha_l^{-1}\).
There are at most \((h-1)b\) cosets per block.
The discarded term \((Z_i-R_i)q\) has rank at most \(\mathrm t(q)\).
Continuous extraction on the finite coset list as in C2161 (8) gives (3) with at most \(mh(h-1)b\) input coordinates of \(J\).
An empty list simply gives \(Z=R\).

### The equations and their outputs

Write \(e_N=\mathbf1_{[0,N]}(|Y|)\) in the column algebra over \(K\).
The projections increase to the identity and \(Y e_N\) is bounded.
Splitting \(LJ\) into distinct left \(K\)-cosets gives coefficient outputs on \(Y e_N\) whose squared norms sum to \(\|(F-LR)e_N\|_2^2\), bounded by \((\sqrt m+\sqrt h\,\|R\|_2)^2\).
For each output \(W\) the cut \(W e_N\) converges in measure to \(W\).
The strict count comparison in C2159 and integration against \(2u\,du\) give lower semicontinuity of the squared norm.
Indeed one first bounds the count at \(u+\epsilon\) by the lower limit at \(u\) and then lets \(\epsilon\downarrow0\).
The same argument applies to the remaining rows of \(C\).
Vanishing of the coefficient equations implies vanishing of the original output after bounded cuts of any kernel column and hence in measure.

In the abelian case the selected columns \(D'\) have full column rank almost everywhere on the torus of the finitely generated support subgroup, by a nonzero minor.
All remaining columns lie in their span there by the field relations.
The fiber projection onto that span is \(D'((D')^*D')^{-1}(D')^*\).
Thus \(pP\) has the stated integral form, with \(p\) invertible in \(U_H\) and hence cancellable on the left over \(U_G\).
Bounded matrix sizes and at most \(s\) terms in \(D\) bound the number of determinant and cofactor terms independently of their coefficients.
Their absolute sums are \(B^{O(1)}\).
The coset calculation applied to \(pPJ\) now has output \(-pPR\) of the required size, with \(p=1\) for an empty column basis.

### The lower bound for the Gram matrix

In the second case any finite subgroup of \(H\) meets its locally indicable subgroup trivially and therefore has order at most \(j\).
There are at most \(j\) first factors per input coordinate of \(J\), counting the elements of each \(L_g\).
C2162 (5) takes an arbitrary integral \(D\) and a list of single-label columns, here \(v_a\ell\).
Its coordinate estimate uses a rank drop on a finite direct power and C1271 (2), with no full-rank requirement on \(D\).

For a basis of \(l>0\) projected columns \(f_1,\ldots,f_l\) let \(G_f\) be their scalar Gram matrix and \(w\) the alternating sum on the unprojected inputs.
The complement of the closed image of \(U\) is the intersection of the adjoint kernels for all slots, with commuting projections of product \(Q=P^{\otimes l}\).
By expansion over pairs of permutations,
\[
   \delta^2=\|Qw\|_2^2=l!\det G_f>0.
\]
Thus \(X=[U,w]\) has strictly larger rank than \(U\).
A product of \(l\) copies of the locally indicable subgroup is locally indicable by projecting any nontrivial finitely generated subgroup to a nontrivial factor image.
Its index \(q'\) in \(H^l\) is at most \(j^l\).
On coset coordinates the summed rank multiplies by \(q'\) by right translation of the diagonal traces.
Complex rank integrality there gives \(\operatorname{rk}X-\operatorname{rk}U\ge j^{-l}\).

The matrix \([U,(I-Q)w]\) has rank \(\operatorname{rk}U\) and differs from \(X\) by a column of squared trace Hilbert norm \(\delta^2\).
At \(a=\sqrt{2j^l}\,\delta\) the strict count of this difference is at most \(1/(2j^l)\).
Discarding the part above \(a\) together with \([U,(I-Q)w]\) leaves norm at most \(a\), so
\[
 b_X(a)\ge\operatorname{rk}X-\operatorname{rk}U-1/(2j^l)\ge 1/(2j^l).
\]
At fixed \(m,n,s,b,j\) the bound on \(l\) gives uniform dimensions, term counts and an index bound for C1271 (3).
The absolute coefficient sum of \(X\) is at most a fixed multiple of \(B\) by the slot construction and the \(l!\) unit terms of \(w\).
The positive logarithmic integral is \(O(\log B)\), so (3) there bounds the integral of the negative part by \(O(\log B)\) as well.
For \(a<1\) this last integral is at least \(\log(1/a)/(2j^l)\), giving \(\delta\ge B^{-O(1)}\), also immediate for \(a\ge1\).
Since \(\operatorname{Tr}G_f\le l\), the least eigenvalue is at least \(\delta^2/(l!\,l^{l-1})\).

### The tensor norm and integral coefficients

For one double coset, write \(f_a'=Pv_a\) and let \(y_a\) denote the bounded right factors after the cut and absorption of the \(K\)-labels.
At \((u,v)\in H\times K\) the array in C2162 is
\[
   \sum_{a}\sum_{\ell\in L_g}
   \widehat{f_a'}(u\ell^{-1})\,\widehat y_a(g^{-1}\ell g v).
\]
These are precisely the decompositions of \(ugv\) in the convolution \(\sum_a f_a' g y_a\).
Each point has \(|L_g|\) preimages, so the squared array norm is \(|L_g|\) times the squared output norm.
For an expansion \(\sum_i f_i\otimes z_i\) the same squared norm is at least \(\lambda_{\min}(G_f)\sum_i\|z_i\|_2^2\) by applying the scalar Gram bound at each coordinate of the second factor.
The \(z_i\) are the coefficient equation outputs.
A zero span contributes no equations and its tensor vanishes.
Distinct double cosets are orthogonal on the bounded cuts.
Summing also over columns therefore bounds the squared norms of this part of \(CY e_N\) by \(B^{O(1)}\|PR e_N\|_2^2\), since \(PJY=-PR\).
Passage to the limit proves (4), with the kernel implication following from the vanishing tensor on each cut.

The bounded list of algebraic coordinates has bounded degrees and polynomial heights by C2162 (5).
Its companion matrices split by evaluation at all roots.
The nonzero squared Vandermonde determinant has polynomially bounded denominator, so each change of basis and its inverse have norm at most \(B^{O(1)}\).
The tensor product includes the actual \(C\) among the direct summands even for algebraically dependent coordinates.
The fixed number of denominators can be cleared with a multiplier of size \(B^{O(1)}\), giving the claimed integral budgets.
For the direct sum \(V\) and the cleared matrix \(C_0=S_1 V S_2\), the invertible multipliers preserve rank and the strict upper count at \(\|S_1\|\|S_2\|t\) is at most that of \(V\) at \(t\).
Subtracting from the common rank yields \(b_C(t)\le b_V(t)\le b_{C_0}(B^{O(1)}t)\) even for a singular chosen block.

### Reconstruction, endpoints and transfers

For \(Y_0=(I-C^\dagger C)Y\), equation (4) gives \(DD^\dagger JY_0=JY_0\) and \(AD^\dagger JY_0=LJY_0=0\).
Since \(Q_0=A^\dagger A\), this gives \(Q_0D^\dagger JY_0=0\).
Also \(Q_0 D^\dagger D=Q_0\) by \(\ker D\subseteq\ker A\).
Consequently
\[
  T=Q_0D^\dagger DT=Q_0D^\dagger(R+JC^\dagger CY),
\]
which is precisely (5) in the affiliated ring.

Put \(W=\binom R{CY}\) and take \(B^{c'}\ge\|W\|_2\).
At \(0<u<1\) the rank cost above \(B^{c'}/u\) for \(W\) is at most \(u^2\).
Both relative inverses cut at \(1/u\) cost together at most \(b_D(u)+b_C(u)\) by polar decomposition on the supports.
Telescoping preserves this sum of rank bounds because each product has rank at most that of its discarded factor.
The remaining product has norm at most \(\|[I,J]\|B^{c'}/u^3\).
Increase \(c\) to absorb this constant and the integral comparison above.
The strict count for \(T\) above \(B^c/u^3\) counts the singular values of \(A\) in \((0,u^3/B^c)\).
As \(u\downarrow t\) these intervals decrease to \((0,t^3/B^c]\), and both comparison counts decrease to their values at \(t\) and \(B^ct\).
This gives (2) also at atoms.

With \(I_X=\int_0^1 b_X(v)\,dv/v\), the two threshold substitutions give
\[
 I_A\le 3(I_D+I_{C_0})+\tfrac32+
   c\big(\operatorname{rk}A+3\operatorname{rk}C_0\big)\log B .
\]
The term \(3/2\) comes from integrating the second moment error.
The positive logarithmic parts are \(O(\log B)\).
C1271 (3) bounds \(I_D\) and, under the extra index bound on \(K\), \(I_{C_0}\) by \(O(\log B)\).
For general \(K\) use the relevant individual or uniform lower bound after zero padding, which preserves the positive singular law.
At fixed \(|A|_1\) the actual support size is at most \(|A|_1\), so the output budgets are uniform with the other parameters fixed.

In the abelian power case take a nonzero minor of generic rank \(r>0\) of each comparison matrix.
It has full rank almost everywhere, and compression on both sides cannot increase the \(r\)-th singular value.
Hence a positive singular value at most \(v\) forces the determinant modulus of this minor to be at most \(v\) times the matrix norm bound to power \(r-1\).
The collected minor has bounded term count and a coefficient of modulus at least one.
The sublevel bound used in C2161 thus gives a uniform positive power, with the monomial case immediate and zero rank contributing nothing.
If the two exponents are \(\alpha,\beta\), substituting \(t=(B^c x)^{1/3}\) in (2) gives exponent \(\min(\alpha,\beta,2)/3\) near zero.
The remaining range is bounded by the rank.

### Source coverage

I found the sources sufficient for these uses.
I checked the selected decisions against the relevant arguments and independent findings in [R2130](Yin_R_A2130_v1.md#finding), [R2131](Yin_R_A2131_v1.md#finding), [R2128](Yin_R_A2128_v1.md#finding), [R1222](Yin_R_A1222_v1.md#finding) and [R1830](Yin_R_A1830_v1.md#finding).
I accepted the finite-trace topology in [FK86, §§1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) and complex rank integrality in [JZLA20, arXiv:1810.12135v4, Corollary 6.2](../literature/JZLA20/Yin_U001.md#atiyah-proof) at their recorded scopes.
I did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2164 v1 statement](../../claims/Yin_C_A2164_v1.md#statement) | Both alternatives on H, the graph and relative inverse hypotheses, all rectangular ranks, (2), uniform budgets and each transfer. |
| [Finding](#finding) | [C2164 v1 argument](../../claims/Yin_C_A2164_v1.md#argument) | Whole argument including (3)–(5), the Gram lower bound, tensor norm, integral realization, kernel elimination, endpoint and logarithmic and power estimates. |
| [Finding](#finding) | [C2161 v1](../../claims/Yin_C_A2161_v1.md#decision-reviewed-inverse-equations) | Graph conditions, cuts and separation in (5)–(8), coset splitting, abelian clearing, endpoint and sparse minor estimates. |
| [Finding](#finding) | [C2162 v1](../../claims/Yin_C_A2162_v1.md#decision-reviewed-nonabelian-equations) | Arbitrary matrix in (5), direct power rank gap, coefficient equations in (6)–(7) and integral realization by all root choices. |
| [Finding](#finding) | [C2159 v1](../../claims/Yin_C_A2159_v1.md#decision-reviewed-double-coset-multipliers) | Fourier restriction on arbitrary bounded inputs in (1), subgroup multiplications, extraction on supported sums and strict count limits. |
| [Finding](#finding) | [C1271 v1](../../claims/Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | Estimate (3) for bounded support integral rectangles on subgroups and direct powers, and (2) as used for coordinates in C2162. |
| [Finding](#finding) | [C1867 v1](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Strict counts after rank and norm truncations, multiplication on both sides and reciprocal singular values on the two supports. |
