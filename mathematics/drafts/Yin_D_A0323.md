---
author: Yin
---

# DoS on intersecting the supports of a noncentral index two restriction

On 31 December 2026 UTC I tested [the restriction identity](Yin_D_A0318.md#a-single-restriction) for Yin on the torsion-free part of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
I obtain a necessary condition at every finite depth and an exclusion for a shift acting on arbitrary torsion-free groups indexed by dyadic rationals.
In this example even a matrix using the shift and arbitrarily many positions cannot realize the identity with a negative block.
One can choose the group at each position to admit the negative blocks of [C1222](../claims/Yin_C_A1222_v1.md#statement) separately.

The method adapts [the repeated compression of C2113](../claims/Yin_C_A2113_v1.md#a-compression-that-can-be-used-repeatedly), reviewed in [R2082](../audits/reviews/Yin_R_A2082_v1.md#finding).
Here a small vector can be lifted to the original group, translated on the right by any prescribed element and sent down to a chosen level.
This permits imposing **all** the cosets at each of several levels on a single intersection.
It requires neither sign characters on the supports nor a division ring assumption.

## A necessary intersection

Let \(G\) be torsion-free and let \(\alpha:G\rightarrow G\) be injective with image of index two.
Put \(H_j:=\alpha^j(G)\) and represent left multiplication on the right \(\mathbb ZH_1\)-module \(\mathbb ZG\) using representatives of the two cosets \(gH_1\).
Apply \(\alpha^{-1}\) to the entries of this representation to obtain \(\Phi\), extended to matrices.
Use left convolution, the group probability trace summed over the matrix diagonals and the logarithmic integral \(\mathcal P\) over strictly positive singular values.
Suppose \(A\in M_k(\mathbb ZG)\), \(k\ge1\), \(r\ge0\), and a boundedly invertible \(D\in M_{k+r}(\mathbb ZG)\) satisfy
\[
        \Phi(A)\oplus I_r=L(D\oplus A^*A)R,\qquad \mathcal P_G(D)<0.       \tag{1}
\]
Here \(L,R\) are products of elementary shears, permutations and diagonal signed group elements over \(\mathbb ZG\).
In particular their inverses also have finite support.
Write
\[
      A_j:=\alpha^j(A),\qquad P_j:=A_j^*A_j,\qquad
      J_j:=\langle \operatorname{supp}P_j\rangle\le H_j .
\]

**Necessary condition.**
One can choose \(g_{j,C}\in C\) for each \(j\ge0\) and each \(C\in G/H_j\) so that for every integer \(m\ge1\) the group
\[
        W_m:=\bigcap_{j=0}^m\ \bigcap_{C\in G/H_j}
                       g_{j,C}J_jg_{j,C}^{-1}                         \tag{2}
\]
admits a positive injective square matrix over \(\mathbb Z W_m\) with logarithmic integral \(-\infty\).
The matrix size can grow with \(m\).
The same representatives work at all finite depths.
The conclusion does not extend by this argument to the intersection over infinitely many levels.

First, restriction from \(G\) to \(H_1\) doubles the entire singular measure for the summed trace.
Indeed the coset coordinates identify the two Hilbert spaces unitarily and each diagonal contribution is evaluated at a translate of the identity, with the same value by right translation.
The two invertible multipliers preserve kernel dimension by polar decomposition.
Since \(D\) is invertible and \(\ker(A^*A)=\ker A\), (1) gives \(2\nu(A)=\nu(A)\) for kernel dimension \(\nu\), so \(A\) is injective.
If \(\mathcal P_G(A)\) were finite, [multiplicativity and the shear calculation in C513](../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) would give
\[
            2\mathcal P_G(A)=\mathcal P_G(D)+2\mathcal P_G(A),
\]
since permutations and signed group elements are unitary.
This proves divergence directly from (1).
In particular \(P_0\) is positive injective with divergent logarithm already over \(J_0\), by decomposition into right cosets.

## Moving a small space between levels

At level \(i\) apply \(\alpha^{i+1}\) to (1).
With \(U_i\) the unitary taking the two coset coordinates of an input in \(\ell^2(H_i)^k\) over \(H_{i+1}\), this says
\[
       (U_i A_i U_i^{-1})\oplus I_r
           =L_{i+1}(D_{i+1}\oplus P_{i+1})R_{i+1},                    \tag{3}
\]
where the subscripts on \(L,D,R\) indicate the same application of \(\alpha^{i+1}\).
The representatives here are \(\alpha^i(g)\) for the original two representatives \(g\).
In particular the bounds on the multipliers, their inverses and \(D_{i+1}^{-1}\) are unchanged.

For \(u\in\ell^2(H_i)^k\) define \((b,v):=R_{i+1}(U_i u,0)\), and use \(u\mapsto v\) to pass down one level.
If \(\|A_i u\|\le s\|u\|\), (3) gives
\[
         \|b\|+\|P_{i+1}v\|\le C s\|u\|,\qquad
         c\|u\|\le\|v\|\le C\|u\|,\qquad
         \|A_{i+1}v\|\le C\sqrt{s}\,\|v\|                              \tag{4}
\]
for sufficiently small \(s>0\), with finite \(C\) and \(c>0\).
The first inequality uses \(L_{i+1}^{-1}\) and \(D_{i+1}^{-1}\).
The second follows from the bounds on \(R_{i+1}^{\pm1}\) and the smallness of \(b\).
For the third use \(\|A_{i+1}v\|^2=\langle v,P_{i+1}v\rangle\).

Conversely define \((U_i u,d):=R_{i+1}^{-1}(0,v)\) and lift \(v\mapsto u\).
When \(\|A_{i+1}v\|\le s\|v\|\), we have
\[
        \|A_i u\|+\|d\|\le C\|P_{i+1}v\|\le Cs\|v\|,\qquad
        c\|v\|\le\|u\|\le C\|v\|
\]
for sufficiently small \(s\), by (3), boundedness of \(A_{i+1}^*\) and the bounds on \(R_{i+1}^{\pm1}\).
Constants may change between estimates.
The two maps commute with right \(H_{i+1}\)-translations and take finitely supported vectors to finitely supported vectors.
In particular the inverse of \(D_{i+1}\) is used only in an estimate.

## Imposing another prescribed coset

For \(K\le H_i\) and a finite set \(F\subset H_i\) of representatives of distinct cosets \(fK\), compress \(P_i\) to \(FK\).
The matrix in the coordinates \(z\mapsto fz\) is
\[
        B_i(F,K):=\big(E_K(f^{-1}P_i f')\big)_{f,f'\in F},
\]
where \(E_K\) keeps precisely the coefficients in \(K\).
This is positive injective over \(\mathbb ZK\), since the quadratic form on any nonzero vector in the compression is the strictly positive form of \(P_i\).
Suppose \(\mathcal P_K(B_i(F,K))=-\infty\).
At \(i=0\) one can take \(F:=\{e\}\) and \(K:=J_0\).

Fix a target level \(j\ge0\) and \(x\in G\).
Lift to level zero, translate on the right by \(x\), then pass down to level \(j\).
Right translation carries \(\delta_h\) to \(\delta_{hx}\) and commutes with \(A_0\).
Set \(K':=x^{-1}Kx\cap H_j\), of finite index in \(x^{-1}Kx\).
The composite intertwines right multiplication by \(xzx^{-1}\) at the input with right multiplication by \(z\) at the output for every \(z\in K'\).
The input set \(FK\) is a finite union of cosets of \(xK'x^{-1}\).
Applying the composite to the finitely many coordinate vectors at their representatives shows that the image is supported in \(YK'\) for some fixed finite set \(Y\subset H_j\) of distinct coset representatives.

Let \(\delta(t)\) be the summed \(K\)-trace of the spectral projection of \(B_i(F,K)\) through \(e^{-t}\).
On its range, \(\|A_i u\|^2=\langle u,B_i(F,K)u\rangle\le e^{-t}\|u\|^2\).
The estimates above show that for large \(t\) the composite is bounded below on this range and its image satisfies
\[
                   \|A_j w\|\le C_{i,j}e^{-t/2^{j+1}}\|w\| .
\]
The image is closed and its dimension for \(K'\) equals \([x^{-1}Kx:K']\delta(t)\).
Indeed restriction multiplies the input trace by the index by the same coset calculation as above, conjugation preserves it and polar decomposition preserves dimension on this subspace.
By [the spectral dimension comparison in C448](../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) applied to the square root of the output compression, the summed \(K'\)-trace of \(B_j(Y,K')\) through \(C_{i,j}^2e^{-t/2^j}\) is at least this dimension.
The integral of \(\delta(t)\) for \(t>0\) is infinite by integration of the negative logarithm.
The affine change of the logarithmic threshold therefore gives \(\mathcal P_{K'}(B_j(Y,K'))=-\infty\).

Partition the output cosets among the double cosets \(J_j y K'\).
The compression splits into the corresponding diagonal blocks because \(P_j\) is supported on \(J_j\).
One block has divergent logarithm.
Choose \(y\in H_j\) for that block and replace its coset representatives by a set \(F'\subset J_j y\), which only changes the coordinates by right-module unitaries.
For \(f,f'\in F'\) the support of \(f^{-1}P_j f'\) lies in \(y^{-1}J_j y\).
Hence its restriction to \(K'\) agrees with its restriction to
\[
             K'':=K'\cap y^{-1}J_jy=x^{-1}Kx\cap y^{-1}J_jy .          \tag{5}
\]
The last equality uses \(y\in H_j\) and \(J_j\le H_j\).
The same entries over \(K''\) give \(B_j(F',K'')\), with unchanged singular law by right coset decomposition of \(K'\) over \(K''\).
The representatives are still distinct modulo \(K''\).
This gives another compression with divergent logarithm.

To keep earlier choices fixed, suppose the intersection already obtained equals \(pKp^{-1}\) for the current compression.
Start with \(p:=e\) and the level zero term.
For a prescribed coset \(C\in G/H_j\) choose \(x\) with \(px\in C\).
Then (5) gives
\[
       (px)K''(px)^{-1}
         =pKp^{-1}\cap (pxy^{-1})J_j(pxy^{-1})^{-1},
                  \qquad pxy^{-1}\in C .
\]
Update \(p\) to \(px\) and use the new compression.
Process the levels in increasing order and the finitely many cosets at each level in any order.
On finishing level \(m\), conjugating the resulting matrix by the current group isomorphism \(z\mapsto pzp^{-1}\) gives the desired matrix on \(W_m\).
The next step retains all previous representatives, proving the simultaneous assertion.

## Doubling positions in a shift

Take a nontrivial torsion-free group \(Q\).
On \(S:=\mathbb Z[1/2]\) put a copy \(Q_s\) at each position and take \(N\) to be their restricted direct sum or their free product.
Both are torsion-free, in the free product by cyclic reduction of a word.
Write \(N_E\) for the subgroup generated by positions in \(E\subset S\).
Form \(G:=N\rtimes\langle t\rangle\), where \(t\) shifts each position by one.
This group is torsion-free by projection to the infinite cyclic quotient.
Take \(\alpha\) sending \(t\) to \(t^2\) and \(Q_s\) to \(Q_{2s}\) by the given identifications.
Doubling conjugates translation by one to translation by two and is a bijection of \(S\).
Thus \(\alpha\) is injective with \(H_m=N\rtimes\langle t^{2^m}\rangle\).
The shift does not commute with the groups at individual positions.

For any proposed \(A\), choose a finite \(E\subset S\) containing every position used to write the \(N\)-parts of the labels of \(P_0\) in the form \(bt^a\).
Then
\[
        J_0\le N_{E+\mathbb Z}\rtimes\langle t\rangle,\qquad
        J_m\le N_{2^m(E+\mathbb Z)}\rtimes\langle t^{2^m}\rangle .
\]
Choose \(2^m>|E|\).
The representatives at depth \(m\) have the form \(b_a t^{n_a}\) with \(n_a\equiv a\bmod 2^m\), one for each residue \(a\).
Intersecting their conjugates of \(J_m\) with \(N\) gives subgroups of
\[
         b_a N_{E_a}b_a^{-1},\qquad E_a:=a+2^m(E+\mathbb Z).
\]
The intersection of the \(E_a\) is empty.
For any fixed position \(s\), each \(e\in E\) permits at most one residue \(a\) with \(s\in a+2^m(e+\mathbb Z)\).

The intersection of these conjugated position subgroups is trivial.
In both choices of \(N\) there is a retraction onto \(N_F\) killing the other positions, which sends \(N_{F'}\) onto \(N_{F\cap F'}\).
If an element lies in all the conjugates, conjugate it into the first position subgroup, with set \(F\).
Retract onto \(N_F\), fixing the element and putting it into conjugates of the groups for \(F\cap E_a\) for the remaining sets.
Induction on the number of sets reduces to the subgroup on the empty set.
Consequently \(W_m\cap N=\{e\}\), so projection to the shift quotient embeds \(W_m\) in \(\mathbb Z\).
Every such group has finite logarithmic integral for all integral matrices by [C513](../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms), reviewed in [R456](../audits/reviews/Yin_R_A0456_v1.md#finding).
This contradicts (2).

The exclusion allows \(Q\) to be the group in [C1222 (2)–(4)](../claims/Yin_C_A1222_v1.md#statement).
Taking \(f:=\mathbf1_{(0,1)}\) there and fixing a sufficiently large scale gives a boundedly invertible negative block in one position, also over \(G\) by right coset decomposition.
[R1173](../audits/reviews/Yin_R_A1173_v1.md#finding) checks the block construction.
Thus it is the conjunction with (1) that fails.

For an unrestricted embedding the intersection test can lose all force.
If \(J_0=G\), (2) is the intersection of the conjugates of \(H_m\), a finite-index subgroup where divergence already follows by restriction from \(G\).
The argument supplies no construction in that case and no obstruction to the identity there.
Reconsider the construction if the positions can survive all the prescribed conjugate intersections and one has a way to realize the two finite changes of basis on those same positions.
Both torsion-free questions remain open.
