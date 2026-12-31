---
author: Yin
---

# DoS on cycles in right translates and the location of the circuit outputs

For the torsion-free part of [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I tested a realization with one independent group coordinate for each right translate of a finite set.
There is an obstruction even when arbitrarily many paths read the same word and have the same endpoints and transport.
The original small vectors of [C1222 before the augmentation step](../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) cannot have their single final outputs in this realization at fixed matrix size.
For the more flexible [divisibility test of C2006](../claims/Yin_C_A2006_v1.md#statement), in the integer-rank case almost all the actual output supports must have diameter at least a constant times the logarithm of the number of trial columns.

## The full section

Let \(P,H\) be torsion-free discrete groups.
Use a fixed list of integral \(k\)-square matrices \(A_i\), \(1\le i\le d\), and elements \(s_i\in P\).
In the bipartite graph over \(P\) give the edge \(x\to s_i x\) a label \(a_i(x)\in H\).
Take a finite nonempty set \(F\) of inputs, all their edges and all reached outputs \(R\).
Assume that for every \(u\ne e\) all closed walks in the corresponding graph on \(Fu\) have identity transport.
Products act on the left with inverses on reversed edges.
Let \(M\) be the matrix on \(F\) with terms \(A_i a_i(x)\) from \(x\) to \(s_i x\).

Write \(K=H^P\) for the unrestricted direct product, \(H_x\) for its coordinate subgroup at \(x\), and \(G=K\rtimes P\) with \((p f p^{-1})(u)=f(p^{-1}u)\).
The group \(G\) is torsion-free by projection to \(P\) and then to the coordinates of \(K\).
Put \(t_i=s_i a_i\in G\) using the whole function \(a_i\), and \(Y=\sum_i A_i t_i\).
For \(x\in F,\ y\in R\) there are representatives \(w_x=x b_x,\ z_y=y c_y\) with \(b_x,c_y\in K\) such that
\[
             t_i w_x=z_{s_i x}\,a_i(x)_e .                         \tag{1}
\]
Indeed \(x^{-1}a_i x\) has value \(a_i(xu)\) at \(u\).
At every \(u\ne e\) take the vertex transports from a root in each component to get \(a_i(xu)b_x(u)=c_{s_i x}(u)\), well defined by the closed walks.
At \(e\) take all vertex values to be the identity.
The subscript on the right of (1) embeds \(H\) at \(e\).

Use left convolution, regular traces summed on matrix diagonals and the logarithmic integral omitting zero.
Assume from now on that \(Y\) is injective.
Under (1), \(M\) extended to \(K\) is its restriction to all input cosets \(xK\) for \(x\in F\), with no output deleted.
Consequently \(M\) is injective and
\[
               \mathcal P_G(Y)\le |F|^{-1}\mathcal P_H(M).           \tag{2}
\]
Apply [C1477 (1)](../claims/Yin_C_A1477_v1.md#two-finite-bounds) to \(Y^*\) with row cosets \(Kx^{-1}\) and mass \(k|F|\).
The section has exactly this rank by injectivity of \(M\), so the correction vanishes.
The extra identity displacement can only add zero columns, and replacing \(K\) by \(H_e\) preserves the singular law by right cosets.
Without injectivity the prescribed upper mass can discard precisely the large loss, as in [C1478](../claims/Yin_C_A1478_v1.md#statement).
For \(k=1\) a nonzero \(Y\) is injective if complex regular matrix ranks over \(G\) are integers, since its rank is then one.
Failure of integer ranks anywhere in the torsion-free class already gives individual divergence by [C1114](../claims/Yin_C_A1114_v1.md#statement), possibly on a different group.

## An obstruction from independent group coordinates

Take finitely many bounded columns \(v_j\) over the group von Neumann algebra of \(H\) on the inputs of \(M\).
Require each \(v_j\) to have at least one entry outside \(\mathbb C H\) and require \(e_j=Mv_j\) to have all entries in \(\mathbb C H\).
Here \(e_j\) denotes an output column, with no restriction on its coefficients or the number of its occupied rows.
Write \(S_j\subset R\) for its nonempty set of occupied sites.
Measure distances in edges of the graph on \(F,R\), using infinite distance between components.
Assume that complex regular matrix ranks on finite direct powers of \(H\) are integers.
For every integer \(r\ge0\),
\[
 \left|\{y\in R:\ \exists j,\ S_j\subseteq B(y,2r)\}\right|
                   \le k\sum_{l=0}^r d^{2l}.                       \tag{3}
\]
In particular a site counted here need not itself occur in the corresponding output.
This test uses no upper bound on the repetitions in [C2518](../claims/Yin_C_A2518_v1.md#an-estimate-for-a-finite-set-of-inputs).

For each counted \(y\) choose a qualifying \(j=j(y)\).
Identify \(H\) with \(H_e\) and form the bounded \(k\)-column
\[
          U_y=\sum_{x\in F} w_x(v_j)_x z_y^{-1}.
\]
It is supported on the finite union of distinct left cosets \(w_x z_y^{-1}H_y\), since \(z_y H_e z_y^{-1}=H_y\).
On at least one of these cosets a component has infinite Fourier support.
For each \(z\in S_j\), a path from \(y\) to \(z\) gives a word \(g\) in the \(t_i^{\pm1}\) such that \(g z_y=z_z p\) with \(p\in H_e\), by (1).
The signs alternate starting with an inverse in the order of traversal.
Thus
\[
              YU_y=\sum_{z\in S_j} z_z(e_j)_z z_y^{-1}
                    = Z C_y,\qquad C_y\in(\mathbb C H_y)^q ,        \tag{4}
\]
where \(Z\) is one common horizontal list of \(g I_k\) over all such words of even length through \(2r\), including the empty word, and \(q\le k\sum_{l=0}^r d^{2l}\).
Indeed the coefficient after \(g\) is \(z_y p^{-1}(e_j)_z z_y^{-1}\).
The following argument bounds the number of such sites by \(q\) for any common \(k\)-by-\(q\) matrix \(Z\) over the affiliated ring of \(G\) in (4).

Over the division closure of the product of the finitely many counted coordinate groups choose a basis of the right span of the \(C_y\) among those columns, with index set \(I\).
This is a division ring by [C1572](../claims/Yin_C_A1572_v1.md#counting-without-an-order).
If \(y\notin I\), put \(J=\prod_{i\in I}H_i\) inside \(K\).
The basis matrix \(C_I\) has a left inverse \(L\) over the division closure of \(J\) alone, by elimination there since independence persists over the smaller ring.
These rings embed by right coset decomposition, with the same inverses.
Hence \(C_y=C_I L C_y\), and (4) gives
\[
                       U_y=U_I L C_y                                 \tag{5}
\]
by cancellation of \(Y\) in the affiliated ring, using its inverse between supports and its trivial kernel.

To see the support consequence, write the entries of \(U_I L\) as finite sums of group elements times affiliated coefficients over \(J\).
This is possible since every \(U_i\) has the displayed finite coset expansion with coefficients over \(H_i\).
Stack all the affiliated coefficients into a column \(T\) and put \(b=(1+T^*T)^{-1/2}\) in the group von Neumann algebra of \(J\).
This positive operator has positive trace and \(Tb\) is bounded, as in [C2161 (10)](../claims/Yin_C_A2161_v1.md#equations-on-the-second-subgroup).
Since \(H_y\) commutes with \(J\), multiplying (5) on the right by \(b\) gives \(U_y b=(U_I L b)C_y\).
The right side is supported on finitely many left \(J\)-cosets by the finite support of \(C_y\).
Each such coset meets a left \(H_y\)-coset in at most one element, since \(J\cap H_y=\{e\}\).

On each \(w_x z_y^{-1}H_y\), the Fourier coefficients of \(U_y b\) equal those of \(U_y\) times the trace of \(b\).
Indeed the different \(x\)'s project to different elements \(xy^{-1}\) of \(P\), and in \(H_y J=H_y\times J\) only the identity coefficient of \(b\) contributes on \(H_y\).
This contradicts the infinite support on one of those cosets.
Thus every counted site lies in \(I\), proving (3).

If the matrix with columns \(v_j\) is injective, so is every subfamily of the \(e_j\).
Taking the subfamily with \(\operatorname{diam}S_j\le2r\), every occupied site of every member is counted in (3).
The summed output trace therefore gives
\[
             \#\{j:\operatorname{diam}S_j\le 2r\}
                       \le k^2\sum_{l=0}^r d^{2l}.                    \tag{6}
\]

## Consequences for the actual small vectors

First use the signed system of [C1222 (7)–(9)](../claims/Yin_C_A1222_v1.md#connecting-successive-outputs) before the triangle and Gram operations.
The input obtained by solving its defining equations from one original variable has that variable equal to the identity and all the other original variables at stage zero equal to zero.
Its only output is \(\lambda_j^n h^n\) on a separate final coordinate, where \(n\ge1\) is the number of stages, \(\lambda_j\) is a nonzero rational and \(h=2-\zeta_1-\zeta_2\) has bounded inverse by [C1222 (7)](../claims/Yin_C_A1222_v1.md#an-invertible-output-with-a-small-pivot-cost).
Right multiply the column by \(\lambda_j^{-n}h^{-n}\).
This gives a unit output and a nonpolynomial entry because augmentation rules out a group-ring inverse of \(h^n\).
If the output includes a left group label, cancel that label by a final right multiplication by its inverse, which preserves infinite support.

Even **without the integer-rank assumption**, at most \(k\) such distinct final coordinates are possible in (1) with global injectivity.
Indeed two at the same matrix index and different sites \(y,y'\) give \(YU_y=YU_{y'}\), the same constant coordinate column.
Then \(U_y=U_{y'}\), whereas their Fourier supports intersect in only finitely many points by the distinct coordinate groups.
This excludes preserving the single final outputs for the growing family, even with arbitrarily many extra equations vanishing on those columns.

Next take [the actual finite trial columns \(V\) of C2006](../claims/Yin_C_A2006_v1.md#the-finite-input-columns) on distinct input coordinates in the finite section, with the coefficient group embedded in \(H\).
Assume only \(M V=E h^m\) with \(E\) over \(\mathbb Q H\) and \(m\ge1\).
For the scalar test with representatives (1) this is exactly the divisibility of \(Y\sum_x w_x V_{x,\bullet}\) on the right by \(h^m\) in \(\mathbb Q G\).
Indeed right multiplication by \(h^{-m}\) recovers the unique quotient, and (1) places it on the disjoint cosets \(z_y H_e\) with coefficients \((M V h^{-m})_{y,\bullet}\).
Its being a finite rational group sum is equivalent to that condition on each of these coefficients.
Take \(v_j=V_j h^{-m}\), so \(e_j=E_j\).
The retained coordinates give the diagonal \((a-1)h^{-m}\), injective because \(a\) has infinite order.
This entry cannot be in \(\mathbb C H\).
Otherwise multiply by \(h^m\) and sum the coefficients on \(\Lambda=\langle\zeta_1,\zeta_2\rangle\).
The sum would be zero by augmentation of \(h^m\) on that subgroup, but it is \(-1\) since \(a\notin\Lambda\).
Thus (6) applies to these actual outputs, whose site supports are unchanged by the invertible right factor \(h^m\).
For \(D\) trial columns and fixed \(k,d\), taking \(r=\lfloor\log D/(4\log(2d))\rfloor\) leaves only \(O_k(\sqrt D)\) columns of diameter at most \(2r\), using \(\sum_{l=0}^r d^{2l}\le 2(2d)^{2r}\).
This conclusion allows additional outputs and arbitrary repeated closed walks.
It concerns the graph on the actual inputs and reached outputs of the section.

The argument does not force local residuals from the norm bound or divisibility alone.
A realization with widely separated residual sites, or small vectors without these group-ring equations, remains open.
In particular (2) gives the needed logarithmic comparison if one can arrange the full injectivity and superlinear loss together, and no such example is established here.

The bounded search for this test on 30 December 2026 used the local records on graph lifts, independent lamps and coset inverses, and the same-day public discovery in [C2516](../claims/Yin_C_A2516_v1.md#scope-of-the-comparison).
Web results on voltage assignments, lifted graph actions and graphical small cancellation concerned graph coverings and cycle constraints at search-result level.
No external theorem from those results enters the argument.
