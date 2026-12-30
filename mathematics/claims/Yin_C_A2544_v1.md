---
author: Yin
---

# Both ends of the singular law and growth of translates in a scalar transfer

On 30 December 2026 UTC for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract) I asked an investigating agent for a fresh test on the shared obstruction of [S49](../strategies/Yin_S_A0049.md#central-obstruction-and-key-open-points).
That investigation gave the growth, quotient, two-band and translated space tests through (11).
I checked these and added the estimate using all rows after (1) and the argument through (14) for powers of the free group element.

## Statement

I claim the bounds (1)–(3) from the upper end of a component, (4)–(7) for the cubic covers and their comparison matrices, and (8)–(14) on translates, with the hypotheses of each given below.
For (12) the sets of allowed coefficients can have arbitrarily many powers even after taking a quotient by a power.
In particular the bound in (14) applies to the actual classes in the scalar test without an integer rank assumption.

I tested whether the loss in the large matrices of [C1222](Yin_C_A1222_v1.md#statement) could pass to fixed size through a small part of their regular representation.
On the [cubic covers of C1484](Yin_C_A1484_v1.md#prescribing-the-logarithms), each replacement of an edge supplies a trial vector at the *upper* end as well.
Keeping just two bands of the spectrum forces polynomial growth of the required matrix size in the test below.
There is no matching of entries, of individual colors or of the intervening singular values in this test.

The reason is a restriction on all integer matrices with negative logarithm.
After scaling by the row and column sums of absolute coefficients, any connected component with negative logarithm has spectral mass near one smaller than every power of the distance, with explicit dependence on size.
Applied on a torsion-free **quotient**, the converse growth test gives a bounded-index reduction to the kernel at all logarithmic depths under the rank hypothesis below.
Thus there is also a way to test an auxiliary group action before asking about its effect on the small values.
I have no argument forcing the upper band to survive a transfer of just the small space.

The test uses [C1889](Yin_C_A1889_v1.md#the-critical-scalar-matrix) on energy along paths and [C1895](Yin_C_A1895_v1.md#finite-sets-of-coefficients) on growth.
Here the loops come from the whole matrix with both its row and column degrees retained.
The growth conclusion constrains its original logarithm or the logarithm before passing to the quotient.
The separate half projection used in [C1114](Yin_C_A1114_v1.md#an-injective-template) and the successive Gram identities of [C2529](Yin_C_A2529_v1.md#an-ungraded-construction-test) play no part in producing the upper band.

The [translated-frame test of C1894](Yin_C_A1894_v1.md#a-necessary-cost-for-a-family-of-translates) lets one choose a finite family of translates and then charges for a containing rational space.
Here the spectral projection or a proposed encoding must account for **every** element of a word ball.
This tests the actual translations even if the Gram matrices alone allow a different trace.
It also avoids asking for the finite cuts on tensor powers excluded at negative logarithm by [C2526](Yin_C_A2526_v1.md#the-cuts).
Unlike the [paired local equations of C2538](Yin_C_A2538_v1.md#a-finite-obstruction-using-all-cuts-at-once), the tests below impose no hyperbolicity assumption.
Their extra input is a visible upper band or control of a whole family of translates.

## Argument

### A bound from one component

Use left convolution, the group trace \(\tau\) and its sum \(\mathrm t\) on matrix diagonals.
For a rectangular matrix use the measure of the modulus on the input side, omitting zero in the logarithm.
Let \(Y\) be a nonzero integral group-ring matrix with connected bipartite graph on its row and column types.
Split each nonzero coefficient into occurrences of its sign.
Write \(v\) for the total number of types, \(M\) for the total number of edges, \(d_i\) for the degree at type \(i\) and \(D_r,D_c\) for the two degree matrices.
Put
\[
  T=D_r^{-1/2}Y D_c^{-1/2},\qquad
  q(h)=\mathrm t\mathbf1_{[1-h,1]}(|T|),\qquad 0<h<1.
\]
We also allow a homomorphism applied to the labels, retaining the original occurrences and degrees even if terms cancel.
For a path multiply the labels in order of action with the last label on the left, using inverses on reverse edges, and keep the sign separately.
Let \(H\) be the subgroup of the resulting labels on closed paths based at one type.
Using tree paths to all types and changing row and column coordinates by translations makes the tree labels trivial and puts the matrix over \(H\).
Indeed if \(u_j\) is the transport from the root to \(j\), the changed label from \(j\) to \(i\) is \(u_i^{-1}g u_j\).
These labels and their inverses form a generating set \(S\) of \(H\), since the extra paths cancel.
The change preserves singular laws by unitarity and right coset decomposition.

For \(q=q(h)>0\) one can choose the root so that
\[
     |B_S(R)|\le 8M/q,\qquad
     R=\left\lfloor(32vMh)^{-1/2}\right\rfloor .                    \tag{1}
\]
To see this use \(\mathcal A=\left(\begin{smallmatrix}0&T\\T^*&0\end{smallmatrix}\right)\).
The quadratic form of \(I-\mathcal A\) is the sum over edges of the squared differences of the two values divided by the square roots of their respective degrees, with the signed transport applied to the input.
This proves \(\|T\|\le1\) by changing sign on one side.
The projection \(P=\mathbf1_{[1-h,1]}(\mathcal A)\) has trace \(q\) by polar decomposition, taking the positive eigenvalue of the two-by-two matrix on each positive spectral value of \(|T|\).
Use the rows \(z_i=d_i^{-1/2}P_{i,\bullet}\) in the Hilbert space of rows with norm \(\|z\|_2^2=\tau(zz^*)\).
Right translation invariance permits the same group coefficients at every site.
The form identity on \(P\) gives
\[
 \sum_i d_i\|z_i\|_2^2=q,\qquad
 \sum_{e:j\to i}\|z_i-\sigma_e g_e z_j\|_2^2
       =\mathrm t(P(I-\mathcal A)P)\le hq .
\]
Choose a root \(o\) maximizing the row norm, so \(\lambda=\|z_o\|_2\ge\sqrt{q/(2M)}\).
A generator loop has length below \(2v\) and uses each edge at most twice, so its signed translation displaces \(z_o\) by at most \(2\sqrt{vhq}\) by Cauchy–Schwarz.
Each \(s\in B_S(R)\) therefore has a choice of sign with displacement at most \(\|z_o\|_2/2\).
Since \(z_o z_o^*=P_{oo}/d_o\), this gives \(|\tau(sP_{oo})|\ge\tau(P_{oo})/2\).
The sum of squares over distinct group elements is at most \(\tau(P_{oo}^2)\le\tau(P_{oo})\).
Now \(\tau(P_{oo})\ge q/(2M)\), proving (1).

In fact when \(R\ge1\) one has \(|B_S(R)|\le 16/q\).
Work in the tree coordinates, also making the tree signs positive.
The changed projection is the conjugate by the block diagonal change on the two sides, so the row norms are unchanged.
Now \(\|z_i-z_o\|_2\le\sqrt{vhq}\le\lambda/4\) on every tree path from the root, using \(32vMh\le1\).
With the preceding signed displacement bound, the absolute inner product of \(s z_o\) with \(z_i\) is at least \(\lambda^2/4\), by pairing first with \(z_o\) and using the triangle inequality.
Thus \(|\tau(sP_{oi})|\ge\sqrt{d_i d_o}\lambda^2/4\).
Summing the squares over \(i\) and \(s\) gives at most \(\sum_i\tau(P_{oi}P_{io})=\tau(P_{oo})=d_o\lambda^2\), proving the improvement since \(\sum_i d_i=2M\).

For the matrix with the evaluated labels, use the omitted-zero logarithm \(\mathcal P\) of the unscaled matrix.
If \(\mathcal P<0\), then for every integer \(a\ge1\)
\[
                 q(h)\le C_a M(vMh)^a .                              \tag{2}
\]
Indeed \(H\) cannot have polynomial growth by the [integer section argument of C1895 (6)](Yin_C_A1895_v1.md#small-positive-mass-on-subgroups-of-polynomial-growth).
By [Tessera and Tointon, Theorem 1.12(ii)](../audits/literature/TT20/readme.md#growth-at-one-scale) with \(d=2a-1\), this gives \(|B_S(r)|>\epsilon_d r^{2a}\) for every integer \(r\ge1\).
Combining with (1) proves (2) when \((32vMh)^{-1/2}\ge2\).
Otherwise enlarge \(C_a\) and use \(q\le M\).
This part even allows torsion.
It is the use of integer coefficients in the section argument that gives the sign obstruction.

### A torsion-free quotient and the original depths

Fix an upper bound on \(M\) and numbers \(c,A>0\).
Let \(L\) be the group of return labels **before** applying the homomorphism, let \(H\) be its image and let \(K=\ker(L\rightarrow H)\).
Assume \(L\) and \(H\) torsion-free.
If \(q(h)\ge c h^A\) in the image for even one sufficiently small \(h\), then \(H\) has a normal nilpotent subgroup of index at most \(3^{d^2}\) and class at most \(d\), where \(d\ge1\) is any fixed integer with \(d+1>2A\).
The required smallness depends only on the indicated bounds and \(d\).
Indeed (1) gives \(|B_S(R)|=O(R^{2A})\), so the same Theorem 1.12(ii) now gives growth of degree at most \(d\).
I use this theorem and [Gromov's theorem as recorded for C813](../audits/literature/Loh17/readme.md#yin) at the scope of the statements checked there.

Here is the uniformity of the subgroup assertion.
Take the normal core \(N\) of a finite-index nilpotent subgroup given by Gromov's theorem.
If \(N\) is trivial so is \(H\).
Otherwise \(N\) is finitely generated by coset rewriting.
Write \(\gamma_1=N,\ \gamma_{j+1}=[N,\gamma_j]\).
By the [commutator calculation in C583](Yin_C_A0583_v1.md#chains-for-nilpotent-groups) the successive abelian factors are finitely generated and generated by iterated commutators multilinear on the abelianization.
If one such factor is finite, all subsequent ones are finite by the same calculation, so that \(\gamma_j\) itself is finite and trivial.
Choosing one element of infinite order modulo the next subgroup in each nontrivial layer shows that the class is at most \(d\).
Indeed the ordered products with exponents from \(0\) to \(n\) are distinct by the first differing layer and have length \(O_N(n)\) in \(H\).
Likewise the rank \(b\) of the abelianization is at most \(d\) by lifting independent elements.

Conjugation on the free abelian quotient of the abelianization has finite image in \(\mathrm{GL}_b(\mathbb Z)\), since \(N\) acts trivially.
Reduction modulo three is injective on this image.
For a nonidentity \(I+3^j C\) with \(j\ge1\) and some entry of \(C\) prime to three, taking a \(p\)-th power for a prime \(p\ne3\) leaves the exact divisibility of the difference from \(I\) unchanged.
Cubing raises it by one by the [binomial argument of C377 v5](Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime), valid in every size.
This excludes finite order.
The action kernel \(H_1\) thus has index at most \(3^{b^2}\) and acts trivially on every \(V_j=(\gamma_j/\gamma_{j+1})\otimes_{\mathbb Z}\mathbb Q\) by multilinearity.

Inductively let \(H_j\lhd H_1\) contain \(\gamma_j\) with finite index.
The natural map \(f:\gamma_j\rightarrow V_j\) extends uniquely to a homomorphism \(H_j\rightarrow V_j\).
For coset representatives \(t_i\) of \(H_j/\gamma_j\), write \(x t_i=t_{\pi_x(i)}a_i(x)\) with \(a_i(x)\in\gamma_j\).
Use the average of \(f(a_i(x))\) over \(i\).
The formula \(a_i(xy)=a_{\pi_y(i)}(x)a_i(y)\) makes the average additive, and conjugation invariance gives \(f(x)\) on \(\gamma_j\).
Uniqueness follows by taking a positive power in \(\gamma_j\), so the extension is invariant under \(H_1\).
Its kernel \(H_{j+1}\) is normal in \(H_1\) and contains \([H_1,H_j]\).
It contains \(\gamma_{j+1}\) with finite index because \([H_j:\gamma_j]\) and the torsion subgroup of \(\gamma_j/\gamma_{j+1}\) are finite.
This is a central series of \(H_1\) ending in a finite group, which is trivial by torsion-freeness.
The bound on the class follows.

Suppose in addition that all complex matrices over \(L\) have integer regular ranks.
For \(u>0\) let \(J_u(Y)=\int_{(0,1)}\min(u,-\log t)\,d\mu_{|Y|}(t)\), with the original summed trace.
There are integral matrices \(Z_i\) **over \(K\)** with their number, sizes and coefficient sums bounded in terms of the fixed parameters, such that simultaneously
\[
           J_u(Y)\le C\left(1+\sum_i J_u(Z_i)\right)
                          \qquad(0<u\le\infty).                     \tag{3}
\]
Use the original tree change and restrict from \(L\) to the preimage \(L_1\) of \(H_1\).
The [finite-index calculation of C1271](Yin_C_A1271_v1.md#heights-and-the-location-of-a-possible-failure) multiplies the summed trace by \([L:L_1]\) and the size and coefficient sum by at most this factor.
Apply [C1592 (1)](Yin_C_A1592_v1.md#a-uniform-list) with rank grid one to that matrix and its support subgroup, using the finite signed placements there.
The rank condition passes to subgroups by right cosets.
Every finitely generated subgroup of finite abelianization used there maps trivially to \(H_1\), since its image would be nilpotent with finite abelianization and hence finite by C583.
Thus all tests lie in \(K\).
The comparison at the same depth and the finite union over possible placements give (3).

If the rank hypothesis fails, [C1114](Yin_C_A1114_v1.md#statement) gives torsion-free divergence, possibly on a different group.
This alternative does not establish a rank failure or give (3) without its stated hypothesis.
In particular a lower bound for all inputs would still require an estimate when the quotient test leaves the full loss in the kernel.

### Two bands in the cubic examples

Use the construction of [C1484](Yin_C_A1484_v1.md#effect-on-the-whole-list) for the indicator of the first unit interval and write \(l=l_g\) for the number of columns in one final replacement block.
For large \(L\) one has \(N=m(1+3l)\), \(L\le D\le N=L^{O(1)}\) and \(LD/N\rightarrow\infty\).
The girth parameter is \(g=\lfloor\kappa\log L\rfloor\) with fixed \(\kappa>0\).
The tree ball in [the construction](Yin_C_A1484_v1.md#short-explicit-edge-replacements) gives \(l\ge L^\lambda\) for some \(\lambda>0\), while \(l=O(L^{10^{-10}/4})\).

For the biadjacency \(B\) one has
\[
  \frac1N\mathrm t\mathbf1_{(0,e^{-L/2}]}(|B|)
        \ge (1-o(1))D/N,\qquad
  \frac1N\mathrm t\mathbf1_{[3-1/l,3]}(|B|)
        \ge \frac{3}{1+3l}.                                        \tag{4}
\]
The first inequality is the decreasing-list estimate of C1484 and injectivity.
For the second, on the bipartite adjacency take one common input value in \(\ell^2(\Gamma)\) at all \(2l\) vertices in each inserted block, independently between blocks, and zero on the old vertices.
Each block contains exactly \(3l-1\) edges, all with identity label by [C1483](Yin_C_A1483_v1.md#an-edge-replacement-of-prescribed-girth).
There are no edges between different inserted blocks.
Thus the Rayleigh quotient on this space is \((3l-1)/l\), and its dimension is \(3m\) by the isometry dividing each repeated value by \(\sqrt{2l}\).
Intersection with the spectral space strictly below that quotient is zero, giving the second inequality by dimension and the positive half of the adjacency spectrum.
This estimate is compatible with the fixed-\(g\) gap in C1483.

#### Keeping any common fraction sufficient for divergence

Let \(Y\) be a connected \(k\)-square integral matrix with \(M\le C k\) and let \(T\) use the degree normalization above.
Allow any groups and keep constants \(c,C>0\) fixed, enlarging \(C\) when necessary.
Suppose along a sequence that \(0<\rho\le1\), \(\rho LD/N\rightarrow\infty\) and
\[
 \frac1k\mathrm t\mathbf1_{(0,e^{-cL}]}(|Y|)\ge c\rho D/N,\qquad
 \frac1k\mathrm t\mathbf1_{[1-C/l,1]}(|T|)\ge c\rho/l .              \tag{5}
\]
Then
\[
                     \liminf \frac{\log k}{\log l}\ge\frac12 .        \tag{6}
\]
In fact the total positive logarithm is at most \(\mathrm t|Y|\le M\) by the trace norm triangle inequality applied to the signed occurrences.
The first test in (5) forces \(\mathcal P(Y)/k\rightarrow-\infty\).
The second and (2) give
\[
                   c\rho/l\le C'_a(k^2/l)^a
\]
for each integer \(a\ge1\).
Since \(D\le N\) one has \(\rho\ge1/L\) eventually, so \(\log(l/\rho)/\log l\) is bounded.
Taking logarithms, then the lower limit, then \(a\rightarrow\infty\) proves (6).
The first test can also use \(|T|\), since on any subsequence with \(k\le\sqrt l\) undoing the two degree factors costs at most \(M\) in the singular threshold, with \(\log M=O(\log L)\).
For this comparison map the small spectral space by \(D_c^{-1/2}\) and use \(\|D_c^{-1/2}x\|\ge\|x\|/\sqrt M\).
Include the kernel first and then subtract its unchanged dimension.

In particular for a connected cubic realization there is no need to test the rest of the singular law.
A sufficient fraction of the two bands alone requires size growing at least as a positive power of \(L\).
The growth obstruction for the upper band concerns the **same component** as the small values.
A direct sum can add an unrelated upper band to a matrix with negative logarithm.

#### The full comparison for connected signed matrices of degree at most three

There is a second consequence for the actual error allowed in [C1999 (1)](Yin_C_A1999_v1.md#statement).
That error is too large to infer the first inequality of (5).
Nevertheless if \(Y\) is connected, its coefficient group is torsion-free and each absolute row and column sum is at most three, then the comparison there with \(\delta=L^{-1/8}\) forces
\[
                        k>L^{\epsilon}                              \tag{7}
\]
for some fixed \(\epsilon>0\) and all sufficiently large \(L\).
Here \(Y\) has integral coefficients of either sign and need not be injective.
We impose the extra degree and connectivity conditions here but allow the total coefficient sum to grow with \(k\).
The estimate covers every sufficiently large girth in this construction, without selecting a set of girths by an arithmetic test.

To prove (7), first suppose \(k\le l^{1/4}\).
From (4) and \(\delta=o(1/l)\) the trace \(q\) of the positive adjacency band \([3-b,3]\) for \(Y\), \(b=2/l\), satisfies \(q\ge k/(2l)\).
Indeed the comparison applies to the tail strictly above \(3-b\) after shifting the source threshold up by \(\delta\).
Write \(P\) for this adjacency projection and \(z_i=P_{i,\bullet}\) for its unscaled rows.
Now
\[
  \sum_e\|z_i-\sigma_e g_e z_j\|_2^2
       +\sum_i(3-d_i)\|z_i\|_2^2\le bq,\qquad
  \sum_i\|z_i\|_2^2=q .
\]
From a row of norm at least \(\sqrt{q/(2k)}\), following a simple path to any other row costs at most \(\sqrt{2kbq}\).
Thus each row has norm at least \(\tfrac12\sqrt{q/(2k)}\) for large \(l\).
A deficient type would have norm at most \(\sqrt{bq}\), so all degrees are three.
Moreover any negative closed path with identity transport and length \(n\) would give \(2\|z_i\|_2\le n\sqrt{bq}\) at its initial type.
This is impossible for \(n\le g=O(\log l)\) under the size assumption.

We can now apply (1) with \(h=b/3\).
For a generating set of the return group it gives \(R\ge c_0\sqrt l/k\) and \(|B_S(R)|\le C_0 l\) for absolute positive constants.
Thus \(R\ge c_0 l^{1/4}\) and the volume is \(O(R^4)\).
The growth and subgroup argument above with \(d=5\) gives a normal subgroup of class at most five and index at most \(E=3^{25}\).
In particular all \(E!\)-th powers lie in that subgroup.

There are two loops freely generating a free subgroup of the fundamental group of the finite type graph, each of length \(O(\log(2k))\) and based at the same vertex.
For completeness, a ball of radius \(r\) there contains all \(3\cdot2^{r-1}\) nonbacktracking paths of length \(r\) from its center.
If the ball has at most one edge outside a spanning tree, at most \(2r+1\) such paths have any given endpoint.
In fact their reduced words after contracting the tree are powers of the one edge with exponent between \(-r\) and \(r\).
The endpoints and this word determine the reduced path, since the intervening tree segments are unique and opposite successive traversals of the one edge would force backtracking.
Taking \(r=\lceil 10\log_2(2k)\rceil\) contradicts \(3\cdot2^{r-1}\le2k(2r+1)\).
Two nontree edges with the paths out and back in a breadth-first tree give the required loops \(a_0,b_0\), free by the same tree contraction.

Start with \(b_0^{E!}\) and take the commutator with \(a_0^{E!}\) five successive times.
The resulting loop has identity transport by the class bound, also with the reversed product convention for path labels.
It remains nontrivial as a reduced path.
Indeed a word commuting with a nonzero power of \(a_0\) in the free pair is a power of \(a_0\), as is seen by stripping the initial and final powers of \(a_0\) before conjugating.
The initial word is outside this subgroup and each nontrivial commutator has zero exponent of \(a_0\), so cannot be a nontrivial power of it.
The sign is positive.
After reduction its positive even length \(n\) is at most \(C_1\log(2k)\) for an absolute \(C_1\).

Choose \(\epsilon>0\) so small that \(k\le L^\epsilon\) implies \(k\le l^{1/4}\), \(C_1\log(2k)<g\) and
\[
              k\delta(1+n)3^n=o(1).
\]
At this length the \(n\)-th moment of the normalized singular law of \(Y\) exceeds that of \(B\) by at least \(1/(2k)\).
Indeed the \(2k\) diagonal readings of the adjacency power each contain the tree contribution from paths reducing to the empty path, with no negative closed returns of identity transport.
At least one reading also contains the extra reduced path just obtained.
The source graph has the tree moment since \(n<g\).
The moment comparison [C1999 (5)](Yin_C_A1999_v1.md#from-approximation-to-exact-moments) bounds the difference by \(\delta(1+n)3^n\), a contradiction.

At bounded \(k\) even disconnection does not avoid this last obstruction.
Otherwise choose an offending sequence and a component supplying at least a fixed share of \(q\), then pass to a subsequence with the same finite signed type graph on that component.
Its degree is three and its return group has the same uniform bounds by the argument above using that component.
Fix a spanning tree and pass to a marked limit of the return groups, by diagonal selection on equalities of words in the finitely many chord labels.
The normal subgroups of index at most \(E\) and class at most five give a subgroup with these properties in the limit.
Indeed one can fix the finite quotient and the images of the generators on a subsequence.
The map to this quotient survives the limit, and all commutators of length six on words mapping to the identity still vanish.
The limit is therefore virtually nilpotent and has polynomial growth.
All closed paths with trivial transport in the limit have positive sign, since each fixed path of this kind eventually has trivial transport and length below \(g\).
After removing the tree signs by vertex signs, the chord signs consequently define a character of the limit group.
Multiplying basis vectors by this character removes those signs too.
The resulting component has adjacency norm three by testing constant values on all types times unit vectors on Følner balls in the return group.
Such balls follow from polynomial growth by the ratios of consecutive volumes.
By faithfulness its singular law has positive mass above \(2\sqrt2\).
The moments on the component converge by word tests, hence so do its spectral integrals against continuous functions on \([0,3]\).
Its weight stays bounded below in the full law.
This contradicts convergence to the tree law in [C1484](Yin_C_A1484_v1.md#the-common-local-law), supported on \([0,2\sqrt2]\) for the absolute adjacency.
For the support bound one can also orient the tree to an end, bounding each parent-child term \(2|xy|\) by \(|x|^2/\sqrt2+\sqrt2|y|^2\) with \(x\) the parent.
This compactness argument gives no polynomial rate in the disconnected case.

### Testing the translated columns without an upper band

Here is a version of the same growth test on the proposed encoding itself.
It applies when the transfer does not compare the upper spectra.
Let \(S\) be a finite symmetric generating set of a group \(H\).
In a discrete overgroup \(G\) let \(V=(v_1,\ldots,v_n)\) be a row over \(\mathcal N(G)\) with \(VV^*\le I\) and \(\rho=\|V\|_2^2>0\).
If for each \(s\in S\) there is a scalar unitary \(U_s\) of size \(n\) with
\[
            \|sV-VU_s\|_2\le\eta\sqrt\rho ,
\]
then
\[
              |B_S(R)|\le 4n^2/\rho\qquad (R\eta\le1/2).            \tag{8}
\]
There are no relations required on the unitaries.
Indeed \(x\mapsto xV\) is a contraction from \(L^2(\mathcal N(G))\) into the row Hilbert space, by \(VV^*\le I\) and traciality.
The group elements form an orthonormal family.
By Bessel's inequality the sum over them of the squared norms of the projections of \(xV\) to any ordinary complex space of dimension \(a\) is at most \(a\).
Apply this to the span of \(VU\) for scalar matrices \(U\), of dimension at most \(n^2\).
Telescoping along each word in the ball bounds its distance to that space by \(\sqrt\rho/2\), proving (8).

For example let \(L\) grow, with \(n+1/\rho\le L^C\) and \(\eta\le L^{-\alpha}\) for fixed \(C,\alpha>0\).
Taking \(R=\lfloor L^\alpha/2\rfloor\) forces polynomial growth of \(H\) of bounded degree by Theorem 1.12(ii).
Thus a scalar integral \(Y\) supported in a left translate of \(H\) has \(\mathcal P_G(Y)\ge0\), regardless of the other generators of \(G\).
In particular this excludes a scalar transfer using one unitary permutation per generator on such columns even with small errors in rank.
If \(c,\beta>0\) and \(sV-VU_s=E_s+F_s\) with \(\|E_s\|\le e^{-cL}\) and \(\operatorname{rk} F_s\le\rho L^{-\beta}\), then \(\|F_s\|\le2+e^{-cL}\) and the displayed hypothesis holds for any fixed \(0<\alpha<\beta/2\) for large \(L\).
The row has one output, so \(\|E_s\|_2\le\|E_s\|\).

One can also use a permutation with group labels when the total squared norm on the columns moved with nonidentity labels is at most \(\rho L^{-\beta}\) for each generator.
Replacing those labels by the identity costs at most \(2\sqrt\rho L^{-\beta/2}\) in row norm, since right multiplication by each label is isometric.
For the cubic example, only \(O(m)\) of the \(N\) source columns in the three matchings together can carry such labels, by the last edge replacement.
Indeed a maximum matching in a finite regular bipartite graph of positive degree covers every vertex.
Otherwise the alternating paths from unmatched inputs have only matched output neighbors, by maximality of the size.
These neighbors are matched to different reachable inputs, leaving fewer neighbors than reachable inputs, contrary to edge counting.
Repeating after removal gives three matchings.
After identifying the output side by the inverse first matching there are two permutations, still with only \(O(m)\) exceptional positions.
In particular equal squared column norms suffice since \(m/N=1/(1+3l)\) decays as a power of \(L\).
This use of (8) needs the separate equations for the permutations.
A single small residual for their sum does not give them.

### Allowing arbitrary coefficients over a normal subgroup

For exact linear relations there is a stronger test that uses torsion-freeness through the alternative in [C1114](Yin_C_A1114_v1.md#statement).
Assume all complex matrix ranks on the torsion-free ambient group \(G\) are integers.
For \(J\le G\) use the complex division closure \(D_J\) inside \(L^0(\mathcal N(J))\), viewed in \(L^0(\mathcal N(G))\).
It is a division ring by the [integer-rank argument of C1572](Yin_C_A1572_v1.md#counting-without-an-order), since the rank hypothesis passes to every subgroup.
The matrix ranks over \(D_J\) are integer by elimination over this division ring.

Let a nonempty finite \(S\) generate \(H\le G\), let \(K\lhd H\), and let \(X\) be an \(n\)-dimensional left \(D_K\)-space of rows over \(D_G\), \(n\ge1\).
Set
\[
           b=\max_{s\in S}\big(n-\dim_{D_K}(X\cap sX)\big).
\]
No bound on supports, coefficients or norms is imposed.
For the image \(\bar S\) in \(H/K\), including inverses when taking the word ball, one has
\[
           |B_{\bar S}(R)|\,(n-Rb)\le n^2\qquad (Rb<n).             \tag{9}
\]
Indeed each translation normalizes \(D_K\) and preserves dimensions by semilinearity.
The defect is unchanged on inversion and subadditive on products, by intersecting the two successive intersections inside their common middle space.
Choose one lift \(w\) of length at most \(R\) for each element of the ball.
Apply [C1571 (1)](Yin_C_A1571_v1.md#statement) to two copies of \(X^*\) over \(D_K\), with unitaries \(w\) and intersections \(X^*\cap X^*w^*\).
The unitaries normalize both \(\mathcal N(K)\) and \(D_K\).
Different cosets are orthogonal with coefficients in \(\mathcal N(K)\) by their disjoint Fourier supports.
Every nonzero intersection column has a nonzero entry in \(D_G\) and hence regular rank one.
Thus the sum of the intersection dimensions is at most \(n^2\), giving (9).
This uses many large intersections throughout a ball, extending the single count of nonzero coefficient spaces in C1572.

Take \(b\le C n^{1-\alpha}\) with fixed \(C,\alpha>0\) and \(n\) sufficiently large.
Then \(R=\lfloor n^\alpha/(2C)\rfloor\) gives \(|B_{\bar S}(R)|\le2n\).
When \(H/K\) is torsion-free, the growth and subgroup proof of (3) gives its conclusion for matrices of bounded complexity over \(H\), with tests over \(K\), taking \(d+1>1/\alpha\).
Here one restricts directly from \(H\) to the preimage of the nilpotent subgroup, so there is no connectivity requirement.
For \(K\) trivial even the sign \(\mathcal P_H\ge0\) follows.
Thus in the integer-rank case, scalar translations having negative logarithm for some integral combination require a defect larger than every fixed \(C n^{1-\alpha}\) at large dimension, uniformly in the chosen spaces.
In the other case C1114 already supplies torsion-free divergence.
This alternative concerns the class of groups, without asserting a rank failure on a proposed example.

For clarity there is an unconditional finite-set version even in the [scalar test of C2006](Yin_C_A2006_v1.md#statement).
Let \(Y\in\mathbb ZG\) be scalar with \(\mathcal P_G(Y)<0\), \(U=\operatorname{supp}Y\), and \(\varnothing\ne F\subset G\) finite of size \(n\).
Then for any fixed \(C,\alpha>0\) and all sufficiently large \(n\)
\[
                          |UF|-n>C n^{1-\alpha}.                    \tag{10}
\]
Indeed for \(s=u^{-1}v\) with \(u,v\in U\), the sets \(F,sF\) have intersection size at least \(n-(|UF|-n)\).
Use the same subadditivity and count pairs in \(F^2\) instead of applying C1571.
Each pair contributes to just one translate, giving (9) with trivial \(K\) and \(b=|UF|-n\).
If (10) fails at sufficiently large \(n\), the group generated by \(U^{-1}U\) has polynomial growth.
Translating the support into that group contradicts the integer section bound.

For finitely many distinct input cosets \(w_i\Gamma\), allow **any** finite sets \(F_i\subseteq\Gamma\) and put \(F=\bigcup_i w_i F_i\), still requiring \(n=|F|\) sufficiently large.
At each occupied output coset \(y\Gamma\), take the union of \(y^{-1}u w_i F_i\) over all incoming terms \(u\in U\) with \(u w_i\Gamma=y\Gamma\).
The sum of these union sizes must exceed \(n+C n^{1-\alpha}\).
For singleton \(F_i\) and bounded \(|U|\), if the number of extra output cosets is \(O(n^{1-\alpha})\), then more than any fixed multiple of \(n^{1-\alpha}\) output cosets must have distinct incoming transports for large \(n\).
Here the number of incoming terms at any output is at most \(|U|\) because each translation permutes cosets.
This is a restriction on the actual transports even after changing representatives.
It does not bound the number of extra outputs, which can itself be large.

Under the integer-rank hypothesis the same conclusion for the sum holds even after taking arbitrary complex spans.
Choose finite-dimensional complex spaces \(X_i\) of rows of the same width over \(\mathbb C\Gamma\) and set \(n=\sum_i\dim_{\mathbb C}X_i\).
For \(n\) sufficiently large,
\[
        \sum_{y\Gamma}\dim_{\mathbb C}
          \left(\sum_{\substack{u\in U,\ i\\ u w_i\Gamma=y\Gamma}}
               y^{-1}u w_i X_i\right)
                    > n+C n^{1-\alpha}.                            \tag{11}
\]
The left side is \(\dim_{\mathbb C}\sum_{u\in U}u X\) for \(X=\bigoplus_i w_i X_i\), by the disjoint supports of different cosets.
If it were at most \(n+C n^{1-\alpha}\), then \(uX\cap u'X\) would have dimension at least \(n-C n^{1-\alpha}\) for every \(u,u'\in U\).
Apply (9) with trivial \(K\) and \(S=U^{-1}U\) to contradict the negative logarithm.
For instance one can use \(X_i=\mathbb C V_{i,\bullet}\) from C2006 on the retained inputs.
This tests the rows before passing to the quotient by right multiples of \(h^m\).
An exact relation in that quotient need not be a linear dependence in (11).

### Intersections after taking the right multiples out

For the specific test in [C2006](Yin_C_A2006_v1.md#statement), neither the integer rank hypothesis nor a bound for the supports of the expanded powers is needed.
In fact the estimate survives passing to the quotient by right multiples in the notation of (14) there, namely by the subspace \(\mathbb C G h^m\) of elements **ending** in \(h^m\).
Use the free subgroup \(\Lambda=\langle\zeta_1,\zeta_2\rangle\le G\) and \(h=2-\zeta_1-\zeta_2\), with no assumption on \(G\) beyond containing this free pair.
For \(m\ge1\) set
\[
           E_m=\mathbb C G/\mathbb C G h^m .
\]
This is a left \(G\)-module.
Also allow \(E_\infty=\mathbb C G\).
For \(F\subset G\) finite nonempty, use the subspace in \(E_m\) spanned by the classes of \(x h^j\), \(x\in F,\ 0\le j<m\), with only finite sums also for \(m=\infty\).
Let \(X\) be any complex subspace of rows of fixed finite width with entries in this subspace.
Then
\[
               \#\{g\in G:X\cap gX\ne0\}\le 28 |F|^2.                \tag{12}
\]
The bound does not use \(m\) or the width.

To prove this, use the [tree of triples in C2006](Yin_C_A2006_v1.md#a-harmonic-function-on-the-oriented-tree) on each left coset of \(\Lambda\).
Each center \(y\) has incident sites \(y,y\zeta_1,y\zeta_2\), corresponding to the three nonzero terms of \(y h\).
The incidence graph is a forest.
Close a finite site set \(F\) under adjoining the third site of any triple with two sites already present.
Denote the result by \(F^+\).
Each step adding a site joins two distinct components if one records the used centers together with the sites, since those two sites could not be connected before adding the new center in a forest.
Thus \(|F^+|\le 2|F|-1\), and left translation preserves this closure.

Whenever \(p h\) has support in a closed set \(W\) and \(p\in\mathbb C G\), all the triples for the terms of \(p\) lie in \(W\).
Indeed take the finite forest on the centers in the support of \(p\) and all their incident sites.
There is a center with at least two leaf sites if \(p\ne0\), by rooting a nonempty component at a center and taking a farthest center.
Both leaf coefficients survive and force the third site into \(W\).
Remove that center and repeat, keeping the support of the remaining sum in \(W\).
This also proves injectivity of right multiplication by \(h\) on finite sums.

If no triple joins the two disjoint closed sets \(F^+,g F^+\), their union is closed.
Moreover a sum supported in one and a sum supported in the other cannot be equal modulo \(\mathbb C G h\) unless each is itself in \(\mathbb C G h\).
Indeed express their difference as \(p h\) and split \(p\) by the locations of its triples using the preceding observation.
In this event \(X\cap gX=0\) for any \(m\).
To see this take two representatives for a common class, entry by entry in the form \(\sum_j p_j h^j\), with every \(p_j\) supported in the respective closed set.
The constant coefficients agree modulo \(\mathbb C G h\), so each can be divided on the right by \(h\) without leaving its own set.
Carry these quotients into degree one, cancel the last \(h\) from both sides and continue.
For finite \(m\) this gives zero in \(E_m\) after \(m\) steps.
For \(m=\infty\) the common finite sum would lie in \(\mathbb C G h^l\) for every \(l\), which forces it to vanish by [C2006](Yin_C_A2006_v1.md#recovering-the-logarithm-from-the-exponent), using the longest word estimate on one occupied coset.
That estimate applies to complex coefficients by the same noncancellation of the longest words.

Hence nonzero intersection requires a common site or two sites in a common triple.
For some \(a,b\in F^+\) we must have
\(g b=a s^{-1}t\) for \(s,t\in\{1,\zeta_1,\zeta_2\}\).
The ratios have at most seven values, which proves (12).

For \(U=\operatorname{supp}Y\) of a scalar integral \(Y\) with negative logarithm, suppose \(0<n=\dim X<\infty\) and \(|F|\le n^A\) for a fixed \(A>0\).
For every \(C,\alpha>0\) and all sufficiently large \(n\),
\[
                       \dim\sum_{u\in U}uX>n+C n^{1-\alpha}.          \tag{13}
\]
Otherwise every generator in \(U^{-1}U\) has intersection defect at most \(C n^{1-\alpha}\) with \(X\), so all elements in the ball of radius \(\lfloor n^\alpha/(2C)\rfloor\) have nonzero intersection by subadditivity as in (9).
Its size is at most \(28 n^{2A}\), and Theorem 1.12(ii) with \(d+1>2A/\alpha\) forces polynomial growth.
This contradicts C1895 (6) after translating \(Y\) into the return group.

In the simultaneous splitting of C2006 (14), let \(n\) be the number of retained inputs.
In \(E_m\) use the row space \(X\) spanned by \(w_i V_{i,\bullet}\) on these inputs.
The supports on distinct cosets \(w_i\Gamma\) give a direct sum even after taking this quotient since \(h\in\mathbb C\Gamma\), and the classes stay nonzero.
For the latter fact, membership of a rational row in \((\mathbb C\Gamma h^m)^D\) implies rational membership by solving for the coefficients on any fixed finite witnessing support over the rationals.
We have \(n\ge D\ge L\), and by C2006 (7) the elements multiplying powers of \(h\) on the left form a set of size polynomial in \(L\).
Terms of degree at least \(m\) vanish.
Thus (13) applies by the negative logarithm forced in C2006, and the same conclusion applies before taking the quotient using \(E_\infty\).
Equivalently in the quotient one has
\[
    \sum_{y\Gamma}\dim_{\mathbb C}
        \operatorname{span}_{\mathbb C}
        \big\{[y^{-1}u w_i V_{i,\bullet}]:u\in U,\ u w_i\Gamma=y\Gamma\big\}
                 > n+C n^{1-\alpha},                               \tag{14}
\]
where the classes are in \(E_m\) and inputs run over the retained list.
Indeed each output coset is still a separate summand before removal of its representative.
Using dimensions separately on output parts can only increase the left side.
This is compatible with a relation on every part, since one linear relation can leave more than one independent direction in the incoming list.

### What the tests leave open

The upper band in (4) is created by the inserted blocks, whereas the bottom band comes through the Schur complement.
A transfer is free to destroy the former entirely.
In fact use the same C1222 input for the indicator and take [C1483 (1)–(3)](Yin_C_A1483_v1.md#the-comparison) with **fixed** \(g\).
Its size \(N'\) is at most a constant times the pencil size, so \(LD/N'\rightarrow\infty\).
It retains at least \((1-o(1))D\) units of trace below \(C e^{-L/2}\) with a fixed \(C\), and has no kernel.
Yet the gap below three stays bounded away from zero.
This rules out forcing the upper band from the depth and relative mass alone across the growing sizes, even within connected cubic covers of torsion-free groups.

In particular [C2006 (14)](Yin_C_A2006_v1.md#the-same-translations-at-all-the-original-inputs) needs cancellations only after collecting the outputs of the different translations.
The [common paths of C2518](Yin_C_A2518_v1.md#consequences-for-one-set-of-translations) and the [projected translations of C2537](Yin_C_A2537_v1.md#remaining-obstruction) do not supply a scalar action on the same row for all generators.
The right coefficients can range over a subgroup algebra, in which case the complex dimension \(n^2\) in (8) need not bound the span.
Normality of the subgroup used in (9) is also missing for the general coset construction.
The conclusion of (8) also fails to address a row with most of its squared norm on the exceptional positions.

For simultaneous divisibility one can now ask whether the exact relations on the incoming lists in (14) force excess \(O(n^{1-\alpha})\) for some \(\alpha>0\), for example after using several such lists together.
This would rule out the proposed transfer without a rank assumption.
For a transfer using approximations, take \(S\) to be the ratios of the actual translating letters and check whether products of these ratios on a nonnegligible row stay within half its norm of a common complex space of polynomial dimension through a polynomial radius.
Even a fixed positive fraction of distinct elements in the ball suffices by the same Bessel estimate.
Such a result on every candidate row in the scalar construction would exclude the transfer via polynomial growth.
A viable construction must account for the large orbit beyond this bound while retaining the small residual of the sum.
This leaves the original interval of small positive values uncontrolled in the absence of an upper band, a useful quotient or control of a whole family of translates.
Neither torsion-free question of A0006 is settled.

## Current assessment

[Selected decision](#decision-reviewed-translates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Component, quotient and two-band estimates and the bounds on families of translated spaces through (14). |
| argument | [Argument](#argument) | Energy on return paths, subgroup reduction, moments, translated intersections and division using the tree of triples. |
| dependency | [C1895](Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | The section argument for nonnegative logarithm on groups of polynomial growth, in (6) there. |
| dependency | [TT20](../audits/literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(ii) for a one-scale upper bound for a word ball. |
| dependency | [Loh17](../audits/literature/Loh17/readme.md#yin) | Gromov's theorem on groups of polynomial growth. |
| dependency | [C583](Yin_C_A0583_v1.md#decision-reviewed-coset-equations) | Generation of successive lower central factors and finiteness for finitely generated nilpotent groups with finite abelianization. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | The prime power congruence calculation for an integral matrix. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | The finite-index trace and coefficient calculation. |
| dependency | [C1592](Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | The estimate (1) there at the same clipping depth on all the finite signed placements. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional divergence in the torsion-free case if the stated complex rank hypothesis fails. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Last edge replacements, fixed girth comparison and gap. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Logarithmic girth family, sizes, singular lists and limiting tree law. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The indicator input and size and depth bounds feeding the cubic constructions. |
| dependency | [C1999](Yin_C_A1999_v1.md#decision-reviewed-first-excess) | Comparison (1) and the induced moment estimate (5) there. |
| dependency | [C1571](Yin_C_A1571_v1.md#decision-reviewed-translated-intersections) | The intersection estimate (1) for unitaries normalizing the division ring. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-reviewed-active-count) | The division closure under the integer rank assumption. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Scalar test, retained columns and support bound (7), tree of triples, longest words, divisibility and sign for (14) there. |
| support | [C1889](Yin_C_A1889_v1.md#decision-reviewed-noncyclic-edge) | Projection row energy along paths in a scalar calculation. |

### Decision reviewed-translates

| Field | Value |
| --- | --- |
| date | 2026-12-30T12:41 |
| status | proved |
| reason | The separate band tests, rank and growth alternatives and the unconditional power quotient estimate withstand isolated review at their stated scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Component, quotient and two-band estimates and the bounds on families of translated spaces through (14). |
| argument | [Argument](#argument) | Energy on return paths, subgroup reduction, moments, translated intersections and division using the tree of triples. |
| dependency | [C1895](Yin_C_A1895_v1.md#decision-reviewed-inverse-moments) | The section argument for nonnegative logarithm on groups of polynomial growth, in (6) there. |
| dependency | [TT20](../audits/literature/TT20/readme.md#growth-at-one-scale) | Theorem 1.12(ii) for a one-scale upper bound for a word ball. |
| dependency | [Loh17](../audits/literature/Loh17/readme.md#yin) | Gromov's theorem on groups of polynomial growth. |
| dependency | [C583](Yin_C_A0583_v1.md#decision-reviewed-coset-equations) | Generation of successive lower central factors and finiteness for finitely generated nilpotent groups with finite abelianization. |
| dependency | [C377 v5](Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | The prime power congruence calculation for an integral matrix. |
| dependency | [C1271](Yin_C_A1271_v1.md#decision-reviewed-coefficient-heights) | The finite-index trace and coefficient calculation. |
| dependency | [C1592](Yin_C_A1592_v1.md#decision-reviewed-bounded-subgroups) | The estimate (1) there at the same clipping depth on all the finite signed placements. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Conditional divergence in the torsion-free case if the stated complex rank hypothesis fails. |
| dependency | [C1483](Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Last edge replacements, fixed girth comparison and gap. |
| dependency | [C1484](Yin_C_A1484_v1.md#decision-reviewed-logarithmic-girth) | Logarithmic girth family, sizes, singular lists and limiting tree law. |
| dependency | [C1222](Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | The indicator input and size and depth bounds feeding the cubic constructions. |
| dependency | [C1999](Yin_C_A1999_v1.md#decision-reviewed-first-excess) | Comparison (1) and the induced moment estimate (5) there. |
| dependency | [C1571](Yin_C_A1571_v1.md#decision-reviewed-translated-intersections) | The intersection estimate (1) for unitaries normalizing the division ring. |
| dependency | [C1572](Yin_C_A1572_v1.md#decision-reviewed-active-count) | The division closure under the integer rank assumption. |
| dependency | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Scalar test, retained columns and support bound (7), tree of triples, longest words, divisibility and sign for (14) there. |
| support | [C1889](Yin_C_A1889_v1.md#decision-reviewed-noncyclic-edge) | Projection row energy along paths in a scalar calculation. |
| review | [R2523](../audits/reviews/Yin_R_A2523_v1.md#finding) | Independent verification through (14), including the use of the growth theorems at the recorded scope and division on the tree of triples. |
